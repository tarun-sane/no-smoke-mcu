# ESP32-C6 (Wi-Fi 6 + Thread/Zigbee 802.15.4 RISC-V) Safety Rulebook

## 1. Locked USB & SPI Flash Pins
- **`GPIO 12` & `GPIO 13`:** Native USB Serial/JTAG (`D-` / `D+`). Reassigning breaks USB flashing & console logs.
- **`GPIO 24 – GPIO 30`:** Internal SPI Flash pins—never assign.

## 2. Boot Strapping Pins
- **`GPIO 4` & `GPIO 5`:** JTAG signal source strapping pins.
- **`GPIO 8`:** Must be `HIGH` during boot (controls download mode & ROM boot messages).
- **`GPIO 9`:** Boot mode button (`HIGH` = SPI Boot, `LOW` = Download mode). Never tie directly to `GND`.
- **`GPIO 15`:** ROM boot log print control strapping pin.

## 3. Safe Peripherals & LP Core
- **Safe `ADC1` (`12-bit`, `3.3V` max):** `GPIO 0` through `GPIO 6` (`ADC1_CH0` – `ADC1_CH6`).
- **Low-Power (`LP`) Ultra-Low-Power GPIOs:** `GPIO 0 – GPIO 7` remain active during Deep Sleep for LP RISC-V coprocessor wakeups.

