# Example: Analog Sensor + Active Wi-Fi on ESP32

**Target Board & Framework:** ESP32 (3.3V Logic) | Arduino C++

## Pinout & Electrical Safety Audit

| Sensor Pin | ESP32 Pin | Safety & Logic Notes |
| :--- | :--- | :--- |
| VCC | 3.3V | Keep analog reference at 3.3V. |
| GND | GND | Common ground required. |
| OUT (Analog) | GPIO 34 (ADC1) | ✅ Safe with active Wi-Fi. Avoids ADC2 pins (GPIO 0, 2, 4, 12–15) which conflict with the ESP32 Wi-Fi driver. |
