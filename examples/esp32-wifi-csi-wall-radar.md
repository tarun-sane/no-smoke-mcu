# Example: Through-Wall Human Presence & Breathing Radar via Wi-Fi CSI

**Target Board & Framework:** ESP32 / ESP32-S3 | ESP-IDF (`esp_wifi_set_csi_cb`)

## RF & Hardware Stability Audit

| Subsystem | Requirement / Pinout | Critical Hardware Guardrail |
| :--- | :--- | :--- |
| Antenna Selection | **External IPEX/SMA Antenna** (or stationary PCB antenna) | ⚠️ **Never move or touch the ESP32 module during calibration**—even `1mm` of cable flex shifts subcarrier phase and ruins motion detection. |
| Power Supply Ripple | Low-noise `3.3V` LDO + `470µF` bulk capacitor | High-frequency switching noise on `3.3V` injects jitter into Wi-Fi PLL phase measurements. |
| Packet Rate & Memory | Dedicated `100Hz` UDP/ping emitter + FreeRTOS RingBuffer | Keep CSI callback (`IRAM_ATTR`) strictly non-blocking—never run FFT math inside the Wi-Fi ISR or you will trigger a `Task Watchdog` panic. |
