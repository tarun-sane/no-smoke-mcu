# High-Speed Telemetry Blackbox (`MicroSD SPI` + `DS3231` Precision RTC)

## Prompt Given to AI (With `SKILL.md` Active)
> *"Build a high-speed CSV/JSON telemetry datalogger on an ESP32 using a MicroSD SPI module and a DS3231 RTC without SD-card boot loops."*

## Verified Pinout & Electrical Audit Table

| Peripheral | ESP32 GPIO | Hardware Guardrail & Reason |
| :--- | :--- | :--- |
| **MicroSD `MOSI / MISO / SCK`** | `GPIO 23 / GPIO 19 / GPIO 18` | Standard hardware `VSPI` bus (`3.3V` logic only; bypass onboard `5V -> 3.3V` LDO if powering directly from `3.3V`). |
| **MicroSD `CS` (Chip Select)** | `GPIO 5` | **CRITICAL:** Never assign `SD_CS` to `GPIO 12` or `GPIO 15`—inserted SD cards pull `CS` HIGH via internal `50kΩ` pull-ups, triggering a `GPIO 12` `1.8V` flash boot failure! |
| **DS3231 `SDA` / `SCL` (`0x68`)** | `GPIO 21` / `GPIO 22` | `400kHz` I2C bus (`4.7kΩ` pull-ups to `3.3V`); use `DS3231` (not `DS1307`, which requires `5V` VCC). |
| **Power-Loss Flush Guard** | `1000µF` Cap on `3.3V` | Buffers `3.3V` rail for `~15ms` on sudden power unplug so `file.close()` finishes without corrupting the FAT32 partition. |

## Locked Hardware ↔ App JSON Contract
```json
{
  "log_file": "/2026_12_15.csv",
  "iso_time": "2026-12-15T02:28:00Z",
  "bytes_written": 48210,
  "sd_ok": true
}
```


