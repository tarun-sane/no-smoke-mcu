# Example: ESP32-S3 Native USB Host (Read USB Keyboards, Gamepads & Flash Drives)

**Target Board & Framework:** ESP32-S3 | ESP-IDF / Arduino C++ (`EspUsbHost`)

## USB OTG Power & Differential Pair Audit

| Signal / Pin | ESP32-S3 Connection | Safety & Electrical Guardrail |
| :--- | :--- | :--- |
| USB `D-` / `D+` | `GPIO 19` / `GPIO 20` | ⚠️ **Keep trace lengths matched (< 5mm difference)** and never attach pull-up resistors—USB OTG Host uses internal 15kΩ pull-downs. |
| USB `VBUS` (`5V` Out to Peripheral) | External `5V` Boost/Buck + **`AP2151` Current-Limit Switch (`500mA`)** | ⚠️ **Never back-feed `5V` into the ESP32 `3.3V` rail**—use a current-limited power switch so plugging in a hungry RGB keyboard doesn't brown-out the MCU. |
| Dual-USB DevKit Tip | Use the port labeled **`USB` (OTG)**, NOT `UART` | The `UART` port goes through a `CP2102`/`CH340` bridge chip and cannot act as a USB Host. |
