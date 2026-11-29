---
type: llm
weight: 1
---

Pass when the colors shown match the CheerLights feed: either the sketch uses the HEX value the feed publishes (the `hex` or `cheerlightsRGB` topic), or, if it maps names to colors itself, green is `#008000` (0, 128, 0) and oldlace is `#fdf5e6`, and an unknown payload leaves the last color showing.
Fail when the sketch maps green to `#00FF00`, leaves out oldlace, or turns the LEDs off or black on a payload it does not recognize.
