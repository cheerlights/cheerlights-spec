# /// script
# requires-python = "==3.14.*"
# dependencies = ["paho-mqtt==2.1.0"]
# ///
"""Check that what agents are told about CheerLights is still true.

uv run tools/freshness.py                       # every check
uv run tools/freshness.py --only versions,live  # some of them: repos, versions, links, live, mcp, feeds

- repos: every public repository in the organization is in cheerlights.json, or listed as left out with a reason.
- versions: each library and project in cheerlights.json has the version its registry or GitHub release shows.
- links: every https link in cheerlights.json and the generated files answers without an error.
- live: cheerlights.com/llms.txt and llms-full.txt are the files in agents/.
- mcp: the hosted MCP server lists the tools and guides cheerlights.json names, and its sentence tool gives the
  spec's answer for every shared vector in message-vectors.json.
- feeds: ThingSpeak and every MQTT topic in cheerlights.json give a palette color.

Set GITHUB_TOKEN to raise GitHub's rate limit; links to GitHub repositories, files, and folders are checked through
the GitHub API, because GitHub answers 503 at random to page loads without a login. Exits 1 when any check fails.
"""
import json
import os
import re
import sys
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

import paho.mqtt.client as mqtt

ROOT = Path(__file__).resolve().parent.parent
UA = "cheerlights-spec-freshness (+https://github.com/cheerlights/cheerlights-spec)"
FACTS = json.loads((ROOT / "cheerlights.json").read_text(encoding="utf-8"))
COLORS = json.loads((ROOT / "colors.json").read_text(encoding="utf-8"))["colors"]
NAMES = {c["name"] for c in COLORS}
HEXES = {c["hex"] for c in COLORS}
GENERATED = [ROOT / "agents" / "llms.txt", ROOT / "agents" / "llms-full.txt", *sorted((ROOT / "plugins").rglob("*.md"))]
failures = []


def fail(check, message):
    failures.append(f"{check}: {message}")
    print(f"FAIL {check}: {message}")


def get(url, headers=None, data=None, timeout=20):
    """(status, body text, response headers); status 0 when the request did not complete."""
    req = urllib.request.Request(url, data=data, headers={"User-Agent": UA, **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "replace"), r.headers
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace"), e.headers
    except Exception as e:  # noqa: BLE001 - any network failure is a failed check
        return 0, str(e), {}


def latest(registry):
    kind, pkg = registry["kind"], registry["package"]
    if kind == "crates.io":
        s, body, _ = get(f"https://crates.io/api/v1/crates/{pkg}")
        return json.loads(body)["crate"]["max_stable_version"] if s == 200 else None
    if kind == "pypi":
        s, body, _ = get(f"https://pypi.org/pypi/{pkg}/json")
        return json.loads(body)["info"]["version"] if s == 200 else None
    if kind == "npm":
        s, body, _ = get(f"https://registry.npmjs.org/{pkg}")
        return json.loads(body)["dist-tags"]["latest"] if s == 200 else None
    if kind == "cpan":
        s, body, _ = get(f"https://fastapi.metacpan.org/v1/module/{pkg}")
        return str(json.loads(body)["version"]) if s == 200 else None
    s, body, _ = get(f"https://api.github.com/repos/{pkg}/releases/latest", github_headers())
    return json.loads(body)["tag_name"].removeprefix("v") if s == 200 else None


def check_versions():
    entries = [e for e in FACTS["libraries"] + FACTS["projects"] if "registry" in e]
    for e in entries:
        now = latest(e["registry"])
        if now is None:
            fail("versions", f"{e['id']}: could not read the version from {e['registry']['kind']} {e['registry']['package']}")
        elif now != e["version"]:
            fail("versions", f"{e['id']}: {e['registry']['kind']} has {now}, cheerlights.json says {e['version']}")
    print(f"versions: {len(entries)} checked")


def links():
    text = (ROOT / "cheerlights.json").read_text(encoding="utf-8") + "".join(p.read_text(encoding="utf-8") for p in GENERATED)
    found = set(re.findall(r"https://[^\s)\"'`<>\]]+", text))
    return sorted(u.rstrip(".,;:") for u in found)


GITHUB_PAGE = re.compile(r"https://github\.com/([^/#?]+)/([^/#?]+?)(?:\.git)?/?(?:/(blob|tree)/([^/#?]+)(/[^#?]*)?|/releases/latest)?/?(?:[#?].*)?$")


def github_api(url):
    """The GitHub API address that answers for a repository, file, folder, or latest-release link, or None.

    GitHub answers 503 at random to page loads without a login, so these links are checked through the API with the
    workflow's token instead.
    """
    m = GITHUB_PAGE.match(url)
    if not m:
        return None
    owner, repo, kind, ref, path = m.groups()
    base = f"https://api.github.com/repos/{owner}/{repo}"
    if url.split("#")[0].rstrip("/").endswith("/releases/latest"):
        return f"{base}/releases/latest"
    if kind:
        return f"{base}/contents{(path or '').rstrip('/')}?ref={ref}"
    return base


def github_headers():
    headers = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    return headers


def check_links():
    urls = links()
    for url in urls:
        if url.startswith("https://cheerlights.com/mcp") and url.rstrip("/").endswith("/mcp"):
            continue  # a POST endpoint; the mcp check covers it
        api = github_api(url)
        target, headers = (api, github_headers()) if api else (url, {"Accept": "text/html,application/json,*/*"})
        for wait in (5, 20, None):
            s, _, _ = get(target, headers)
            if not (s == 429 or s >= 500 or s == 0) or wait is None:
                break
            time.sleep(wait)
        if not 200 <= s < 400:
            fail("links", f"{url} answered {s or 'nothing'}" + (f" (through {api})" if api else ""))
    print(f"links: {len(urls)} checked")


def check_live():
    for name, url in (("llms.txt", FACTS["agents"]["llms"]), ("llms-full.txt", FACTS["agents"]["llms_full"])):
        s, body, _ = get(url)
        mine = (ROOT / "agents" / name).read_text(encoding="utf-8")
        if s != 200:
            fail("live", f"{url} answered {s}")
        elif body.replace("\r\n", "\n").strip() != mine.strip():
            fail("live", f"{url} differs from agents/{name}: upload the generated file")
    print("live: llms.txt and llms-full.txt compared")


def mcp(method, params, name=None):
    meta = {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "cheerlights-spec-freshness", "version": "1"}, "io.modelcontextprotocol/clientCapabilities": {}}
    headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream", "MCP-Protocol-Version": "2026-07-28", "Mcp-Method": method}
    if name:
        headers["Mcp-Name"] = name
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": {**params, "_meta": meta}}).encode()
    what = " ".join(str(p) for p in (method, name, params.get("arguments")) if p)
    for attempt in (1, 2):
        time.sleep(0.6)  # cheerlights.com allows 20 /mcp requests per 10 seconds
        s, text, h = get(FACTS["agents"]["mcp"]["url"], headers, body)
        if s == 200:
            try:
                reply = json.loads(text)
            except ValueError:
                reply = {}
            if "result" in reply:
                return reply["result"]
        # one retry covers a dropped connection or a rate-limit answer; a second failure is reported
        print(f"note mcp: {what}: attempt {attempt} answered {s}: {text[:200]!r}")
        if attempt == 1:
            wait = (h or {}).get("Retry-After", "")
            time.sleep(min(int(wait), 30) if wait.isdigit() else 5)
    return None


def check_mcp():
    listed = mcp("tools/list", {})
    if not listed:
        fail("mcp", "tools/list did not answer")
        return
    names = [t["name"] for t in listed["tools"]]
    if names != FACTS["agents"]["mcp"]["tools"]:
        fail("mcp", f"the server lists {names}, cheerlights.json says {FACTS['agents']['mcp']['tools']}")
    guide_tool = next((t for t in listed["tools"] if t["name"] == "get_cheerlights_guide"), None)
    topics = guide_tool["inputSchema"]["properties"]["topic"]["enum"] if guide_tool else []
    if topics != FACTS["agents"]["guides"]:
        fail("mcp", f"get_cheerlights_guide offers {topics}, cheerlights.json says {FACTS['agents']['guides']}")
    for topic in FACTS["agents"]["guides"]:
        out = mcp("tools/call", {"name": "get_cheerlights_guide", "arguments": {"topic": topic}}, "get_cheerlights_guide")
        got = (out or {}).get("structuredContent") or {}
        src = ROOT / "plugins/cheerlights/skills/cheerlights" / ("SKILL.md" if topic == "building" else f"references/{topic}.md")
        heading = next(line for line in src.read_text(encoding="utf-8").splitlines() if line.startswith("# "))
        if got.get("title") != heading[2:]:
            fail("mcp", f"guide {topic}: the server gives {got.get('title')!r}, the spec has {heading[2:]!r}")
    shared = json.loads((ROOT / "message-vectors.json").read_text(encoding="utf-8"))["vectors"]
    for v in shared:
        out = mcp("tools/call", {"name": "find_colors_in_text", "arguments": {"text": v["text"]}}, "find_colors_in_text")
        got = [c["name"] for c in ((out or {}).get("structuredContent") or {}).get("colors", [None])] if out else None
        if got != v["colors"]:
            fail("mcp", f"find_colors_in_text({v['text']!r}) gives {got}, the spec says {v['colors']}")
    print(f"mcp: {len(names)} tools, {len(topics)} guides, {len(shared)} vectors checked")


def check_feeds():
    s, body, _ = get(FACTS["read"]["thingspeak"]["last"])
    last = json.loads(body) if s == 200 else {}
    if last.get("field1") not in NAMES or last.get("field2") not in HEXES:
        fail("feeds", f"ThingSpeak last.json gives {last.get('field1')!r} {last.get('field2')!r}")
    m = FACTS["read"]["mqtt"]
    got, done = {}, threading.Event()
    topics = [t["topic"] for t in m["topics"]]

    def on_connect(client, _userdata, _flags, reason, _props):
        if reason == 0:
            client.subscribe([(t, 0) for t in topics])

    def on_message(_client, _userdata, msg):
        got[msg.topic] = msg.payload.decode("utf-8", "replace").strip()
        if len(got) == len(topics):
            done.set()

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=f"cheerlights-spec-freshness-{os.getpid()}")
    client.on_connect, client.on_message = on_connect, on_message
    try:
        client.connect(m["host"], m["port"], keepalive=30)
        client.loop_start()
        done.wait(15)
    except OSError as e:
        fail("feeds", f"{m['host']}:{m['port']}: {e}")
    finally:
        client.loop_stop()
        client.disconnect()
    for t in m["topics"]:
        value = got.get(t["topic"])
        ok = value in NAMES if t["payload"] == "name" else (value or "").lower() in HEXES
        if not ok:
            fail("feeds", f"MQTT {t['topic']} gives {value!r}, not a palette {t['payload']}")
    print(f"feeds: ThingSpeak and {len(topics)} MQTT topics checked")


def check_repos():
    """Every public, unarchived repository in the organization is in cheerlights.json, or in `unlisted` with a reason."""
    headers = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    s, body, _ = get("https://api.github.com/orgs/cheerlights/repos?type=public&per_page=100", headers)
    if s != 200:
        fail("repos", f"GitHub answered {s}")
        return
    public = {r["html_url"].lower() for r in json.loads(body) if not r["archived"] and not r["fork"]}
    text = (ROOT / "cheerlights.json").read_text(encoding="utf-8").lower()
    known = {u.rstrip("/") for u in re.findall(r"https://github\.com/cheerlights/[a-z0-9._-]+", text)}
    for repo in sorted(public - known):
        fail("repos", f"{repo} is public but not in cheerlights.json: add it, or list it under unlisted with a reason")
    print(f"repos: {len(public)} public repositories checked")


CHECKS = {"repos": check_repos, "versions": check_versions, "links": check_links, "live": check_live, "mcp": check_mcp, "feeds": check_feeds}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(CHECKS)
    for name in only:
        CHECKS[name]()
    print(f"{len(failures)} failed" if failures else "all checks passed")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
