# 🔌 Multi-Silicon Hardware Safety Rulebooks (`boards/`)

Board-specific pinout locks, boot-strapping traps, voltage limits, and current budgets enforced by **`no-smoke-mcu`**.

| Architecture | Rulebook | Logic Level | Key Traps Guarded |
| :--- | :--- | :--- | :--- |
| **ESP32-WROOM-32** | [`esp32-wroom-32.md`](esp32-wroom-32.md) | `3.3V` | `GPIO 6–11` Flash, `GPIO 0/2/12/15` Strapping, `ADC2` Wi-Fi Conflict |
| **ESP32-S3** | [`esp32-s3.md`](esp32-s3.md) | `3.3V` | `GPIO 19/20` Native USB, `GPIO 33–37` Octal PSRAM Lock, `GPIO 45/46` |
| **ESP32-C3** | [`esp32-c3.md`](esp32-c3.md) | `3.3V` | `GPIO 18/19` Native USB, `GPIO 2/8/9` Strapping, `ADC2` Avoidance |
| **ESP32-C6** | [`esp32-c6.md`](esp32-c6.md) | `3.3V` | `GPIO 12/13` USB, `GPIO 8/9/15` Strapping, `GPIO 0–7` LP Core |
| **ESP8266 / NodeMCU** | [`esp8266-nodemcu.md`](esp8266-nodemcu.md) | `3.3V` | `D8` (`GPIO 15`) Boot-LOW, `D3/D4` Boot-HIGH, `1.0V` Bare `A0` Cap |
| **RP2040 (Pico)** | [`rp2040.md`](rp2040.md) | `3.3V` | Zero `5V` Tolerance, `50mA` Chip Cap, `300mA` `3V3(OUT)` Limit |
| **STM32F103 (Blue Pill)** | [`stm32f103-bluepill.md`](stm32f103-bluepill.md) | `3.3V` (`FT` `5V`-in) | `PA13/PA14` SWD Lockout, `TTa` `3.3V` ADC Pins, `PC13` `3mA` Cap |
| **Arduino Uno R3** | [`arduino-uno-r3.md`](arduino-uno-r3.md) | `5.0V` | `5V -> 3.3V` Sensor Burnout, `D0/D1` UART Clash, `2KB` SRAM `F()` Macro |
| **Nordic nRF52840** | [`nrf52840.md`](nrf52840.md) | `3.3V` | `0.5mA` Default Drive, `P1.xx` RF Interference Guard, `SAADC` Gain |
| **Teensy 4.0 / 4.1** | [`teensy-4.md`](teensy-4.md) | `3.3V` | Zero `5V` Tolerance on `i.MX RT1062`, `4mA` Pin Drive, `3.3V` CAN-FD |
| **ESP32-H2** | RISC-V Thread / Zigbee / BLE (`3.3V`) | **Zero Wi-Fi radio** guardrail, `GPIO 2/8/9/25` strapping, `GPIO 26/27` USB | [`esp32-h2.md`](esp32-h2.md) |
| **ESP32-P4** | Dual RISC-V @ 400MHz (`3.3V`) | **No native Wi-Fi/BLE** (`esp_hosted` SDIO), MIPI-CSI/DSI lanes, PSRAM cache sync | [`esp32-p4.md`](esp32-p4.md) |
| **ESP32-S2** | [`esp32-s2.md`](esp32-s2.md) | `3.3V` | `GPIO 19/20` Native USB OTG, `GPIO 26–32` Flash/PSRAM, `GPIO 45/46`, Zero BLE |
| **ESP32-C2** | [`esp32-c2.md`](esp32-c2.md) | `3.3V` | `GPIO 11–17` Internal Flash, `GPIO 8/9` Strapping, `GPIO 19/20` UART0 Console |
| **ESP32-C5** | [`esp32-c5.md`](esp32-c5.md) | `3.3V` | `GPIO 13/14` Native USB, `GPIO 16–22` Flash/PSRAM, `GPIO 2/3/7/25–28` Strapping |
| **RP2350 (Pico 2)** | [`rp2350-pico2.md`](rp2350-pico2.md) | `3.3V` (`5V`-tol digital) | `GP26–28` ADC `3.3V` Max, `GP23/24/29` Reserved, `E9` Pull-Down Erratum |
| **STM32F411 (Black Pill)** | [`stm32f4-blackpill.md`](stm32f4-blackpill.md) | `3.3V` (`FT` `5V`-in) | `PA13/PA14` SWD Lockout, `TTa` `3.3V` ADC Pins, `PC14/15` & `PH0/1` Crystals |
| **STM32H7** | [`stm32h7.md`](stm32h7.md) | `3.3V` (`FT` `5V`-in) | `PA13/PA14` SWD Lockout, `TTa` `3.3V` ADC Pins, `BOOT0` DFU Recovery Trap |
| **Seeed XIAO SAMD21** | [`xiao-samd21.md`](xiao-samd21.md) | `3.3V` | Zero `5V` Tolerance, `2mA` Default Drive, `D5/D7` Shared Interrupt |
| **Arduino Mega 2560** | [`arduino-mega-2560.md`](arduino-mega-2560.md) | `5.0V` | `5V` Onboard `I2C` Pull-Ups, `50mA` `3.3V` Pin Cap, `200mA` Total Chip Limit |
| **Arduino Nano Every** | [`arduino-nano-every.md`](arduino-nano-every.md) | `5.0V` | `5V -> 3.3V` Sensor Burnout, `D11` Lacks PWM, `100mA` Port-Group Cap |
| **Arduino Nano R3** | [`arduino-nano-r3.md`](arduino-nano-r3.md) | `5.0V` | `A6/A7` Analog-Only Inputs, `5V` Burnout Guard, `2KB` SRAM `F()` Macro |
| **ATtiny85** | [`attiny85.md`](attiny85.md) | `2.7V–5.5V` | `PB5` `RSTDISBL` Fuse Lockout, `PB0–2` ISP Clash, `200mA` Package Limit |
