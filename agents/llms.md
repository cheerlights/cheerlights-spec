# CheerLights

> {{summary}}

Every open source CheerLights project is in the CheerLights organization on GitHub, {{github}}.
Start at [cheerlights.github.io]({{front_door.url}}), {{front_door.about}}.

The current color has two forms: a name (for example `red`) and a HEX value (for example `#ff0000`).
All feeds below carry the same color at the same time.
For real-time updates, subscribe over MQTT instead of polling.

The main ways to set the color are below; bots on Mastodon and Telegram can set it too, but they are not always running. There is no public API for setting it.

- The CheerLights app for Android: pick a color in the [app]({{set.android_app}}) on Google Play.
- Discord: the `/cheerlights` command on the CheerLights Discord.
- Bluesky: a post that tags `#cheerlights` or mentions `@cheerlights.bsky.social` and names a color, such as `#cheerlights red`. A reply to a post by @cheerlights.bsky.social that is only a color also counts. Several colors in one post are applied in the order written.

## Read the current color

- [Color name (text)]({{read.thingspeak.name}}): ThingSpeak channel {{read.thingspeak.channel}}, field1. Also `.json` and `.xml`.
- [HEX value (text)]({{read.thingspeak.hex}}): ThingSpeak channel {{read.thingspeak.channel}}, field2. Also `.json` and `.xml`.
- [Name, HEX, and time (JSON)]({{read.thingspeak.last}}): the latest change.
- [Recent history]({{read.thingspeak.history}}): every change with its time, name in `field1`, HEX in `field2`, oldest first. Add `?results=N` for up to {{read.thingspeak.max_results}} entries.
- [Adafruit IO color feed]({{read.adafruit_io.color}}): user `{{read.adafruit_io.user}}`, feeds `color` and `hex` (`.../feeds/hex/data` for HEX).

## MQTT

Broker `{{read.mqtt.host}}`, port {{read.mqtt.port}}, no login. Each topic holds a retained message with the current value.

{{mqtt_topics}}

## Colors

The color is always one of these eleven names:
{{palette_hex}}.
The palette in order, with the ink that reads on each: [colors.json]({{spec_raw}}/colors.json).

## Build with CheerLights

- [Building with CheerLights]({{guide_url:building}}): the patterns for a light, app, or library that follows the color (MQTT with the retained color first, the published HEX values, polling limits, which library fits).
- [CheerLights spec]({{spec}}): the files every library tests against, including the palette, the sentence rule's test vectors, and the facts this file is built from ([cheerlights.json]({{spec_raw}}/cheerlights.json)).
- [Sentence rule]({{guide_url:sentence-rule}}): how a sentence such as "green with envy" names a color, with {{vectors_total}} test vectors.
- [CheerLights BLE profile]({{bluetooth.profile}}): how a phone sends the color to a Bluetooth light, with [test vectors]({{bluetooth.vectors}}).
- [Agent skill]({{spec}}/tree/main/plugins/cheerlights): these guides as a skill for coding agents.
  In Claude Code: `{{agents.plugin.install}}`.

## MCP server

- [Hosted MCP server]({{agents.mcp.url}}): a remote MCP server over Streamable HTTP at `{{agents.mcp.url}}`, with nothing to install. Read-only tools: {{mcp_tools}}. In Claude Code, `{{agents.mcp.add}}`. Its server card is at [/.well-known/mcp/server-card.json]({{agents.mcp.server_card}}). It reads the color; it cannot set it.
- [cheerlights-mcp on PyPI]({{projects.mcp.url}}): an MCP server with tools for the current color, recent history, color statistics, search, and HEX and RGB values. Run it with `{{agents.mcp_local.run}}`; in Claude Code, `{{agents.mcp_local.add}}`. It reads the color; it cannot set it.

## Docs

- [Learn about CheerLights]({{docs.learn}}): the system, every feed, MQTT topics, and how to set the color.
- [Build Your First CheerLights Light]({{docs.first_light}}): the CheerLights firmware on a Waveshare ESP32-S3-Matrix, installed from the browser, with no wiring and no code; it gets the color over Wi-Fi, or over Bluetooth from the CheerLights app.
- [Build Your First CheerLights Light with WLED]({{docs.first_light_wled}}): an LED strip that follows the CheerLights color, with no code to write.
- [Change the CheerLights color]({{set.guide}}): every way to set the color.
- [Build a CheerLights display]({{docs.build}}): hardware projects.
- [CheerLights + WLED]({{docs.wled}}): WLED setup.
- [CheerLights Discord]({{set.discord}}): where the color is set with `/cheerlights`.
- [CheerLights on Bluesky]({{set.bluesky_guide}}): setting the color with a Bluesky post. Account: [@cheerlights.bsky.social]({{set.bluesky}}).
- [CheerLights apps]({{docs.apps}}): the CheerLights app for Android.
- [CheerLights community]({{docs.community}}): Discord, GitHub, the livestream, and new posts by email.

## Code

- [cheerlights.github.io]({{front_door.url}}): {{front_door.about}}.
- [CheerLights on GitHub]({{github}}): all official libraries and examples.
{{libraries_links}}
{{projects_links}}

Earlier examples that still work as references for their boards:

{{examples_links}}

## Optional

- [ThingSpeak channel {{read.thingspeak.channel}}]({{read.thingspeak.page}}): charts of the color history.
- [Live stream on Twitch]({{docs.twitch}})
- [Blog]({{docs.blog}}): projects and news.
- [Full text]({{agents.llms_full}}): this file with every guide written out.
