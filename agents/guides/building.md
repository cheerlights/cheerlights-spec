# Building with CheerLights

CheerLights is one color, shared by lights all over the world.
Anyone can change it, and anything that reads it shows the same color within a second or two.
This guide covers how to build something that follows the color: a light, a screen, an app, a bot, or a library.

## The facts to get right

- The color is always one of 11 names: {{palette_names}}.
  The palette, with HEX values, palette order, and the ink (black or white) that reads on each, is [`colors.json`]({{spec_raw}}/colors.json).
- The feed's green is `#008000` and its oldlace is `#fdf5e6`.
  Use the HEX the feed publishes, or the HEX in `colors.json`, instead of a color table from memory.
- Names arrive in lowercase.
  Compare them ignoring case, and read "Old Lace", "old-lace", and "oldlace" as `oldlace`.
  Read "warmwhite" and "warm white" as `oldlace` too: it is the color's original name, changed to oldlace to match the HTML color name (back then a color had to be one word), and older history and older code still use it. Anything you publish says `oldlace`.
- Times are UTC.
- Reading is free and needs no account or key.
- There is no public API for setting the color.
  People set it from the [CheerLights app for Android]({{set.android_app}}), with the `/cheerlights` command on the [CheerLights Discord]({{set.discord}}), or with a Bluesky post such as `#cheerlights red` (one change per person every {{set.rate_limit_seconds}} seconds).
  Don't build anything that claims to set it another way.

## Follow the color over MQTT

Subscribe to the broker instead of polling.

- Broker `{{read.mqtt.host}}`, port {{read.mqtt.port}}, no username or password, no TLS.
- Topic `color` carries the name (`red`); topic `hex` carries the HEX value (`#ff0000`).
  `cheerlights` and `cheerlightsRGB` are the original topics with the same values, and many older projects use them.
- Every topic holds a retained message, so the current color arrives as soon as you subscribe.
  A light needs no separate first read.
- Subscribe again after every reconnect, and wait a few seconds between attempts, so an outage does not turn into a reconnect storm.
- A payload that is not a palette name or a `#rrggbb` value changes nothing: keep showing the last color.

In a web page served over `https`, a browser cannot open the broker's WebSocket port ({{read.mqtt.websocket_port}}), because it has no TLS.
Read ThingSpeak from the page instead.

## Read the color over HTTP

When MQTT is not available, read ThingSpeak channel {{read.thingspeak.channel}}:

- `{{read.thingspeak.last}}`: the name in `field1`, the HEX in `field2`, and the time in `created_at`.
- `{{read.thingspeak.name}}` and `{{read.thingspeak.hex}}`: plain text, with no JSON to parse, which suits a small board.

Wait at least 15 seconds between reads, the floor the MATLAB package uses, and give each request a timeout.
History is `{{read.thingspeak.history}}?results=N` with N up to {{read.thingspeak.max_results}}, oldest first.
Old entries are not uniform: before 2015 `field2` is empty, and some 2017 HEX values are uppercase, so lowercase them and fall back to the name.

## Use a library when one fits

{{libraries_short}}

The [libraries guide](libraries.md) compares what each one covers.
[cheerlights.github.io]({{front_door.url}}) lists every library and project in the CheerLights organization, with its current version.
For a new library or app, copy `colors.json` and `message-vectors.json` from the [CheerLights spec]({{spec}}) into its tests, and fail CI when a copy differs from the spec repository.

## Find the color named in a sentence

To turn a chat message or a post into a color, use the sentence rule: the palette names that appear as whole words, in any case, in order, each once.
"green with envy" names green; "evergreen trees" names none.
Don't write a regular expression from scratch.
Use the Rust crate, or implement the rule from the [sentence rule guide](sentence-rule.md) and test it against all {{vectors_shared}} vectors in `message-vectors.json` and the {{vectors_extra}} in `message-vectors-extra.json`.

## Pick the hardware path

- No code: the [CheerLights firmware]({{projects.esp32-firmware.url}}) installed from the browser (the [first-light guide]({{docs.first_light}}) uses a Waveshare ESP32-S3-Matrix), or [WLED]({{docs.first_light_wled}}) on an ESP32 board, pointed at the broker.
- Arduino IDE: the Arduino library on a Wi-Fi board.
- Rust: the `cheerlights` crate's `no_std` core on an ESP32, ESP32-S3, ESP32-C3, RP2350, or RP2040.
- MicroPython: a Raspberry Pi Pico W or Pico 2 W with a WS2812 strip, listening to the broker; or a Pimoroni Galactic Unicorn or Plasma Stick, set up from a terminal with no code.
- Bluetooth: a light for the CheerLights Android app follows the [CheerLights BLE profile]({{bluetooth.profile}}), version {{bluetooth.protocol_version}}, and its [test vectors]({{bluetooth.vectors}}).

Details for each are in the [lights guide](lights.md).

## Guides

- [feeds.md](feeds.md): every feed, the MQTT topics, setting the color.
- [libraries.md](libraries.md): the official libraries, what each covers, and how to install them.
- [sentence-rule.md](sentence-rule.md): the rule for finding colors in text, and how to test an implementation.
- [lights.md](lights.md): WLED, the CheerLights firmware, Arduino, Rust on a microcontroller, the Pico W, Bluetooth.
- [integrations.md](integrations.md): Home Assistant, web widgets, the terminal, Stream Deck, and MCP servers.
