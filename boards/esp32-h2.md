# ESP32-H2 (`96MHz` RISC-V Thread / Zigbee / Matter MCU) Silicon Safety Rulebook

## 1. Voltage & Current Hard Limits (`3.3V` Strict — Zero 5V Tolerance!)
- **3.3V GPIO Output (`HIGH = 3.3V`):** All GPIOs (`GPIO 0–27`) are strictly `3.3V`—feeding `5V` signals into any pin permanently damages the RISC-V SoC.
- **Per-Pin Current Limit:** `20mA` continuous (`40mA` max); `150mA` total across all I/O pins.
- **3.3V Supply Rail (`500mA` Recommended):** IEEE `802.15.4` + BLE concurrent TX bursts spike current—place a `100uF` electrolytic + `100nF` ceramic capacitor across `3V3` and `GND`.

## 2. Reserved, Strapping & Special Pins
- **Zero Wi-Fi Silicon (`802.15.4` + `BLE 5.3` Only):** Default LLMs frequently hallucinate `#include <WiFi.h>` on ESP32-H2—only **Thread, Zigbee, Matter, and BLE 5.3** are supported in hardware.
- **Strapping Pins (`GPIO 2, 8, 9, 25`):** `GPIO 9` (`BOOT`) enters ROM download mode when pulled `LOW` at reset; `GPIO 8` controls ROM boot messages (`HIGH` enables output).
- **Native USB Serial/JTAG (`GPIO 26` = `USB_D-`, `GPIO 27` = `USB_D+`):** Do not reassign `GPIO 26/27` to I2C, SPI, or relays if using native USB flashing and serial debugging.

## 3. Memory & Radio Stack Guards (`320KB SRAM` / `4MB Flash`)
- **Matter / OpenThread Stack Size:** Matter + BLE commissioning consumes `>180KB` SRAM—always check `esp_get_free_heap_size()` and keep custom task stacks sized carefully (`4096–8192 bytes`).
- **Avoid Blocking `delay()` in Zigbee/Thread Loops:** Yield to the `esp_zb_main_loop_iteration()` scheduler so 802.15.4 MAC acknowledgments never time out.
