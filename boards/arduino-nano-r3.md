# Arduino Nano R3 (ATmega328P 5.0V AVR) Safety Rulebook

## 1. Locked UART, SPI & Analog-Only Pins
- **`D0` (`RX`) & `D1` (`TX`):** Connected to USB-to-Serial bridge (`FT232RL` / `CH340`). Wiring external UART modules blocks sketch uploads.
- **`D11` (`MOSI`), `D12` (`MISO`), `D13` (`SCK`):** Hardware `SPI` bus (`D13` also drives onboard `LED_BUILTIN`).
- **`A6` & `A7` (Analog-Only Inputs):** Have **no digital GPIO drivers**—`pinMode()`, `digitalWrite()`, and `digitalRead()` do not work on `A6`/`A7`.

## 2. Voltage & Current Budgets
- **`5.0V -> 3.3V` Burnout Guard:** All digital pins and `A0`–`A5` output `5.0V`. Use level shifters for `3.3V` sensors (`OLEDs`, `NRF24L01`, `BMP280`).
- **Per-Pin & Chip Current Caps:** `20mA` recommended per pin (`40mA` absolute max) / **`200mA` total** across `VCC` and `GND`.
- **`3V3` Output Limit:** Onboard `3.3V` output (from USB-UART chip) is capped at **`50mA` max**—do not power radios or motors from `3V3`.

## 3. Safe Peripherals & Memory Guards
- **External Interrupts:** Only `D2` (`INT0`) and `D3` (`INT1`) support `attachInterrupt()`.
- **Hardware `I2C`:** `A4` (`SDA`) and `A5` (`SCL`) at `5.0V` logic.
- **Tight SRAM (`2KB`):** Wrap static strings in `F("...")` to prevent stack/heap collisions.
