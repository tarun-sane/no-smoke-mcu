# Ultra-Low-Power Solar E-Paper Display (`Waveshare 4.2"` + `Deep Sleep` Leakage Guard)

## Prompt Given to AI (With `SKILL.md` Active)
> *"Build a solar-powered 4.2-inch SPI E-Paper dashboard on an ESP32 that wakes every 30 minutes over Wi-Fi and lasts 6+ months on a 2000mAh LiPo battery."*

## Verified Pinout & Power-Leakage Audit Table

| Peripheral | ESP32 GPIO | Hardware Guardrail & Reason |
| :--- | :--- | :--- |
| **E-Paper `MOSI` / `CLK`** | `GPIO 23` / `GPIO 18` | Hardware `VSPI` bus (`3.3V` logic only; E-Paper `MISO` not needed). |
| **E-Paper `CS / DC / RST / BUSY`** | `GPIO 5 / GPIO 17 / GPIO 16 / GPIO 4` | **CRITICAL SLEEP RULE:** Before `esp_deep_sleep_start()`, call `epd.hibernate()` and set `CS`, `DC`, `RST` to `INPUT` or `gpio_hold_en()` so SPI pins do not back-power the E-Ink driver IC (`4mA` parasitic drain). |
| **LiPo Regulator Choice** | `HT7333-A` or `TPS62740` | **NEVER** use a DevKit with onboard `AMS1117` (`5mA` quiescent draw drains 2000mAh in 16 days); use low-Iq LDO (`< 4µA` quiescent). |
| **Solar Charge Controller** | `CN3791` MPPT (`6V` Panel) | Set MPPT voltage to `5.5V` with `100kΩ / 100kΩ` battery divider on `GPIO 34` (`ADC1`). |

## Locked Hardware ↔ App JSON Contract
```json
{
  "node": "epaper-solar-01",
  "sleep_min": 30,
  "vbat_v": 4.12,
  "solar_charging": true,
  "deep_sleep_ua": 14
}
```

