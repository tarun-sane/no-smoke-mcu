# ESP32-WROOM-32 / DevKit V1 (Dual-Core Xtensa LX6) Safety Rulebook

## 1. Locked Internal SPI Flash Pins (Instant Boot Crash!)
- **`GPIO 6, 7, 8, 9, 10, 11`:** Connected internally to the module's SPI Flash chip (`CLK, D0, D1, D2, D3, CMD`). Assigning any peripheral here triggers an immediate `Guru Meditation` / boot loop.

## 2. Boot Strapping Pins (Prevent Boot-Loop Traps)
- **`GPIO 0`:** Boot mode (`HIGH` = SPI Boot, `LOW` = UART Download mode; internal pull-up).
- **`GPIO 2`:** Must be `LOW` or floating during serial flashing (also drives onboard blue LED on most DevKits).
- **`GPIO 12` (`MTDI`):** **CRITICAL:** Sets `VDD_SDIO` flash voltage (`LOW` = `3.3V`, `HIGH` = `1.8V`). Pulling `GPIO 12` HIGH at boot with a relay or sensor prevents `3.3V` flash from booting (`flash read err, 1000`).
- **`GPIO 15` (`MTDO`):** Controls ROM boot log printing (`LOW` silences UART0 boot logs).

## 3. Input-Only & Wi-Fi ADC2 Traps
- **`GPIO 34, 35, 36 (VP), 39 (VN)`:** **Strictly INPUT-ONLY**—no internal pull-up/pull-down resistors and cannot be driven `HIGH`/`LOW` as outputs.
- **`ADC2` Pins (`GPIO 0, 2, 4, 12, 13, 14, 15, 25, 26, 27`):** **Cannot be read with `analogRead()` while `WiFi.begin()` is active.** Always route analog sensors to **`ADC1` (`GPIO 32, 33, 34, 35, 36, 39`)**.

## 4. Recommended Safe Pins
- **Hardware I2C (`Wire`):** `GPIO 21` (`SDA`) / `GPIO 22` (`SCL`) with `4.7kΩ` pull-ups to `3.3V`.
- **Hardware SPI (`VSPI`):** `GPIO 23` (`MOSI`), `GPIO 19` (`MISO`), `GPIO 18` (`SCK`), `GPIO 5` (`CS`).

