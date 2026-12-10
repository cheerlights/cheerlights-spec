# CheerLights feeds

The color has two forms: a name (for example `red`) and a HEX value (for example `#ff0000`), sent in lowercase.
All feeds carry the same color at the same time.
For real-time updates, subscribe over MQTT instead of polling.

## ThingSpeak

ThingSpeak channel 1417 (https://thingspeak.com/channels/1417) keeps the color name in `field1` and the HEX value in `field2`.

```
curl https://api.thingspeak.com/channels/1417/feeds/last.json
{"created_at":"2026-11-28T01:43:19Z","entry_id":1068257,"field1":"magenta","field2":"#ff00ff"}
```

- Color name: https://api.thingspeak.com/channels/1417/field/1/last.txt (also `.json` and `.xml`)
- HEX value: https://api.thingspeak.com/channels/1417/field/2/last.txt (also `.json` and `.xml`)
- Both, with the time: https://api.thingspeak.com/channels/1417/feeds/last.json
- History, every change with its time: https://api.thingspeak.com/channels/1417/feeds.json (also `.xml`); add `?results=N` for up to 8000 entries, oldest first.

In the history, entries from before 2015 have no `field2`, and some 2017 HEX values are uppercase.
Older entries name oldlace by its original name, `warmwhite` (`#fdf5e6`): the feed used only `warmwhite` until 2014, both names from January 2014, and only `oldlace` since 29 October 2018.

## Adafruit IO

User `cheerlights`, feeds `color` and `hex`:

- Web: https://io.adafruit.com/cheerlights/feeds/color and https://io.adafruit.com/cheerlights/feeds/hex
- HTTP: https://io.adafruit.com/api/v2/cheerlights/feeds/color/data and https://io.adafruit.com/api/v2/cheerlights/feeds/hex/data
- MQTT topics on Adafruit IO, with your own Adafruit IO username and key: `cheerlights/feeds/color` and `cheerlights/feeds/hex` (the CheerLights broker below needs no login)

## MQTT

Broker `mqtt.cheerlights.com`, port 1883, no username or password.
MQTT over WebSocket: the same host, port 9001 (`ws://`, without TLS).
Each topic holds a retained message with the current value, so a new subscriber gets the color as soon as it connects.

- `color`: the color name
- `colour`: the color name, same as `color`
- `hex`: the HEX value
- `wled/col`: the HEX value, for WLED devices
- `wled/color/set`: the HEX value, for WLED devices
- `cheerlights`: the color name (the original topic, still published)
- `cheerlightsRGB`: the HEX value (the original topic, still published)

## Colors

The color is always one of these eleven:
red (#ff0000), green (#008000), blue (#0000ff), cyan (#00ffff), white (#ffffff), oldlace (#fdf5e6), purple (#800080), magenta (#ff00ff), yellow (#ffff00), orange (#ffa500), pink (#ffc0cb).

The palette in order, with the ink that reads on each, is [`colors.json`](https://raw.githubusercontent.com/cheerlights/cheerlights-spec/main/colors.json).

## Change the color

The main ways to set the color are the CheerLights app for Android, the `/cheerlights` command on the CheerLights Discord, and a post on Bluesky.
There is no public API for setting it.

The CheerLights app for Android (https://play.google.com/store/apps/details?id=com.cheerlights.app): pick a color, and every CheerLights light follows.

Discord (https://cheerlights.com/discord):

1. Join the CheerLights Discord at https://cheerlights.com/discord.
2. In any channel, type `/cheerlights` and press Enter.
3. Choose Set Color, then pick one of the eleven colors.

The bot answers "Setting CheerLights to Color" with the color picked.
Each person can set a new color once every 30 seconds.

Bluesky (https://bsky.app/profile/cheerlights.bsky.social):

A post counts when it has `#cheerlights` in it, mentions `@cheerlights.bsky.social`, or uses the word cheerlights, and names a color.
A direct reply to a post from @cheerlights.bsky.social counts with only a color in it.
Each of these posts changes the color:

- `#cheerlights red`
- `@cheerlights.bsky.social Turn it blue.`
- `#cheerlights old lace` (oldlace works as one word or two)
- `#cheerlights red then green then blue` (the colors play in the order written, about five seconds apart)
- a reply of `pink` to a post from @cheerlights.bsky.social

Typos in the word cheerlights count too (cheerlight, cheerligths).
Each person can change the color once every 30 seconds; a second post sooner does nothing.
A color outside the eleven (such as `#cheerlights teal`) does nothing, and so does a reply with only a color that answers someone else's reply instead of a CheerLights post.
More: https://cheerlights.com/cheerlights-on-bluesky/

Not ways to set the color:

- Tweets and posts on X: they stopped changing the color in 2023, when CheerLights lost access to the Twitter API.
- Mastodon and Telegram: bots on Mastodon and Telegram can set the color too, but they are not always running. The app, Discord, and Bluesky are the ways to count on.
- `discord.gg/cheerlights`: not a CheerLights invite. The Discord invite is https://cheerlights.com/discord.
