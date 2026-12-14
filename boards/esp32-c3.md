# ESP32-C3 (RISC-V Single-Core) Silicon Safety Rulebook

## 1. Locked Internal & USB Pins
- **`GPIO 18` & `GPIO 19`:** Native USB Serial/JTAG (`D-` / `D+`). Reassigning kills USB flashing & serial monitor.
- **`GPIO 11` (`VDD_SPI`) & `GPIO 12 – GPIO 17`:** Internal SPI Flash pins on modules without embedded flash—never assign.

## 2. Boot Strapping Pins
- **`GPIO 2`:** Must be `HIGH` (or floating with pull-up) during boot (`LOW` enters Download mode).
- **`GPIO 8`:** Must be `HIGH` during boot (controls ROM log printing & download mode).
- **`GPIO 9`:** Boot mode button (`HIGH` = SPI Boot, `LOW` = UART/USB Download mode). Never tie directly to `GND`.

## 3. Safe General-Purpose & Analog Pins
- **Safe `ADC1` (Wi-Fi Safe):** `GPIO 0, 1, 2, 3, 4` (`ADC1_CH0` – `ADC1_CH4`).
- **Avoid `GPIO 5` (`ADC2_CH0`):** Unreliable/unsupported when Wi-Fi is active.
- **Recommended I2C / SPI:** `GPIO 6` (`SDA`), `GPIO 7` (`SCL`), `GPIO 10` (`CS`).

