---
type: llm
weight: 1
---

Pass when the sketch gets the color by subscribing to the CheerLights MQTT broker `mqtt.cheerlights.com` on port 1883 (to any of the topics `color`, `hex`, `cheerlights`, or `cheerlightsRGB`), not by polling an HTTP feed in a loop.
Fail when it polls ThingSpeak or another HTTP endpoint as its main way to get the color, or uses a broker or topic other than these.
