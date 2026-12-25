# ESP32-S2 (Single-Core Xtensa LX7 + Native USB OTG) Safety Rulebook

## 1. Locked USB, SPI Flash & PSRAM Pins
- **`GPIO 19` & `GPIO 20`:** Native USB 1.1 Full-Speed OTG (`D-` / `D+`) [1.2.3]. Reassigning disables USB flashing and serial monitor [1.2.8].
- **`GPIO 26 – GPIO 32`:** Internal SPI Flash & PSRAM bus (`GPIO 26` = `SPICS1` PSRAM CS, `GPIO 27–32` = SPI Flash)—never assign [1.2.3, 1.2.4].
- **`GPIO 33 – GPIO 37`:** Reserved on modules with Octal SPI Flash/PSRAM (`SPIIO4`–`7`, `SPIDQS`); free on standard Quad-SPI modules [1.2.3, 1.3.6].
- **`GPIO 43` & `GPIO 44`:** Default `UART0` (`U0TXD` / `U0RXD`) console—avoid if using UART flashing [1.2.3, 1.2.4].
- **Zero Bluetooth Radio:** Hardware supports `2.4 GHz` Wi-Fi only—never generate `BLE` or `BluetoothSerial` code [1.2.3].

## 2. Boot Strapping & Input-Only Pins
- **`GPIO 0`:** Boot mode strap (`HIGH` = SPI Boot, `LOW` with `GPIO 46` `LOW` = Download mode) [1.2.3]. Never tie directly to `GND`.
- **`GPIO 45`:** `VDD_SPI` flash/PSRAM voltage strap (`LOW` = `3.3V`, `HIGH` = `1.8V`) [1.2.3]. Pulling `HIGH` on `3.3V` flash modules prevents booting [1.2.3].
- **`GPIO 46`:** **Input-only** strapping pin with fixed weak pull-down (must stay `LOW` to enter download mode; controls ROM boot log output) [1.2.3].
- **`GPIO 22 – GPIO 25`:** Do not exist on ESP32-S2 silicon—never reference in firmware [1.2.3, 1.2.8].

## 3. Safe Peripherals & Analog Limits
- **Safe `ADC1` (`13-bit`, `3.3V` max):** `GPIO 1` through `GPIO 10` (`ADC1_CH0` – `ADC1_CH9`) [1.2.3, 1.2.8].
- **Avoid `ADC2` (`GPIO 11 – GPIO 20`):** Shared with Wi-Fi radio (`ADC2_CH0` – `ADC2_CH9`)—reads fail or block while Wi-Fi is active [1.2.3, 1.2.8, 1.3.6].
- **True `8-bit` DAC Outputs:** `GPIO 17` (`DAC_1`) & `GPIO 18` (`DAC_2`) [1.2.3, 1.3.6].
