# ESP32-S3 (`N8R2` / `N16R8`) Silicon Safety Rulebook

## 1. Locked Internal Pins (Never Assign)
- **`GPIO 19` & `GPIO 20`:** Native USB D- / D+ (Serial/JTAG). Reassigning breaks USB flashing & serial monitor.
- **`GPIO 26 – GPIO 32`:** Internal SPI Flash / PSRAM bus on all ESP32-S3 modules.
- **`GPIO 33 – GPIO 37`:** **STRICTLY LOCKED** on Octal PSRAM variants (`N8R8`, `N16R8`). Assigning causes immediate `LoadProhibited` boot panics.

## 2. Boot Strapping Pins
- **`GPIO 0`:** Boot mode (`LOW` = Download mode; internal pull-up).
- **`GPIO 3`:** JTAG signal source strapping pin.
- **`GPIO 45`:** `VDD_SPI` flash voltage selector (`HIGH` = `1.8V`, `LOW` = `3.3V`). Never pull `HIGH` on `3.3V` flash boards.
- **`GPIO 46`:** Boot mode / ROM log print control (input-only strapping pin).

## 3. Safe General-Purpose & Analog Pins
- **Safe `ADC1` (Wi-Fi Safe):** `GPIO 1` through `GPIO 10` (`ADC1_CH0` – `ADC1_CH9`).
- **Safe Digital I/O & I2C/SPI:** `GPIO 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 21, 38, 39, 40, 41, 42, 47, 48`.

