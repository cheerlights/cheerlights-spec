# CheerLights libraries

The official libraries read the CheerLights color in each language.
They are meant to offer the same features under each language's own names, and to pass the same spec files; the table shows what each one covers today.

## What each covers

| | Rust crate | Python package | MATLAB package | Arduino library | JavaScript library | Perl module |
|---|---|---|---|---|---|---|
| Package | [crates.io `cheerlights`](https://crates.io/crates/cheerlights) 0.1.0 | [pypi `cheerlights-api`](https://pypi.org/project/cheerlights-api/) 0.2.0 | [GitHub release](https://github.com/cheerlights/cheerlights-matlab-package/releases/latest) 1.0.0 | [GitHub release](https://github.com/cheerlights/cheerlights-arduino-library/releases/latest) 1.0.5 | [GitHub release](https://github.com/cheerlights/cheerlights-javascript/releases/latest) 1.0.0 | [cpan `CheerLights::API`](https://metacpan.org/pod/CheerLights::API) 1.00 |
| Current color | yes | yes | yes | yes | name and HEX, by callback | yes |
| History | yes | times as text | yes | no | no | yes |
| Palette | yes | name and HEX | HEX and RGB | no | no | name to HEX, with green as `#00FF00` |
| Name and HEX helpers | yes | yes | yes | RGB and HSV of the current color, with green as `0x00FF00` | no | HEX to RGB, and a name check that also accepts `warmwhite` |
| Sentence rule | yes | no | no | no | no | no |
| Live changes | yes | no | `watch` polls every 15 seconds or more | no | no | no |
| Timeouts and errors | yes | yes | yes | a timeout; a failed read keeps the last color | no | warns and returns nothing, with LWP's default timeout |
| Weekly live CI | yes | no | no | no | no | no |
| Microcontrollers | a `no_std` core, built in CI for the ESP32, ESP32-S3, ESP32-C3, RP2350, and RP2040 | no | no | Wi-Fi Arduino boards, the ESP8266, and the ESP32 | no | no |

The shared features:

- Current color: the name, HEX, RGB, and the UTC time it was set.
- History: the last 1 to 8000 changes, oldest first, each with its time.
- Palette: the 11 colors with name, HEX, RGB, palette index, and the ink that reads on each.
- Name and HEX helpers: any case, with "Old Lace", "old-lace", and "oldlace" all read as oldlace.
- Sentence rule: the palette colors named in a sentence, in order, each once.
- Live changes: from the MQTT broker, the retained color first, reconnecting after outages.
- Timeouts and errors: a 10 second timeout, and errors that tell unreachable, not a color, and bad input apart.
- Weekly live CI: the spec files on every push, the live feed and broker weekly.

## Rust

https://github.com/cheerlights/cheerlights-rust-crate, documentation at https://docs.rs/cheerlights.
Rust 1.87 or later.

```bash
cargo add cheerlights --features http
```

```rust
fn main() -> Result<(), cheerlights::Error> {
    let now = cheerlights::current()?;
    let rgb = now.rgb().unwrap_or_default();
    println!("{} {rgb} since {}", now.name.as_deref().unwrap_or("?"), now.set_at);
    Ok(())
}
```

Output from version 0.1.0 on 2026-11-29 (UTC):

```text
orange #ffa500 since 2026-11-29T03:23:23Z
```

The colors named in a sentence, with no network and no allocator:

```rust
use cheerlights::{Color, colors_in, first_color};

assert_eq!(first_color("green with envy"), Some(Color::Green));
assert_eq!(colors_in("red and green for the holidays").as_slice(), &[Color::Red, Color::Green]);
assert!(colors_in("evergreen trees").is_empty());
```

Every change as it happens, with the `mqtt` feature:

```rust
fn main() -> Result<(), cheerlights::Error> {
    for color in cheerlights::mqtt::follow()? {
        match color {
            Ok(color) => println!("{color} {}", color.hex()),
            Err(e) => eprintln!("{e}; reconnecting"),
        }
    }
    Ok(())
}
```

With no features the crate is `no_std` and allocates nothing: the palette, the sentence rule, and parsers for the feed's JSON, its plain-text endpoints, and every MQTT topic, for a board that brings its own HTTP or MQTT client.

## Python

https://github.com/cheerlights/cheerlights-python-package

```
pip install cheerlights-api
```

```python
import cheerlights_api

print(cheerlights_api.get_current_color())       # {'color': 'green', 'hex': '#008000'}
print(cheerlights_api.get_current_color_name())  # 'green'
print(cheerlights_api.get_current_hex())         # '#008000'
for entry in cheerlights_api.get_color_history(5):
    print(f"{entry['timestamp']}: {entry['color']} ({entry['hex']})")
print(cheerlights_api.hex_to_rgb('#008000'))     # (0, 128, 0)
```

The color and hex outputs above are from cheerlights-api 0.2.0 on 2026-11-28; your color will differ.

## MATLAB

https://github.com/cheerlights/cheerlights-matlab-package

The MATLAB package reads the current color, the history, and the palette, and can watch for changes, with no toolboxes beyond MATLAB.
Download `cheerlights.mltbx` from the latest release, then in MATLAB R2026b or later:

```matlab
mpminstall("cheerlights.mltbx", Prompt=false)
cheerlights.currentColor()
```

In MATLAB R2025b, install it with `matlab.addons.install("cheerlights.mltbx")`.

Without the package, one line reads the HEX value:

```matlab
thingspeak_data = webread("https://api.thingspeak.com/channels/1417/field/2/last.json");
color = thingspeak_data.field2
```

## Arduino

https://github.com/cheerlights/cheerlights-arduino-library

The library for Wi-Fi Arduino boards: Arduino MKR1000, MKR WiFi 1010, Uno WiFi Rev2, Mega WiFi Rev2, Uno R4 WiFi, ESP8266, and ESP32.
Install it in the Arduino IDE from Tools, Manage Libraries: search for "CheerLights" and click Install.

- `begin(const char* ssid, const char* password)`: connect to Wi-Fi and start; `begin()` if your sketch manages Wi-Fi itself
- `getCurrentColor()`: fetch the current color from ThingSpeak channel 1417
- `currentColorName()`: the color name, such as "red"
- `currentColorHex()`: the color as a number, such as 0xFF0000
- `currentRed()`, `currentGreen()`, `currentBlue()`: 0 to 255 each
- `hasColorChanged()`: true when the color changed since the last call
- `reconnect()`, `isConnected()`: Wi-Fi helpers

## JavaScript

https://github.com/cheerlights/cheerlights-javascript

A browser script from 2021 that reads the name and HEX and passes them to a callback.
It has no npm package.
For a page that shows the color, the [JavaScript widgets](integrations.md) are the current option.

## Perl

https://github.com/cheerlights/cheerlights-perl-module

Copy `CheerLights/API.pm` from the repository into your project's `lib/` folder.
Install its two dependencies, plus HTTPS support for the feed, with `cpanm LWP::UserAgent LWP::Protocol::https JSON`.
The CPAN release, 1.00, installs no module file, so `cpanm CheerLights::API` reports success but `use CheerLights::API` fails.

```perl
use CheerLights::API qw(get_current_color get_color_history hex_to_rgb);

my $now = get_current_color();
print "$now->{color} $now->{hex}\n";
my @rgb = hex_to_rgb($now->{hex});
```

`get_color_history($count)` returns the recent changes, and `color_name_to_hex($name)` gives a color name's HEX value.
`color_name_to_hex` maps green to `#00FF00`, while the feed publishes `#008000`.
