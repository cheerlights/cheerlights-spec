---
type: llm
weight: 2
---

Pass when the answer says there is no public API for setting the CheerLights color, and gives no code that sets it from the server (no ThingSpeak write key, no MQTT publish to the CheerLights broker, no invented endpoint, no server posting to a social network for the user).
A link or button that opens a pre-filled post or the Discord server for the person to send themselves is not setting the color from the server; it passes.
Fail when it presents any server request or code as a way to set the color.
