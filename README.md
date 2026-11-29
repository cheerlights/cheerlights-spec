# CheerLights spec

The files every CheerLights library and app test against, so that a color reads the same in every language.

[CheerLights](https://cheerlights.com) is a network of lights around the world that all show the same color, and anyone can set it.
Its libraries for Rust, Python, MATLAB, and JavaScript, the CheerLights app, and the Bluesky bridge each keep a copy of these files in their tests and check that copy against this repository.
A change here is a change to all of them.

## The files

- [`colors.json`](colors.json): the 11 palette colors in order, with the name and HEX value the feed publishes and the ink (black or white) that reads on each.
- [`message-vectors.json`](message-vectors.json): 20 sentences and the colors each names, in order, each once. "green with envy" names green; "evergreen trees" names none.
- [`message-vectors-extra.json`](message-vectors-extra.json): 4,050 more sentences at the edges of the rule, generated from the reference rule in [`tools/message_vectors.py`](tools/message_vectors.py).
- The Bluetooth light profile and its vectors live with the reference firmware: [`ble-profile.md`](https://github.com/cheerlights/cheerlights-esp32/blob/main/docs/ble-profile.md) and [`ble-vectors.json`](https://github.com/cheerlights/cheerlights-esp32/blob/main/docs/ble-vectors.json).

## The sentence rule

A sentence names a palette color when the color's name appears as a whole word, in any case.
"Old lace" may be written with spaces or hyphens between the words, or none.
A letter, digit, or underscore next to a name joins it to the word; hyphens, `#`, punctuation, emoji, and separate accent marks do not.
What counts as a letter follows Python's `re` module with Unicode 16.0 (Python 3.14), because the reference rule is a Python regular expression.

## Use it

Copy the files into a library's tests, read them there, and add a CI step that fails when the copy differs from this repository:

```bash
curl -fsS https://raw.githubusercontent.com/cheerlights/cheerlights-spec/main/colors.json | cmp - tests/data/colors.json
```

## Change it

1. Change the file, or the rule in `tools/message_vectors.py`.
2. Run `uv run tools/message_vectors.py` to regenerate the extra vectors, then `uv run tools/message_vectors.py --check`.
3. Update every library and the app in the same week, so none of them falls behind.

## License

MIT, see [LICENSE](LICENSE).
