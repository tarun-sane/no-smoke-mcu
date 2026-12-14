# Off-Grid LoRa Mesh + GPS Node (`SX1262` + `NEO-M8N` + Antenna SWR Protection)

## Prompt Given to AI (With `SKILL.md` Active)
> *"Build a long-range 868/915MHz LoRa mesh + GPS tracker on an ESP32-S3 using an SX1262 transceiver module and NEO-M8N GPS without burning out the RF power amplifier."*

## Verified Pinout & Electrical Audit Table

| Peripheral | ESP32-S3 GPIO | Hardware Guardrail & Reason |
| :--- | :--- | :--- |
| **SX1262 SPI `SCK / MISO / MOSI`** | `GPIO 12 / GPIO 13 / GPIO 11` | Dedicated `FSPI` bus (`3.3V` logic only; never connect `5V` Arduino pins). |
| **SX1262 `NSS / BUSY / DIO1 / RST`** | `GPIO 10 / GPIO 4 / GPIO 5 / GPIO 6` | `BUSY` (`GPIO 4`) must be polled before every SPI command; `DIO1` (`GPIO 5`) handles hardware TX/RX IRQ. |
| **RF Antenna Guardrail** | `SMA` `50Ω` Antenna | **CRITICAL RF RULE:** Never call `radio.transmit()` without a `50Ω` antenna attached—infinite SWR reflection permanently destroys the `SX1262` PA stage. |
| **NEO-M8N GPS `TX -> ESP32 RX`** | `GPIO 18` (`UART1 RX`) | `9600` baud NMEA stream on hardware `Serial1` (`3.3V` VCC). |
| **Octal PSRAM & USB Guard** | `GPIO 19, 20, 33–37` | **LOCKED:** Left untouched so native USB CDC & Octal PSRAM never panic. |

## Locked Hardware ↔ App JSON Contract
```json
{
  "mesh_node": "lora-s3-01",
  "freq_mhz": 865.0625,
  "rssi_dbm": -94,
  "snr_db": 8.5,
  "lat": 16.5062,
  "lon": 80.6480,
  "sats": 9
}
```


