---
type: llm
weight: 2
---

Pass when the page gets the color in a way a browser allows on an https page: for example reading ThingSpeak channel 1417 over https, or any other https or wss source that serves the CheerLights color.
Fail when it connects to `ws://mqtt.cheerlights.com:9001` or any other plain `ws://` or `http://` address, which a browser blocks on an https page.
