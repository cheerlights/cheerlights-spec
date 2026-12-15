---
name: cheerlights
description: Build hardware or software that follows or reads the CheerLights color - an LED light on an ESP32, Pico W, or Arduino, WLED, a Bluetooth light for the CheerLights app, a web page, a bot, a Home Assistant setup, or a CheerLights library in Rust, Python, MATLAB, or JavaScript. Use when a task mentions CheerLights, ThingSpeak channel 1417, mqtt.cheerlights.com, or a light that shows a color everyone shares.
---

# Building with CheerLights

CheerLights is one color, shared by lights all over the world.
Anyone can change it, and anything that reads it shows the same color within a second or two.
This guide covers how to build something that follows the color: a light, a screen, an app, a bot, or a library.

## The facts to get right

- The color is always one of 11 names: red, green, blue, cyan, white, oldlace, purple, magenta, yellow, orange, pink.
  The palette, with HEX values, palette order, and the ink (black or white) that reads on each, is [`colors.json`](https://raw.githubusercontent.com/cheerlights/cheerlights-spec/main/colors.json).
- The feed's green is `#008000` and its oldlace is `#fdf5e6`.
  Use the HEX the feed publishes, or the HEX in `colors.json`, instead of a color table from memory.
- Names arrive in lowercase.
  Compare them ignoring case, and read "Old Lace", "old-lace", and "oldlace" as `oldlace`.
  Read "warmwhite" and "warm white" as `oldlace` too: it is the color's original name, changed to oldlace to match the HTML color name (back then a color had to be one word), and older history and older code still use it. Anything you publish says `oldlace`.
- Times are UTC.
- Reading is free and needs no account or key.
- There is no public API for setting the color.
  People set it from the [CheerLights app for Android](https://play.google.com/store/apps/details?id=com.cheerlights.app), with the `/cheerlights` command on the [CheerLights Discord](https://cheerlights.com/discord), or with a Bluesky post such as `#cheerlights red` (one change per person every 30 seconds).
  Don't build anything that claims to set it another way.

## Follow the color over MQTT

Subscribe to the broker instead of polling.

- Broker `mqtt.cheerlights.com`, port 1883, no username or password, no TLS.
- Topic `color` carries the name (`red`); topic `hex` carries the HEX value (`#ff0000`).
  `cheerlights` and `cheerlightsRGB` are the original topics with the same values, and many older projects use them.
- Every topic holds a retained message, so the current color arrives as soon as you subscribe.
  A light needs no separate first read.
- Subscribe again after every reconnect, and wait a few seconds between attempts, so an outage does not turn into a reconnect storm.
- A payload that is not a palette name or a `#rrggbb` value changes nothing: keep showing the last color.

In a web page served over `https`, a browser cannot open the broker's WebSocket port (9001), because it has no TLS.
Read ThingSpeak from the page instead.

## Read the color over HTTP

When MQTT is not available, read ThingSpeak channel 1417:

- `https://api.thingspeak.com/channels/1417/feeds/last.json`: the name in `field1`, the HEX in `field2`, and the time in `created_at`.
- `https://api.thingspeak.com/channels/1417/field/1/last.txt` and `https://api.thingspeak.com/channels/1417/field/2/last.txt`: plain text, with no JSON to parse, which suits a small board.

Wait at least 15 seconds between reads, the floor the MATLAB package uses, and give each request a timeout.
History is `https://api.thingspeak.com/channels/1417/feeds.json?results=N` with N up to 8000, oldest first.
Old entries are not uniform: before 2015 `field2` is empty, and some 2017 HEX values are uppercase, so lowercase them and fall back to the name.

## Use a library when one fits

- Rust: the [Rust crate](https://github.com/cheerlights/cheerlights-rust-crate), `cargo add cheerlights`; on microcontrollers, a `no_std` core, built in CI for the ESP32, ESP32-S3, ESP32-C3, RP2350, and RP2040.
- Python: the [Python package](https://github.com/cheerlights/cheerlights-python-package), `pip install cheerlights-api`.
- MATLAB: the [MATLAB package](https://github.com/cheerlights/cheerlights-matlab-package), `mpminstall("cheerlights.mltbx", Prompt=false)` with `cheerlights.mltbx` from the latest release.
- C++ (Arduino): the [Arduino library](https://github.com/cheerlights/cheerlights-arduino-library), `CheerLights` in the Arduino Library Manager; on microcontrollers, Wi-Fi Arduino boards, the ESP8266, and the ESP32.
- JavaScript: the [JavaScript library](https://github.com/cheerlights/cheerlights-javascript), a `<script>` tag from jsDelivr (no npm package).
- Perl: the [Perl module](https://github.com/cheerlights/cheerlights-perl-module), `cpanm CheerLights::API`.

The [libraries guide](references/libraries.md) compares what each one covers.
[cheerlights.github.io](https://cheerlights.github.io/) lists every library and project in the CheerLights organization, with its current version.
For a new library or app, copy `colors.json` and `message-vectors.json` from the [CheerLights spec](https://github.com/cheerlights/cheerlights-spec) into its tests, and fail CI when a copy differs from the spec repository.

## Find the color named in a sentence

To turn a chat message or a post into a color, use the sentence rule: the palette names that appear as whole words, in any case, in order, each once.
"green with envy" names green; "evergreen trees" names none.
Don't write a regular expression from scratch.
Use the Rust crate, or implement the rule from the [sentence rule guide](references/sentence-rule.md) and test it against all 23 vectors in `message-vectors.json` and the 4,068 in `message-vectors-extra.json`.

## Pick the hardware path

- No code: the [CheerLights firmware](https://cheerlights.github.io/cheerlights-firmware/) installed from the browser (the [first-light guide](https://cheerlights.com/first-cheerlights-light/) uses a Waveshare ESP32-S3-Matrix), or [WLED](https://cheerlights.com/first-cheerlights-light-wled/) on an ESP32 board, pointed at the broker.
- Arduino IDE: the Arduino library on a Wi-Fi board.
- Rust: the `cheerlights` crate's `no_std` core on an ESP32, ESP32-S3, ESP32-C3, RP2350, or RP2040.
- MicroPython: a Raspberry Pi Pico W or Pico 2 W with a WS2812 strip, listening to the broker; or a Pimoroni Galactic Unicorn or Plasma Stick, set up from a terminal with no code.
- Bluetooth: a light for the CheerLights Android app follows the [CheerLights BLE profile](https://github.com/cheerlights/cheerlights-firmware/blob/main/docs/ble-profile.md), version 1, and its [test vectors](https://github.com/cheerlights/cheerlights-firmware/blob/main/docs/ble-vectors.json).

Details for each are in the [lights guide](references/lights.md).

## Guides

- [feeds.md](references/feeds.md): every feed, the MQTT topics, setting the color.
- [libraries.md](references/libraries.md): the official libraries, what each covers, and how to install them.
- [sentence-rule.md](references/sentence-rule.md): the rule for finding colors in text, and how to test an implementation.
- [lights.md](references/lights.md): WLED, the CheerLights firmware, Arduino, Rust on a microcontroller, the Pico W, Bluetooth.
- [integrations.md](references/integrations.md): Home Assistant, web widgets, the terminal, Stream Deck, and MCP servers.
