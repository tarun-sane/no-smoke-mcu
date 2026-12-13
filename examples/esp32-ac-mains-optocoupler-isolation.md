# Example: Commercial 230V AC Load Control (Optocoupler + Zero-Cross Triac / Relay)

**Target Board & Framework:** ESP32 / ESP32-S3 | Commercial Smart Relay / Industrial Controller

## High-Voltage Isolation & PCB Creepage Audit

| Subsystem | Required Hardware Design | Commercial Failure Prevented |
| :--- | :--- | :--- |
| Control Isolation | **PC817 Optocoupler** (or `MOC3041` Zero-Cross Optotriac) | ⚠️ **Never share GND between ESP32 low-voltage logic and AC Neutral/Line**—optocoupler provides `3.75kV+` galvanic isolation. |
| PCB Trace Clearance | Minimum **6.4mm creepage/clearance** + milled isolation slot under optocoupler | Prevents high-voltage arc-over across humid or dusty PCB surfaces during IEC/UL safety testing. |
| Inductive Load Snubber | **RC Snubber** (`100Ω` 1W + `0.1µF` X2-rated 275VAC cap) + **MOV Varistor** | Suppresses high-voltage switching arcs when turning off AC fans, pumps, or solenoids that otherwise reset or corrupt the ESP32. |
| Relay Coil Drive | **2N2222 / BSS138 MOSFET** + `1N4007` flyback diode + `10kΩ` gate pull-down | Keeps relay OFF during ESP32 boot/reset (`GPIO 26` or `GPIO 27`—never use strapping pins). |
