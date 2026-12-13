# Example: ESP32 BLE Sensor Bridge ↔ Mobile/Web App Contract

**Target Board & Framework:** ESP32 (BLE Notify) | Arduino C++ + TypeScript/React Native

## Hardware-to-Software JSON Contract (Single Source of Truth)

| Key | Type | Unit / Values | Firmware Sender (`ESP32`) | App Receiver (`React / Web`) |
| :--- | :--- | :--- | :--- | :--- |
| `dev` | `string` | Device ID | `"esp32-node-01"` | Displayed in header |
| `temp_c` | `float` | Celsius (`°C`) | `28.4` | Formatted to 1 decimal place |
| `batt_pct` | `int` | `0–100` | `87` | Battery indicator bar |
| `err` | `int` | `0` = OK, `1` = Sensor NACK | `0` | Triggers warning banner if `> 0` |

### Fail-Safe Rules Enforced
- **MTU & Payload Size:** Keeps JSON under **120 bytes** so single BLE notifications never truncate.
- **Parser Guard:** Frontend wraps `JSON.parse()` in `try/catch` and resets connection state if no packet arrives within **5,000 ms**.
