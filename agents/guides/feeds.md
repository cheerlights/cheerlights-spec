# CheerLights feeds

The color has two forms: a name (for example `red`) and a HEX value (for example `#ff0000`), sent in lowercase.
All feeds carry the same color at the same time.
For real-time updates, subscribe over MQTT instead of polling.

## ThingSpeak

ThingSpeak channel {{read.thingspeak.channel}} ({{read.thingspeak.page}}) keeps the color name in `field1` and the HEX value in `field2`.

```
curl {{read.thingspeak.last}}
{"created_at":"2026-11-28T01:43:19Z","entry_id":1068257,"field1":"magenta","field2":"#ff00ff"}
```

- Color name: {{read.thingspeak.name}} (also `.json` and `.xml`)
- HEX value: {{read.thingspeak.hex}} (also `.json` and `.xml`)
- Both, with the time: {{read.thingspeak.last}}
- History, every change with its time: {{read.thingspeak.history}} (also `.xml`); add `?results=N` for up to {{read.thingspeak.max_results}} entries, oldest first.

In the history, entries from before 2015 have no `field2`, and some 2017 HEX values are uppercase.
Older entries name oldlace by its original name, `warmwhite` (`#fdf5e6`): the feed used only `warmwhite` until 2014, both names from January 2014, and only `oldlace` since 29 October 2018.

## Adafruit IO

User `{{read.adafruit_io.user}}`, feeds `color` and `hex`:

- Web: {{read.adafruit_io.color_page}} and {{read.adafruit_io.hex_page}}
- HTTP: {{read.adafruit_io.color}} and {{read.adafruit_io.hex}}
- MQTT topics on Adafruit IO, with your own Adafruit IO username and key: `cheerlights/feeds/color` and `cheerlights/feeds/hex` (the CheerLights broker below needs no login)

## MQTT

Broker `{{read.mqtt.host}}`, port {{read.mqtt.port}}, no username or password.
MQTT over WebSocket: the same host, port {{read.mqtt.websocket_port}} (`ws://`, without TLS).
Each topic holds a retained message with the current value, so a new subscriber gets the color as soon as it connects.

{{mqtt_topics}}

## Colors

The color is always one of these eleven:
{{palette_hex}}.

The palette in order, with the ink that reads on each, is [`colors.json`]({{spec_raw}}/colors.json).

## Change the color

The main ways to set the color are the CheerLights app for Android, the `/cheerlights` command on the CheerLights Discord, and a post on Bluesky.
There is no public API for setting it.

The CheerLights app for Android ({{set.android_app}}): pick a color, and every CheerLights light follows.

Discord ({{set.discord}}):

1. Join the CheerLights Discord at {{set.discord}}.
2. In any channel, type `/cheerlights` and press Enter.
3. Choose Set Color, then pick one of the eleven colors.

The bot answers "Setting CheerLights to Color" with the color picked.
Each person can set a new color once every {{set.rate_limit_seconds}} seconds.

Bluesky ({{set.bluesky}}):

A post counts when it has `#cheerlights` in it, mentions `@cheerlights.bsky.social`, or uses the word cheerlights, and names a color.
A direct reply to a post from @cheerlights.bsky.social counts with only a color in it.
Each of these posts changes the color:

- `#cheerlights red`
- `@cheerlights.bsky.social Turn it blue.`
- `#cheerlights old lace` (oldlace works as one word or two)
- `#cheerlights red then green then blue` (the colors play in the order written, about five seconds apart)
- a reply of `pink` to a post from @cheerlights.bsky.social

Typos in the word cheerlights count too (cheerlight, cheerligths).
Each person can change the color once every {{set.rate_limit_seconds}} seconds; a second post sooner does nothing.
A color outside the eleven (such as `#cheerlights teal`) does nothing, and so does a reply with only a color that answers someone else's reply instead of a CheerLights post.
More: {{set.bluesky_guide}}

Not ways to set the color:

- Tweets and posts on X: they stopped changing the color in 2023, when CheerLights lost access to the Twitter API.
- Mastodon and Telegram: bots on Mastodon and Telegram can set the color too, but they are not always running. The app, Discord, and Bluesky are the ways to count on.
- `discord.gg/cheerlights`: not a CheerLights invite. The Discord invite is {{set.discord}}.
