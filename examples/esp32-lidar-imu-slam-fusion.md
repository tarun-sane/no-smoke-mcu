# Autonomous Robotics SLAM / Obstacle Node (`VL53L1X` ToF LiDAR + `BNO085` 9-DOF IMU)

## Prompt Given to AI (With `SKILL.md` Active)
> *"Wire a VL53L1X 4-meter Time-of-Flight laser LiDAR and a BNO085 9-DOF IMU to an ESP32 for high-speed obstacle avoidance without I2C clock-stretching lockups."*

## Verified Pinout & Electrical Audit Table

| Peripheral | ESP32 GPIO | Hardware Guardrail & Reason |
| :--- | :--- | :--- |
| **Fast I2C `SDA` / `SCL`** | `GPIO 21` / `GPIO 22` | `400kHz` Fast-Mode I2C with **external `2.2kΩ` pull-ups to `3.3V`** (mandatory for `BNO085` clock-stretching stability). |
| **VL53L1X `XSHUT` Reset** | `GPIO 25` | Hardware shutdown control (`10kΩ` pull-up to `3.3V`) allowing dynamic I2C address reassignment (`0x29 -> 0x30`) if multiple LiDARs share the bus. |
| **VL53L1X `GPIO1` Interrupt** | `GPIO 34` | Input-only interrupt pin (`10kΩ` pull-up); eliminates blocking I2C polling delays. |
| **BNO085 `INT` / `RST`** | `GPIO 35` / `GPIO 26` | Hardware data-ready interrupt on `GPIO 35` (input-only) + clean reset control on `GPIO 26`. |
| **LiDAR Laser Power (`VDD`)** | Filtered `3.3V` Rail | Add `10µF` + `100nF` ceramic decoupling caps within `5mm` of `VL53L1X` to prevent laser pulse voltage droop. |

## Locked Hardware ↔ App JSON Contract
```json
{
  "sensor_fusion": "lidar_imu_v1",
  "range_mm": 1420,
  "yaw_deg": 182.4,
  "pitch_deg": -1.2,
  "roll_deg": 0.5
}
```


