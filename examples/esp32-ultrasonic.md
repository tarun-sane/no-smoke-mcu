# Example: 5V HC-SR04 Ultrasonic Sensor on ESP32

**Target Board & Framework:** ESP32 (3.3V Logic) | Arduino C++

## Pinout & Electrical Safety Audit

| Component Pin | ESP32 Pin | Safety & Logic Notes |
| :--- | :--- | :--- |
| VCC | 5V (VIN) | HC-SR04 requires 5V supply. |
| GND | GND | Common ground required. |
| TRIG | GPIO 18 | Safe standard output pin. |
| ECHO | GPIO 19 | ⚠️ **Requires 1kΩ / 2kΩ voltage divider** (1kΩ from ECHO to GPIO 19, 2kΩ from GPIO 19 to GND) to step 5V down to 3.3V safely. |
