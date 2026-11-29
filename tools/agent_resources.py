# /// script
# requires-python = "==3.14.*"
# dependencies = ["jsonschema==4.25.1"]
# ///
"""Write the agent resources from cheerlights.json, colors.json, and the guides in agents/.

uv run tools/agent_resources.py           # write every output
uv run tools/agent_resources.py --check   # fail if an output differs from what the sources give

Sources: cheerlights.json (the facts, checked against cheerlights.schema.json), colors.json, agents/llms.md,
agents/llms-full.md, agents/SKILL.md, and agents/guides/*.md.
Outputs: agents/llms.txt, agents/llms-full.txt, and the skill in plugins/cheerlights/skills/cheerlights/.

A template names a fact as {{read.mqtt.host}}; a list entry is found by its id, as in {{libraries.rust.version}};
{{x|plain}} drops backticks. {{include:feeds}} brings in agents/guides/feeds.md one heading level down, and
{{guide_url:feeds}} is the guide's address on GitHub. The other names ({{mqtt_topics}}, {{parity_table}}, ...) are
the tables and lists below. A name that does not resolve stops the run.
"""
import json
import re
import sys
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parent.parent
AGENTS = ROOT / "agents"
GUIDES = AGENTS / "guides"
SKILL = ROOT / "plugins" / "cheerlights" / "skills" / "cheerlights"
RAW = "https://raw.githubusercontent.com/cheerlights/cheerlights-spec/main"
TOKEN = re.compile(r"\{\{([^{}]+)\}\}")
GUIDE_LINK = re.compile(r"\]\(([a-z-]+)\.md\)")


def load():
    facts = json.loads((ROOT / "cheerlights.json").read_text(encoding="utf-8"))
    schema = json.loads((ROOT / "cheerlights.schema.json").read_text(encoding="utf-8"))
    jsonschema.validate(facts, schema, format_checker=jsonschema.FormatChecker())
    colors = json.loads((ROOT / "colors.json").read_text(encoding="utf-8"))["colors"]
    on_disk = sorted(p.stem for p in GUIDES.glob("*.md"))
    if sorted(facts["agents"]["guides"]) != on_disk:
        sys.exit(f"cheerlights.json agents.guides {sorted(facts['agents']['guides'])} != agents/guides/ {on_disk}")
    ids = {f["id"] for f in facts["features"]}
    for lib in facts["libraries"]:
        if set(lib["features"]) != ids:
            sys.exit(f"library {lib['id']}: features {sorted(lib['features'])} != {sorted(ids)}")
    return facts, colors


def guide_url(facts, name):
    base = f"{facts['spec']}/blob/main/plugins/cheerlights/skills/cheerlights"
    return f"{base}/SKILL.md" if name == "building" else f"{base}/references/{name}.md"


def lookup(facts, path):
    node = facts
    for key in path.split("."):
        if isinstance(node, list):
            node = next((x for x in node if x.get("id") == key), None)
        elif isinstance(node, dict):
            node = node.get(key)
        else:
            node = None
        if node is None:
            raise KeyError(path)
    if not isinstance(node, (str, int)):
        raise KeyError(f"{path} is not a single value")
    return str(node)


def support(value):
    return value if value in ("yes", "no") else value.removeprefix("partial: ")


def tables(facts, colors):
    libs = facts["libraries"]
    rows = ["| | " + " | ".join(l["name"] for l in libs) + " |", "|---" * (len(libs) + 1) + "|"]
    def package(l):
        r = l["registry"]
        label = "GitHub release" if r["kind"] == "github-release" else f"{r['kind']} `{r['package']}`"
        return f"[{label}]({r['url']}) {l['version']}"

    rows.append("| Package | " + " | ".join(package(l) for l in libs) + " |")
    for f in facts["features"]:
        rows.append(f"| {f['name']} | " + " | ".join(support(l["features"][f["id"]]) for l in libs) + " |")
    rows.append("| Microcontrollers | " + " | ".join(l.get("microcontroller", "no") for l in libs) + " |")
    lib_links = []
    for l in libs:
        line = f"- [{l['name']}]({l['repo']}): {l['install']}, version {l['version']}"
        if "microcontroller" in l:
            line += f"; on microcontrollers, {l['microcontroller']}"
        lib_links.append(line + ".")
    project_links = []
    for p in facts["projects"]:
        home = p.get("repo", p["url"])
        tail = f" ({p['url']})" if p.get("repo") and p["url"] != p["repo"] else ""
        project_links.append(f"- [{p['name']}]({home}): {p['about']}{tail}.")
    short = []
    for l in libs:
        line = f"- {l['language']}: the [{l['name']}]({l['repo']}), {l['install']}"
        if "microcontroller" in l:
            line += f"; on microcontrollers, {l['microcontroller']}"
        short.append(line + ".")
    shared = len(json.loads((ROOT / "message-vectors.json").read_text(encoding="utf-8"))["vectors"])
    extra = len(json.loads((ROOT / "message-vectors-extra.json").read_text(encoding="utf-8"))["vectors"])
    return {
        "summary": facts["summary"],
        "spec_raw": RAW,
        "vectors_shared": f"{shared:,}",
        "vectors_extra": f"{extra:,}",
        "vectors_total": f"{shared + extra:,}",
        "palette_names": ", ".join(c["name"] for c in colors),
        "palette_hex": ", ".join(f"{c['name']} ({c['hex']})" for c in colors),
        "mqtt_topics": "\n".join(f"- `{t['topic']}`: {t['note']}" for t in facts["read"]["mqtt"]["topics"]),
        "mcp_tools": ", ".join(f"`{t}`" for t in facts["agents"]["mcp"]["tools"]),
        "parity_table": "\n".join(rows),
        "feature_list": "\n".join(f"- {f['name']}: {f['about']}." for f in facts["features"]),
        "libraries_links": "\n".join(lib_links),
        "projects_links": "\n".join(project_links),
        "libraries_short": "\n".join(short),
        "examples_links": "\n".join(f"- [{e['name']}]({e['repo']}): {e['about']}." for e in facts["examples"]),
    }


def render(text, facts, named, where, depth=0):
    """Fill the tokens in `text`. `where` says how links to other guides are written: skill, reference, or web."""

    def fill(m):
        token = m.group(1).strip()
        name, _, flt = token.partition("|")
        if name.startswith("include:"):
            guide = name.removeprefix("include:")
            body = (GUIDES / f"{guide}.md").read_text(encoding="utf-8").strip()
            body = render(body, facts, named, where, depth + 1)
            if where == "web":
                body = re.sub(r"(?m)^(#+) ", lambda h: "#" + h.group(1) + " ", body)
                body = re.sub(r"\n## Guides\n[\s\S]*$", "", body)  # the list of guides is the file itself
            return body.strip()
        if name.startswith("guide_url:"):
            return guide_url(facts, name.removeprefix("guide_url:"))
        value = named[name] if name in named else lookup(facts, name)
        if flt == "plain":
            value = value.replace("`", "")
        elif flt:
            raise KeyError(f"unknown filter {flt}")
        return value

    out = TOKEN.sub(fill, text)
    if depth == 0:

        def link(m):
            g = m.group(1)
            if g not in facts["agents"]["guides"]:
                return m.group(0)
            if where == "web":
                return f"]({guide_url(facts, g)})"
            if where == "skill":
                return "](SKILL.md)" if g == "building" else f"](references/{g}.md)"
            return "](../SKILL.md)" if g == "building" else m.group(0)

        out = GUIDE_LINK.sub(link, out)
    return out


def outputs():
    facts, colors = load()
    named = tables(facts, colors)
    files = {
        AGENTS / "llms.txt": render((AGENTS / "llms.md").read_text(encoding="utf-8"), facts, named, "web"),
        AGENTS / "llms-full.txt": render((AGENTS / "llms-full.md").read_text(encoding="utf-8"), facts, named, "web"),
        SKILL / "SKILL.md": render((AGENTS / "SKILL.md").read_text(encoding="utf-8"), facts, named, "skill"),
    }
    for g in facts["agents"]["guides"]:
        if g != "building":
            text = (GUIDES / f"{g}.md").read_text(encoding="utf-8")
            files[SKILL / "references" / f"{g}.md"] = render(text, facts, named, "reference")
    for path, text in files.items():
        text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"
        files[path] = text
        rel = path.relative_to(ROOT).as_posix()
        if chr(0x2014) in text:
            sys.exit(f"{rel}: has an em dash")
        if TOKEN.search(text):
            sys.exit(f"{rel}: unresolved {TOKEN.search(text).group(0)}")
    return files


def main():
    try:
        files = outputs()
    except KeyError as e:
        sys.exit(f"unknown name in a template: {e}")
    expected = {p for p in files}
    existing = {p for p in (SKILL / "references").glob("*.md")} if (SKILL / "references").exists() else set()
    if "--check" in sys.argv:
        bad = [p for p, t in files.items() if not p.exists() or p.read_text(encoding="utf-8") != t]
        bad += sorted(existing - expected)
        for p in bad:
            print(f"{p.relative_to(ROOT).as_posix()} is out of date: run uv run tools/agent_resources.py")
        sys.exit(1 if bad else 0)
    for p in existing - expected:
        p.unlink()
    for path, text in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        print(f"{path.relative_to(ROOT).as_posix()}: {len(text.splitlines())} lines")


if __name__ == "__main__":
    main()
