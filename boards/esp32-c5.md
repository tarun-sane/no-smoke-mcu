# ESP32-C5 (Dual-Band Wi-Fi 6 + 802.15.4 RISC-V) Safety Rulebook

## 1. Locked USB, Flash & PSRAM Pins
- **`GPIO 13` & `GPIO 14`:** Native USB Serial/JTAG (`D-` / `D+`); reassigning disables direct USB flashing [1.3.2, 1.3.6].
- **`GPIO 16 – GPIO 22`:** Reserved for in-package SPI flash and `VDD_SPI` (`GPIO 19`); never assign [1.3.2, 1.3.6].
- **`GPIO 15`:** Acts as `SPICS1` on PSRAM modules; avoid on PSRAM variants [1.3.2, 1.3.5].

## 2. Boot Strapping Pins
- **`GPIO 2` & `GPIO 3`:** JTAG and SDIO edge strapping pins [1.3.2, 1.3.6].
- **`GPIO 7`:** JTAG signal source strap [1.3.2, 1.3.5].
- **`GPIO 25` & `GPIO 26`:** SDIO and boot mode strapping pins [1.3.2].
- **`GPIO 27` & `GPIO 28`:** Boot mode and ROM log straps (`GPIO 28` `LOW` at reset enters download mode) [1.3.2].

## 3. Safe Peripherals & LP Core
- **Safe `ADC1` (`12-bit`, `3.3V` max):** `GPIO 1` through `GPIO 6` (`ADC1_CH0` – `ADC1_CH5`) [1.3.2].
- **Low-Power (`LP`) GPIOs:** `GPIO 0` through `GPIO 6` stay active in Deep Sleep for LP core wakeups [1.3.2].
