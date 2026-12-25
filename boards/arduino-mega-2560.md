# Arduino Mega 2560 (ATmega2560 5.0V AVR) Safety Rulebook

## 1. Locked UART, I2C & SPI Bus Pins
- **`D0` (`RX0`) & `D1` (`TX0`):** Connected to USB-to-Serial bridge (`Serial`). Wiring external UART devices blocks sketch uploads.
- **`D20` (`SDA`) & `D21` (`SCL`):** Hardware `I2C` with onboard **`10kΩ` pull-ups to `5.0V`**. Connecting `3.3V` I2C sensors directly burns them out.
- **`D50` – `D53`:** Hardware `SPI` (`MISO` = `50`, `MOSI` = `51`, `SCK` = `52`, `SS` = `53`). `D53` must stay configured as `OUTPUT` in SPI Master mode.

## 2. Voltage & Current Budgets
- **`5.0V -> 3.3V` Burnout Trap:** All `54` digital and `16` analog pins output `5.0V`. Always use level shifters for `3.3V` modules (`ESP-01`, `SD cards`, `OLEDs`).
- **Per-Pin & Chip Current Caps:** `20mA` recommended per pin (`40mA` absolute max) / **`200mA` total** across all `VCC`/`GND` pins combined.
- **`3V3` Pin Limit:** Onboard `3.3V` regulator (`LP2985`) is capped at **`50mA` max**—never power Wi-Fi boards or servos from `3.3V`.

## 3. Safe Peripherals & Memory Guards
- **External Interrupts:** Only `D2`, `D3`, `D18`, `D19`, `D20`, `D21` support `attachInterrupt()`.
- **Hardware Serial Ports:** Use `Serial1` (`D19`/`D18`), `Serial2` (`D17`/`D16`), or `Serial3` (`D15`/`D14`) instead of `SoftwareSerial`.
- **SRAM Limit (`8KB`):** Wrap static strings in `F("...")` to prevent heap fragmentation.
