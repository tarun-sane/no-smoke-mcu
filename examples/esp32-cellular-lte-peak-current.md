# Example: Commercial Cellular IoT (`A7670E` / `SIM7600` LTE Modem + ESP32)

**Target Board & Framework:** ESP32-S3 + 4G LTE Cat-1 Modem | Arduino C++ / ESP-IDF

## Power Rail & UART Flow-Control Audit

| Pin / Rail | Hardware Requirement | Commercial Failure Prevented |
| :--- | :--- | :--- |
| Modem `VBAT` (`3.4V–4.2V`) | Dedicated **3A Buck Regulator** (`TPS54302` / `MP1584`) + **`1000µF` Low-ESR Tant/Electrolytic cap** right at modem pins | ⚠️ **Never power an LTE modem from the ESP32 `3.3V` LDO**—2A TX bursts drop rail voltage below 3.0V and trigger infinite modem boot loops. |
| UART Logic Levels | `1.8V` to `3.3V` level shifter (`TXB0104` or discrete BSS138) if modem uses `1.8V` I/O | Prevents over-voltaging `1.8V` modem UART pins with `3.3V` ESP32 TX signals. |
| Hardware UART | `GPIO 17 (TX)` / `GPIO 18 (RX)` (`Serial1`) + `PWRKEY` on `GPIO 21` | Keeps `UART0` free for debugging and allows firmware to hard-reset a hung cellular modem via `PWRKEY` pulse. |
