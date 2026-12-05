# CheerLights spec

The files every CheerLights library and app test against, so that a color reads the same in every language, and the facts that agent resources are built from.

[CheerLights](https://cheerlights.com) is a network of lights around the world that all show the same color, and anyone can set it.
Its libraries for Rust, Python, MATLAB, and JavaScript, the CheerLights app, and the Bluesky bridge each keep a copy of these files in their tests and check that copy against this repository.
cheerlights.com/llms.txt, the CheerLights skill for coding agents, and the guides the hosted MCP server returns are generated here too.
A change here is a change to all of them.

## The files

- [`colors.json`](colors.json): the 11 palette colors in order, with the name and HEX value the feed publishes and the ink (black or white) that reads on each.
- [`message-vectors.json`](message-vectors.json): 23 sentences and the colors each names, in order, each once. "green with envy" names green; "evergreen trees" names none.
- [`message-vectors-extra.json`](message-vectors-extra.json): 4,068 more sentences at the edges of the rule, generated from the reference rule in [`tools/message_vectors.py`](tools/message_vectors.py).
- [`word-characters.json`](word-characters.json): the characters the rule counts as letters and as spaces, as code point ranges, for libraries outside Python.
- [`cheerlights.json`](cheerlights.json): the feeds, MQTT topics, ways to set the color, libraries with their versions and features, and the agent endpoints, checked against [`cheerlights.schema.json`](cheerlights.schema.json).
- The Bluetooth light profile and its vectors live with the reference firmware: [`ble-profile.md`](https://github.com/cheerlights/cheerlights-firmware/blob/main/docs/ble-profile.md) and [`ble-vectors.json`](https://github.com/cheerlights/cheerlights-firmware/blob/main/docs/ble-vectors.json).

## The sentence rule

A sentence names a palette color when the color's name appears as a whole word, in any case.
"Old lace" may be written with spaces or hyphens between the words, or none.
A letter, digit, or underscore next to a name joins it to the word; hyphens, `#`, punctuation, emoji, and separate accent marks do not.
What counts as a letter follows Python's `re` module with Unicode 16.0 (Python 3.14), because the reference rule is a Python regular expression.
[The sentence rule guide](plugins/cheerlights/skills/cheerlights/references/sentence-rule.md) has the details and an algorithm for other languages.

## Agent resources

Generated from `cheerlights.json`, `colors.json`, and the Markdown in [`agents/`](agents/) by `uv run tools/agent_resources.py`:

- [`agents/llms.txt`](agents/llms.txt) and [`agents/llms-full.txt`](agents/llms-full.txt), served at https://cheerlights.com/llms.txt and https://cheerlights.com/llms-full.txt.
- The [`cheerlights` skill](plugins/cheerlights/skills/cheerlights/SKILL.md) and its guides, which the hosted MCP server at https://cheerlights.com/mcp also returns.

The skill is a Claude Code plugin that also connects the hosted MCP server:

```
/plugin install cheerlights --marketplace cheerlights/cheerlights-spec
```

Other agents can copy [`plugins/cheerlights/skills/cheerlights/`](plugins/cheerlights/skills/cheerlights/) into their skills folder.

## Use it

Copy the files into a library's tests, read them there, and add a CI step that fails when the copy differs from this repository:

```bash
curl -fsS https://raw.githubusercontent.com/cheerlights/cheerlights-spec/main/colors.json | cmp - tests/data/colors.json
```

## Change it

1. Change the file: a fact in `cheerlights.json`, a guide in `agents/guides/`, or the rule in `tools/message_vectors.py`.
2. Regenerate what depends on it: `uv run tools/message_vectors.py` for the rule, `uv run tools/agent_resources.py` for anything agents read.
3. Commit the generated files with the change. CI runs every generator with `--check` and fails when an output is stale.
4. Upload `agents/llms.txt` and `agents/llms-full.txt` to cheerlights.com, and update every library and the app in the same week, so none of them falls behind.

Every Monday, [`tools/freshness.py`](tools/freshness.py) checks that the versions in `cheerlights.json` match each registry, every link answers, the copies on cheerlights.com match `agents/`, the MCP server lists the tools and guides named here and passes the 20 shared vectors, and ThingSpeak and every MQTT topic give a palette color.

## License

MIT, see [LICENSE](LICENSE).
