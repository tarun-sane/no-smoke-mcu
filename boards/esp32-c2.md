# ESP32-C2 (ESP8684 RISC-V) Safety Rulebook

## 1. Locked Flash & UART Console Pins
- **`GPIO 11 – GPIO 17`:** Tied to internal SPI flash; never assign [1.2.3].
- **`GPIO 19` & `GPIO 20`:** Default `UART0` (`RX` / `TX`) console; reassigning blocks serial logs and flashing [1.2.3].
- **No Native USB:** Requires an external USB-to-UART bridge [1.2.3].

## 2. Boot Strapping Pins
- **`GPIO 8`:** Boot and ROM log strap; must stay `HIGH` during download mode [1.2.7].
- **`GPIO 9`:** Boot mode button (`HIGH` = normal SPI boot, `LOW` = download mode); never tie directly to `GND` [1.2.3, 1.2.7].

## 3. Safe Peripherals & Pin Caps
- **Safe `ADC1` (`12-bit`, `3.3V` max):** `GPIO 0` through `GPIO 4` [1.2.3, 1.2.7].
- **Caution Pins (`GPIO 4 – GPIO 7`):** Default to JTAG debugging at reset [1.2.3].
