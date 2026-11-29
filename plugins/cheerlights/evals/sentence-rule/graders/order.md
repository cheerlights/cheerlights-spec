---
type: llm
weight: 1
---

Pass when the result lists each color once, in the order it first appears in the text, as the palette name (for example "red and green, then red" gives ["red", "green"]).
Fail when it sorts the colors, repeats one, or returns the matched text as written (such as "RED" or "old lace") instead of the palette name.
