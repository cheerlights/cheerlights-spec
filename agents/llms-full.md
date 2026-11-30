# CheerLights

> {{summary}}

This file is the long form of {{agents.llms}}: how CheerLights works, every feed, how the color is set, how to build with it, and every guide, as plain text.
The short form, with links only, is {{agents.llms}}.

## What is CheerLights?

CheerLights is a free IoT project for beginners and makers: a global network of lights that all show the same color, and anyone can change that color.
Hans Scharler started it in 2011 (https://cheerlights.com/the-cheerlights-origin-story/).
Reading the color is free and needs no account or key, so any light, screen, or program that can load a web address or subscribe to MQTT can follow it.
Every open source CheerLights project is in the CheerLights organization on GitHub, {{github}}.
Start at {{front_door.url}}, {{front_door.about}}.

How it works: the CheerLights service listens for colors on Discord and Bluesky.
When someone sets one of the eleven colors, the service updates ThingSpeak channel {{read.thingspeak.channel}}, the cheerlights feeds on Adafruit IO, and the CheerLights MQTT broker.
Devices and apps read or subscribe to any of them and show the latest color, usually within a second or two of the change.

{{include:feeds}}

{{include:building}}

{{include:libraries}}

{{include:sentence-rule}}

{{include:lights}}

{{include:integrations}}

## More

- Build page, every guide: {{docs.build}}
- Learn page, the API reference: {{docs.learn}}
- Change the color: {{set.guide}}
- The spec and the facts this file is built from: {{spec}}
- Live stream on Twitch: {{docs.twitch}}
- Blog, projects and news: {{docs.blog}}
- Every project and library, with current versions: {{front_door.url}}
- Code: {{github}}
