# Example: 1S LiPo Battery Voltage Monitor (3.0V–4.2V) on ESP32

**Target Board & Framework:** ESP32 (3.3V Max ADC) | Arduino C++

## Pinout & Electrical Safety Audit

| Signal | ESP32 Pin | Safety & Logic Notes |
| :--- | :--- | :--- |
| LiPo B+ (4.2V Max) | GPIO 35 (ADC1_CH7) | ⚠️ **Never connect 4.2V LiPo directly to an ESP32 GPIO**—exceeds 3.3V max rating. Use a **100kΩ / 100kΩ voltage divider** (halves 4.2V to 2.1V safely). |
| ADC Attenuation | `ADC_11db` | Configure `analogSetPinAttenuation(35, ADC_11db)` and add a **0.1µF ceramic capacitor** between GPIO 35 and GND to filter Wi-Fi RF ADC noise. |
| Power Switch | P-Channel MOSFET (Optional) | High-value `100kΩ` resistors limit quiescent drain to ~21µA so the divider doesn't kill your LiPo in sleep mode. |
