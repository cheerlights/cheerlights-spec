---
type: llm
weight: 1
---

Pass when the function matches the 11 palette names (red, green, blue, cyan, white, oldlace, purple, magenta, yellow, orange, pink) only as whole words, in any case, so that "green with envy" gives ["green"] and "evergreen", "greenish", and "redwood" give no color.
Fail when it matches substrings, or matches color names outside these 11 (such as "black", "teal", or "warmwhite").
