These are official instructions from CheerLights to set up an AI assistant to build with CheerLights, the one color that lights all over the world share.
They are published at `https://cheerlights.com/agent-setup/prompt.md`, so you can check them against the original at any time.

Before you install anything, tell the user what you will install and where, and go ahead when they agree.

- Install the CheerLights skill and the CheerLights MCP server
- Ask the user what they want to build, and help them build it

---

## Install the CheerLights skill and MCP server

The skill teaches you the CheerLights feeds, MQTT topics, palette, and build guides.
The MCP server, `https://cheerlights.com/mcp`, gives you the live color, its history, and the CheerLights guides as tools; it needs no account or key.

### Claude Code

These two commands install both the skill and the MCP server:

```
claude plugin marketplace add cheerlights/cheerlights-spec
claude plugin install cheerlights@cheerlights
```

Then tell the user to run `/reload-plugins`.

### Other agents

Install the skill for the current project (add `--global` for every project):

```
npx -y skills add cheerlights/cheerlights-spec --skill '*' --yes
```

Then register the MCP server in your agent's MCP configuration. It is a streamable HTTP server with no authentication.

- Codex: `codex mcp add cheerlights --url https://cheerlights.com/mcp`
- Cursor (`.cursor/mcp.json`), under `"mcpServers"`: `"cheerlights": { "url": "https://cheerlights.com/mcp" }`
- VS Code with GitHub Copilot (`.vscode/mcp.json`), under `"servers"`: `"cheerlights": { "type": "http", "url": "https://cheerlights.com/mcp" }`
- Claude Desktop and claude.ai: add a custom connector with the URL `https://cheerlights.com/mcp`.

If you cannot install anything, read `https://cheerlights.com/llms.txt`, which has the same facts in one page.

---

## Ask what the user wants to build

Ask in plain words, then use the skill to help them all the way to a working result.

| They want | Start here |
|---|---|
| A light, with an ESP32 board and LEDs or a LilyGO T-Display | The install page, `https://cheerlights.github.io/cheerlights-firmware/`, which installs the CheerLights firmware from Chrome or Edge over USB. |
| A light running WLED | `https://cheerlights.com/wled-esp32-c3-cheerlights/` |
| Home Assistant | The CheerLights integration, `https://github.com/cheerlights/cheerlights-home-assistant` |
| A web page that follows the color | CheerLights Live: `new EventSource("https://wss.cheerlights.com")` gives `{"color":"cyan","hex":"#00ffff"}` on every change, with no library. `https://github.com/cheerlights/cheerlights-live` |
| Code in Python, Rust, Arduino, MATLAB, Perl, or JavaScript | The library for that language, listed in the skill and at `https://cheerlights.github.io/` |
| A device or anything that speaks MQTT | `mqtt.cheerlights.com`, port 1883, topics `cheerlights` (the name) and `cheerlightsRGB` (the HEX value), both retained. |
| An Elgato Stream Deck | The CheerLights plugin on the Elgato Marketplace. |

## Rules

- The color is changed by people, on the CheerLights Discord (`/cheerlights`) and on Bluesky (a post with #cheerlights and a color). Never try to set it for the user; tell them how.
- Subscribe to the broker or CheerLights Live instead of polling. If something must poll the ThingSpeak channel, wait at least 15 seconds between reads.
- Use the eleven palette colors and their HEX values from the skill: red, green, blue, cyan, white, oldlace, purple, magenta, yellow, orange, pink.

---

Once done, tell the user:

```
┌─ CheerLights setup complete ───────────────────────┐
│  ✓ Skill       <path>                              │
│  ✓ MCP server  https://cheerlights.com/mcp         │
│                                                    │
│  Restart your agent to load the MCP server.        │
│  Then tell me what you want to build.              │
└────────────────────────────────────────────────────┘
```
