# Arduino Uno R3 (`ATmega328P` 5V AVR) Silicon Safety Rulebook

## 1. Voltage & Current Hard Limits (5V Logic vs. 3.3V Sensors!)
- **5V GPIO Output (`HIGH = 5.0V`):** Connecting `D0–D13` or `A0–A5` directly to `3.3V` sensors (`BMP280`, `OLED`, `MPU6050`, `NRF24L01`, `ESP-01`) permanently damages the `3.3V` sensor—use bidirectional MOSFET level shifters or `1kΩ / 2kΩ` voltage dividers.
- **Per-Pin Current Limit:** `20mA` continuous (`40mA` absolute max); `200mA` total across all `VCC`/`GND` pins combined.
- **`3.3V` Pin Limit (`LP2985` LDO):** `50mA` max—cannot power `ESP8266`, `NRF24L01+ PA`, or relays.

## 2. Reserved & Interrupt Pins
- **`D0` (`RX`) & `D1` (`TX`):** Shared with USB-to-Serial (`ATmega16U2` / `CH340`)—disconnect sensors on `D0/D1` before uploading sketches.
- **`D2` & `D3` (`INT0` / `INT1`):** Only two pins supporting hardware `attachInterrupt()` (`RISING`, `FALLING`, `CHANGE`).
- **`D10` (`SS`), `D11` (`MOSI`), `D12` (`MISO`), `D13` (`SCK`):** Hardware SPI bus (`D10` must remain `OUTPUT` so AVR stays SPI Master).
- **`A4` (`SDA`) & `A5` (`SCL`):** Hardware I2C bus (`Wire.begin()` disables analog input on `A4/A5`).

## 3. SRAM Memory Guard (`2KB` Hard Ceiling)
- **Wrap all string literals in `F("...")`:** `Serial.println(F("Boot OK"))` stores strings in `32KB` Flash instead of exhausting `2048 bytes` of SRAM.
- **Avoid `String` concatenation (`+`):** Use fixed `char buf[64]` + `snprintf()` to prevent heap fragmentation crashes.

