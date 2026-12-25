# ATtiny85 (8-Pin 2.7V–5.5V AVR) Safety Rulebook

## 1. Locked Reset & ISP Programming Pins
- **`PB5` (Pin 1 / `RESET`):** Pulling `LOW` resets the chip [1.5.1, 1.5.5]. Enabling `PB5` as GPIO via the `RSTDISBL` fuse permanently disables standard ISP flashing unless recovered with a `12V` high-voltage programmer [1.5.5].
- **`PB0`, `PB1`, `PB2` (Pins 5–7):** Shared with ISP programmer lines (`MOSI`, `MISO`, `SCK`); heavy loads on these pins block in-circuit flashing [1.5.5].
- **Digispark USB Boards:** `PB3` and `PB4` connect to USB `D-` and `D+` via Zener diodes; avoid heavy pull-ups [1.5.4].

## 2. Voltage & Current Budgets
- **Operating Range (`2.7V`–`5.5V`):** Logic level matches `VCC`; never feed `5V` signals when powered at `3.3V` [1.5.5].
- **Per-Pin & Total Current Caps:** `20mA` recommended per pin (`40mA` absolute max) / **`200mA` total** across `VCC` and `GND` [1.5.2, 1.5.4].

## 3. Safe Peripherals
- **Hardware `PWM` (`3` pins):** `PB0` (`OC0A`), `PB1` (`OC0B`/`OC1A`), and `PB4` (`OC1B`) [1.5.5].
- **`10-bit` ADC Inputs:** `PB2` (`ADC1`), `PB4` (`ADC2`), `PB3` (`ADC3`), and `PB5` (`ADC0`) [1.5.5].
