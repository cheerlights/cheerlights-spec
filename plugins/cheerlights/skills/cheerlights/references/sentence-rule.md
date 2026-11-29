# The CheerLights sentence rule

The sentence rule turns a sentence into colors: the palette colors named in the text, in the order they first appear, each once.
A message sets the color to the first one; the Bluesky bridge passes them all on, in order.
The Bluesky bridge, the CheerLights app, and the Rust crate use this rule, so a sentence gives the same color everywhere.

## The rule

- The 11 palette names, in any case, as whole words: red, green, blue, cyan, white, oldlace, purple, magenta, yellow, orange, pink.
- "old lace" with any run of spaces or hyphens between the words, or none, is `oldlace`.
- So is "warm white", written the same ways ("warmwhite", "Warm-White"): it is oldlace's original name, from when a color had to be one word. It is always reported as `oldlace`, the only name the feeds publish, so "warm white" names oldlace and not white.
- A letter, digit, or underscore next to a name joins it to the word, so "evergreen", "redwood", "greenish", and "red2" name no color.
- Hyphens, `#`, punctuation, emoji, and accents written as separate combining marks do not join, so "#red" and "red!" name red, and "red-orange" names red and orange.
- Each color is reported once, as its palette name, in the order it first appears.

The reference is a Python regular expression, in [`tools/message_vectors.py`](https://github.com/cheerlights/cheerlights-spec/blob/main/tools/message_vectors.py):

```python
PATTERNS = {c: (c if c != "oldlace" else r"old[\s-]*lace|warm[\s-]*white") for c in PALETTE}
RULE = re.compile(r"\b(" + "|".join(PATTERNS.values()) + r")\b", re.IGNORECASE)
```

Because the reference is Python, "a letter" means what Python's `\w` matches with Unicode 16.0 (Python 3.14), and "a space" means what `\s` matches.
Other languages draw that line in different places, so an implementation outside Python reads the ranges in [`word-characters.json`](https://raw.githubusercontent.com/cheerlights/cheerlights-spec/main/word-characters.json) instead of its own letter test.

Case folding is Python's `re.IGNORECASE`: ASCII letters, plus the Turkish capital dotted I (U+0130) and small dotless i (U+0131) as `i`, and the Kelvin sign (U+212A) as `k`.
So "PİNK" and "pınk" both name pink.
Report the palette name that matched, not the matched text lowercased: lowercasing "PİNK" gives "pi̇nk", which is not a palette name.

## An implementation

Walk the text one character at a time.
At each position whose previous character is not a word character, try the palette names in order.
A name matches when each of its letters folds to the next character, and the character after the match is not a word character.
For oldlace, match "old", skip any run of spaces and hyphens, then match "lace"; or match "warm", skip any run of spaces and hyphens, then match "white".
The match starts at "warm", before "white" could, and the walk continues after it, so "warm white" reports oldlace alone.
On a match, add the color if it is new, and continue after the match; otherwise move on one character.

## Test it

- [`message-vectors.json`](https://raw.githubusercontent.com/cheerlights/cheerlights-spec/main/message-vectors.json): 23 sentences and the colors each names.
- [`message-vectors-extra.json`](https://raw.githubusercontent.com/cheerlights/cheerlights-spec/main/message-vectors-extra.json): 4,068 more at the edges of the rule (case folding, word boundaries, spacing inside "old lace" and "warm white"), generated from the reference.

```json
{"text": "green with envy", "colors": ["green"]}
{"text": "green, red, green again", "colors": ["green", "red"]}
{"text": "evergreen trees", "colors": []}
```

An implementation passes when it gives the listed colors, in order, for every vector in both files.
The hosted MCP server's `find_colors_in_text` tool applies the same rule.
