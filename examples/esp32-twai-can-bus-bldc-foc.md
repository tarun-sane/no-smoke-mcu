# Robotics CAN-Bus Actuator Node (`SN65HVD230` CAN + `AS5600` Magnetic Encoder)

## Prompt Given to AI (With `SKILL.md` Active)
> *"Connect an ESP32 to a 1Mbps CAN-bus robotics motor network using an SN65HVD230 transceiver and read rotor shaft angle from an AS5600 12-bit magnetic encoder."*

## Verified Pinout & Electrical Audit Table

| Peripheral | ESP32 GPIO | Hardware Guardrail & Reason |
| :--- | :--- | :--- |
| **TWAI CAN `TX` -> Transceiver `D`** | `GPIO 27` | Uses `3.3V` **`SN65HVD230`** transceiver (blocks `5V` `MCP2551` transceivers that destroy `3.3V` ESP32 RX pins). |
| **TWAI CAN `RX` <- Transceiver `R`** | `GPIO 26` | Clean non-strapping GPIO (`GPIO 0, 2, 12, 15` avoided so CAN bus traffic never triggers bootloader mode). |
| **AS5600 `SDA` / `SCL`** | `GPIO 21` / `GPIO 22` | `400kHz` I2C (`0x36` fixed address); `AS5600` `DIR` pin tied to `GND`, `PGO` left floating, `3.3V` mode (`VDD5V` tied to `VDD3V3`). |
| **CAN Differential `CANH` / `CANL`** | `120Ω` Termination | Enable `120Ω` termination resistor jumper ONLY on the two physical end nodes of the CAN bus. |

## Locked Hardware ↔ App JSON Contract
```json
{
  "can_id": "0x141",
  "shaft_angle_deg": 247.85,
  "target_rpm": 1200,
  "bus_errors": 0
}
```


