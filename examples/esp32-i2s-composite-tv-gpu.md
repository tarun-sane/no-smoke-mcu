# Example: Software-Defined Analog Composite TV Video Out on ESP32

**Target Board & Framework:** Classic ESP32 (with built-in 8-bit DAC) | Arduino C++ (`ESP32Lib` / `bitluni`)

## DAC Signal & Impedance Audit

| Signal / Pin | ESP32 Pin | Electrical & Timing Guardrail |
| :--- | :--- | :--- |
| Composite Video (`CVBS`) | **`GPIO 25` (`DAC_CHANNEL_1`)** | ⚠️ **Classic ESP32 only**—ESP32-S3 removed the internal 8-bit DAC, so composite DAC output requires the original ESP32 (`DAC1`/`DAC2`). |
| Impedance Matching | **`75Ω` Series Resistor** (or `270Ω` + `150Ω` divider) to RCA Center Pin | Standard TV composite inputs expect `1V peak-to-peak` into `75Ω`—driving `3.3V` unattenuated clips sync pulses and scrambles TV frame lock. |
| Wi-Fi & Interrupt Rule | **Disable Wi-Fi/BLE during video DMA** | Wi-Fi radio interrupts starve the microsecond-accurate I2S DMA line buffer, causing horizontal screen tearing. |
