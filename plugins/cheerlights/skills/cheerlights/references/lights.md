# Build a CheerLights light

Any board that can read one of the feeds can follow the color.
The paths below are grouped by what you have.

## No wiring, no code: Build Your First CheerLights Light

https://cheerlights.com/first-cheerlights-light/

A Waveshare ESP32-S3-Matrix (an ESP32-S3 board with an 8 by 8 grid of 64 LEDs) running the CheerLights firmware, installed from the browser.

You need: the board; a USB-C cable that carries data; a computer with Chrome or Edge; for a Bluetooth light, an Android phone with the CheerLights app (https://play.google.com/store/apps/details?id=com.cheerlights.app).

1. Open the install page (https://cheerlights.github.io/cheerlights-firmware/) in Chrome or Edge, plug the board in, click Install firmware, and choose its port. If the board does not show up, hold its BOOT button while plugging it in.
2. Under Connect to the board, click Connect. Choose how it gets the color: by itself over Wi-Fi, or from a phone over Bluetooth. Pick Waveshare ESP32-S3-Matrix from the boards, then click Set up this board.
3. For Wi-Fi, pick the network and add its password; the board lights up in the current color when it joins.
4. In the CheerLights app, open Devices. A Wi-Fi light on the same network shows up by itself. For a Bluetooth light, tap Add a Bluetooth light, then Find a light, and pick the one named `CL-` and four letters and numbers.

## WLED, no code: Build Your First CheerLights Light with WLED

https://cheerlights.com/first-cheerlights-light-wled/

An LED strip that shows the CheerLights color, made by putting WLED (firmware that drives LED strips) on a small ESP32 board and pointing it at the CheerLights MQTT broker.
Tested with WLED v16.0.0 on a GLEDOPTO WLED ESP32 Mini, an ESP32-C3 controller; other ESP32 boards were not tested with this guide.

You need: an ESP32 board that runs WLED; a strip or string of addressable WS281x LEDs (5 V); a USB cable that carries data, not only power; a computer with desktop Chrome or Edge; a 2.4 GHz Wi-Fi network (ESP32-C3 boards do not connect to 5 GHz).

1. Connect the strip's 5 V, ground, and data wires to the board, with the grounds shared. Note the data GPIO number.
2. Install WLED from https://install.wled.me in desktop Chrome or Edge (skip this if a Wi-Fi network named WLED-AP appears when the board powers up).
3. Join the WLED-AP network (password `wled1234`), open http://4.3.2.1, and enter your Wi-Fi under Settings, WiFi & Network. Then open WLED at http://wled.local or the board's IP address.
4. Under Settings, LED & Hardware: LED type WS281x, the number of LEDs, the data GPIO (10 on the GLEDOPTO WLED ESP32 Mini; WLED's default for ESP32 is 16), and the color order (GRB for WS2812; many WS2811 pixels need RGB). On USB power, set Maximum Current to about 400 mA.
5. Under Settings, Sync Interfaces, MQTT: Enable MQTT checked; Broker `mqtt.cheerlights.com`, Port `1883`; username and password blank; Device Topic `wled`; Group Topic `wled/all`. Save, then unplug the board and plug it back in.

The strip lights up in the current CheerLights color after the restart.
Color never arrives: check that MQTT is enabled, the broker is `mqtt.cheerlights.com`, and the Device Topic is `wled` (WLED's own default, `wled/` and a code, never receives the CheerLights color).
Colors wrong (red shows as green): change the color order.
Board keeps restarting: lower Maximum Current or give the strip its own 5 V supply with a shared ground.

The same MQTT settings on one page: https://cheerlights.com/build/wled/

## WLED on an ESP32-C3 with esptool

https://cheerlights.com/wled-esp32-c3-cheerlights/

Flashing WLED by hand with esptool, for scripting or offline use, on a board that already runs WLED (use install.wled.me for a blank chip).
Tested with WLED v16.0.0 on a GLEDOPTO WLED ESP32 Mini (LED on GPIO 10, button on GPIO 9).

```
python -m esptool --port COM4 --baud 460800 write_flash 0x10000 WLED_16.0.0_ESP32-C3.bin
```

Replace COM4 with your port.
The CheerLights MQTT settings are the same as above; WLED connects to the broker only at boot.

## ESP32 and ESP8266: the CheerLights firmware

https://cheerlights.github.io/cheerlights-firmware/ (source: https://github.com/cheerlights/cheerlights-firmware)

Firmware that makes an ESP32, ESP32-S3, C3, C5, C6, H2, or ESP8266 board with LEDs, or a LilyGO T-Display with its screen, show the CheerLights color.
Open the install page in Chrome or Edge on a computer, plug the board in by USB, and click Install firmware; the page helps find the LED pin, then you choose Wi-Fi or Bluetooth.
An ESP8266, such as a Wemos D1 mini, has no Bluetooth and works over Wi-Fi.
On Wi-Fi, the light gets the color itself.
On Bluetooth, the CheerLights app for Android passes it the color.
Home Assistant finds a Wi-Fi CheerLights light on the network.

## Arduino

https://cheerlights.com/arduino-library-for-cheerlights/ (source: https://github.com/cheerlights/cheerlights-arduino-library)

The Arduino library runs on Wi-Fi Arduino boards, the ESP8266, and the ESP32; the [libraries guide](libraries.md) lists its functions.
It reads the plain-text color name from ThingSpeak.
`hasColorChanged()` tells a sketch when to update its LEDs.

## Rust on a microcontroller

https://github.com/cheerlights/cheerlights-rust-crate

With no features, the `cheerlights` crate is `no_std` and allocates nothing.
It builds for the ESP32-C3 (`riscv32imc-unknown-none-elf`), the RP2350 (`thumbv8m.main-none-eabihf`), and the RP2040 (`thumbv6m-none-eabi`) with the standard Rust toolchain, and for the ESP32 and ESP32-S3 (`xtensa-esp32-none-elf`, `xtensa-esp32s3-none-elf`) with Espressif's toolchain from `espup`: `cargo +esp build --target xtensa-esp32s3-none-elf -Zbuild-std=core`.

```toml
[dependencies]
cheerlights = { version = "0.1.2", default-features = false }
```

The board brings its own Wi-Fi and its own HTTP or MQTT client; the crate parses what they receive:

- `cheerlights::mqtt::parse(topic, payload)`: the RGB value in a message on any CheerLights topic, name or HEX.
- `cheerlights::feed::parse_entry(body)`: the color, HEX, and time in `feeds/last.json`.
- `cheerlights::feed::parse_last_name(body)`: the color in `field/1/last.txt`.
- `Rgb`'s `r`, `g`, and `b`: the values an RGB LED or a NeoPixel takes.

## Raspberry Pi Pico W and MicroPython

https://cheerlights.com/cheerlights-raspberry-pi-pico-w-micropython/

A Pico W or Pico 2 W running MicroPython with a strip of WS2812 (NeoPixel) LEDs on GP0.
The guide's one-file program, `main.py`, joins Wi-Fi, subscribes to `cheerlightsRGB` on `mqtt.cheerlights.com`, and fades the strip to each new color.
It speaks MQTT itself and needs nothing beyond the MicroPython firmware.
It pings the broker every 30 seconds; after 75 seconds of silence or a dropped connection it reconnects, waiting longer after each failure, up to 2 minutes.
Tested 2026-12-11 on a Pimoroni Plasma Stick 2040 W (the same RP2040 and Wi-Fi chip as the Pico W), and on the Pico W in a Galactic Unicorn with the program changed to draw on the board's own LEDs.
On the Unicorn the grid showed the current color; a live color change was not seen there.
Both boards reconnected by themselves after the Wi-Fi was cut.

1. Hold BOOTSEL while plugging the Pico in, and copy the MicroPython `.uf2` for the board (micropython.org/download/RPI_PICO_W or RPI_PICO2_W) onto the drive that appears (`RPI-RP2` on a Pico W, `RP2350` on a Pico 2 W).
2. Wire the strip: 5V to VBUS (pin 40), GND to GND (pin 38), DIN to GP0 (pin 1). Ten LEDs at the program's 30% brightness run from USB power; a longer strip needs its own 5 V supply, with its ground connected to the Pico's GND.
3. Set `WIFI_NAME`, `WIFI_PASSWORD`, and `LED_COUNT` at the top of `main.py` (2.4 GHz Wi-Fi only, without a sign-in page).
4. Run it with `uvx mpremote run main.py`, which runs it without saving it on the Pico. To keep it, copy it with `uvx mpremote cp main.py :main.py` and restart with `uvx mpremote reset`; MicroPython runs `main.py` at every start.

Colors wrong (red shows as green): the strip takes RGB order; add `strip.ORDER = (0, 1, 2, 3)` after the line that starts with `strip =`.
`Connection lost` every few seconds: the Pico has Wi-Fi but cannot reach `mqtt.cheerlights.com` on port `1883`; a network that blocks that port does not work.

Two Pimoroni boards have a ready-made program and need no wiring or code:

- [CheerLights for the Galactic Unicorn](https://github.com/cheerlights/cheerlights-unicorn): `uvx cheerlights-unicorn` sets up a Galactic Unicorn with sixteen animated scenes.
- [CheerLights for Pimoroni Plasma](https://github.com/cheerlights/cheerlights-plasma): `uvx cheerlights-plasma` sets up a Plasma Stick 2040 W or Plasma 2350 W and its LED string.

For Halloween, a glowing skull with Pimoroni's Wireless Plasma Kit (a Pico W on board): https://cheerlights.com/make-your-own-cheerlights-display-for-halloween-fearlights/

## Text on an LED matrix

https://github.com/cheerlights/cheerlights-pixel-font

For scrolling words on a matrix or a small screen, the CheerLights Pixel Font is a 5 by 7 font with accented letters and symbols such as a heart, a pumpkin, and a string of lights.
It comes as a C header for Arduino and ESP32 (`dist/c/cheerlights_pixel.h`), a MicroPython module, a BDF font for CircuitPython, a Python package, and TrueType and web fonts.
Since version 0.9.0, the CheerLights firmware scrolls its words in this font.

## More examples

- [Raspberry Pi Pico W](https://github.com/cheerlights/raspberry-pi-pico-w): MicroPython on a Pico W with a Pimoroni Galactic Unicorn.
- [CheerOrb](https://github.com/cheerlights/cheerorbs): a DIY CheerLights display for learning the basics of IoT.
- [ESP8266 NeoPixel strip](https://github.com/cheerlights/esp8266_neopixel_strip): an Arduino sketch that reads ThingSpeak and colors a WS2812 strip.
- [Particle Photon IR lights](https://github.com/cheerlights/particle_photon_sleepylights): reads the color and sends it to infrared-controlled lights.
- [iOS Scriptable widget](https://github.com/cheerlights/cheerlights-scriptable-widget): a home screen widget for iPhone and iPad, made with the Scriptable app.

## Bluetooth

https://github.com/cheerlights/cheerlights-firmware/blob/main/docs/ble-profile.md

A Bluetooth light gets the color from the CheerLights app for Android instead of from Wi-Fi.
The CheerLights BLE profile, version 1, specifies the GATT service, the color frame, and the brightness, effect, and text characteristics; a light that follows it works with the app.
Test every format against [`ble-vectors.json`](https://github.com/cheerlights/cheerlights-firmware/blob/main/docs/ble-vectors.json).
The CheerLights firmware is the reference implementation.
