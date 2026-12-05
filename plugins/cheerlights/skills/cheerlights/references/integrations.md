# CheerLights integrations

Ready-made ways to show the CheerLights color, and the servers that let an AI assistant read it.

## Home Assistant

https://cheerlights.com/cheerlights-home-assistant/ (source and full tutorial: https://github.com/cheerlights/cheerlights-home-assistant)

The CheerLights integration adds the color as a sensor (with HEX and RGB values and the time it was set, over MQTT), a Follow switch that changes the lights you pick to each new color (by default only lights that are already on), and CheerLights ESP32 lights as devices.
A picked light that comes on later, such as a porch bulb on a timer, takes the current color as it comes on.
Each CheerLights light's device page has an Animation list with the light's own animations by name; an automation can set it with `select.select_option`.

On Home Assistant 2026.11 or later, open Settings, Marketplace, Add from link, and paste https://github.com/cheerlights/cheerlights-home-assistant.
On 2026.3 to 2026.10, add the same link in HACS under Custom repositories, type Integration.
Download CheerLights, restart Home Assistant, then add the integration under Settings, Devices and services.
Version 0.3.1 needs Home Assistant 2026.3 or later.

## A web page: JavaScript widgets

https://cheerlights.com/cheerlights-javascript-widgets/ (source: https://github.com/cheerlights/cheerlights-javascript-widgets)

Pages that show the live color, to embed in an iframe on a website, a WordPress blog (Shortcode block), or a Home Assistant dashboard (Webpage card):

- Solid color: https://widgets.cheerlights.com/color.html
- CheerLights logo: https://widgets.cheerlights.com/logo.html
- FearLights logo: https://widgets.cheerlights.com/fearlights.html
- Snow: https://widgets.cheerlights.com/snow.html
- Lanterns: https://widgets.cheerlights.com/lanterns.html
- Leaves: https://widgets.cheerlights.com/leaves.html
- Aurora: https://widgets.cheerlights.com/aurora.html
- Particle: https://widgets.cheerlights.com/particle.html
- Digital clock: https://widgets.cheerlights.com/clock.html

## A terminal: CheerLights Terminal

https://cheerlights.com/cheerlights-terminal-live-dashboard/ (source: https://github.com/cheerlights/cheerlights-terminal)

A live dashboard of the color in your terminal, following the `cheerlights` and `cheerlightsRGB` MQTT topics, with ThingSpeak as a fallback.
Needs Python 3.13 or newer and uv, on Windows, macOS, or Linux.

```
uv tool install git+https://github.com/cheerlights/cheerlights-terminal.git
uv tool update-shell
cheerlights
```

Try it once without installing: `uvx --from git+https://github.com/cheerlights/cheerlights-terminal.git cheerlights`.
`cheerlights --once` prints the color and exits; `cheerlights --zen` fills the window with the color.

## Elgato Stream Deck

https://cheerlights.com/stream-deck-plugin-bubbles-aurora/ (plugin: https://marketplace.elgato.com/product/cheerlights-92a7e529-1b18-40ac-baa9-64c13b6bf201)

A plugin that shows and animates the current color on Stream Deck keys.

## AI assistants and agents

- MCP server, hosted: https://cheerlights.com/mcp, over Streamable HTTP, with nothing to install. Read-only tools: `get_current_cheerlights_color`, `get_cheerlights_history`, `analyze_color_statistics`, `search_colors`, `get_hex_color_code`, `find_colors_in_text`, `get_cheerlights_guide`, `search_cheerlights_site`, `get_cheerlights_page`, `list_recent_posts`. In Claude Code: `claude mcp add --transport http cheerlights https://cheerlights.com/mcp`. Server card: https://cheerlights.com/.well-known/mcp/server-card.json
- MCP server, local: `uvx cheerlights-mcp` (https://pypi.org/project/cheerlights-mcp/); in Claude Code, `claude mcp add cheerlights -- uvx cheerlights-mcp`. Source and full tool reference: https://github.com/cheerlights/cheerlights-mcp
- Both read the color; neither can set it.
  The hosted server does not keep your IP address or store tool arguments: https://cheerlights.com/mcp-privacy/
- A skill for coding agents that carries these guides; in Claude Code, install it with `/plugin install cheerlights --marketplace cheerlights/cheerlights-spec`.
  It also connects the hosted MCP server.
  Other agents can copy the [`cheerlights` skill folder](https://github.com/cheerlights/cheerlights-spec/tree/main/plugins/cheerlights/skills/cheerlights).
- https://cheerlights.com/llms.txt and https://cheerlights.com/llms-full.txt: the same facts for any language model.
