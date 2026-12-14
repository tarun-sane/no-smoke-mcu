# STM32F103C8T6 ("Blue Pill") ARM Cortex-M3 Safety Rulebook

## 1. Boot Pins & SWD Debug Protection
- **`BOOT0` & `BOOT1` (`PB2`):** `BOOT0` must be `LOW` (`GND`) for normal Flash execution (`HIGH` enters serial bootloader).
- **`PA13` (`SWDIO`) & `PA14` (`SWCLK`):** **LOCKED** for ST-Link hardware debugging—reconfiguring as GPIO locks out SWD flashing unless `BOOT0` is pulled HIGH.
- **`PC13` (Onboard LED):** Low-drive backup domain pin (`3mA` max sink/source)—never drive relays or optocouplers from `PC13`.

## 2. 5V-Tolerant (`FT`) vs. Strict 3.3V (`TTa`) Pins
- **`PA0 – PA7` & `PB0 – PB1` (Analog/ADC Pins):** **STRICTLY `3.3V` MAX (`TTa`)**—feeding `5V` into any `ADC` pin destroys the analog multiplexer.
- **`PA8 – PA12, PA15, PB3 – PB15` (`FT` Pins):** `5V`-tolerant in digital input mode (`INPUT_FLOATING` or `INPUT_PULLUP`), but output only `3.3V`.

## 3. USB Enumeration Fix (`PA11` / `PA12`)
- Many Blue Pill clones ship with an incorrect `10kΩ` pull-up resistor (`R10`) on `PA12` (`USB D+`) instead of `1.5kΩ`—flag USB enumeration failures if `R10 != 1.5kΩ`.

