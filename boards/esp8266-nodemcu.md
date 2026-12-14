# ESP8266 / NodeMCU (`ESP-12E` / `Wemos D1 Mini`) Silicon Safety Rulebook

## 1. Strict 3.3V Logic & Single-ADC Limit
- **NO 5V-Tolerant GPIOs:** Every `D0–D8` pin is strictly `3.3V` max—feeding `5V` from Arduino/HC-SR04 sensors destroys the chip.
- **Single `A0` (`TOUT`) ADC Input (`0V – 1.0V` Bare / `0V – 3.3V` NodeMCU):** Bare `ESP-12E` `ADC0` maxes out at **`1.0V`** (NodeMCU/D1 Mini adds an onboard `220kΩ / 100kΩ` divider for `3.3V` max).

## 2. Critical Boot Strapping Pins (Must Not Be Pulled Wrong on Boot!)
- **`GPIO 15` (`D8`):** Must be **`LOW`** (`GND`) at boot—never connect active-HIGH sensors or pull-ups to `D8`.
- **`GPIO 0` (`D3`):** Must be **`HIGH`** at boot (`LOW` enters UART Flash mode).
- **`GPIO 2` (`D4`):** Must be **`HIGH`** at boot (also drives onboard blue LED active-LOW).
- **`GPIO 16` (`D0`):** Connected to `WAKE` domain—supports Deep Sleep reset (`GPIO 16 -> RST`), **NO PWM, NO I2C, and NO `attachInterrupt()`**.

## 3. Safe General-Purpose Pins
- **Best Safe I/O & I2C Pins:** `GPIO 4` (`D2` / `SDA`), `GPIO 5` (`D1` / `SCL`), `GPIO 12` (`D6`), `GPIO 13` (`D7`), `GPIO 14` (`D5`).

