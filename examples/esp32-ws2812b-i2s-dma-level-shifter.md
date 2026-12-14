# Glitch-Free 1,000-LED WS2812B Matrix (`I2S DMA` + `74AHCT125` `3.3V -> 5V` Buffer)

## Prompt Given to AI (With `SKILL.md` Active)
> *"Drive 1,000 WS2812B addressable LEDs from an ESP32 while streaming Art-Net/E1.31 lighting data over Wi-Fi without flickering or burning out the first pixel."*

## Verified Pinout & Electrical Audit Table

| Peripheral | ESP32 GPIO | Hardware Guardrail & Reason |
| :--- | :--- | :--- |
| **LED Data (`I2S0` DMA Out)** | `GPIO 25` -> `74AHCT125` | **CRITICAL:** WS2812B requires `VIH >= 3.5V` (`0.7 × 5V`); route `3.3V` `GPIO 25` through a **`74AHCT125`** `3.3V -> 5V` logic buffer + `330Ω` series damping resistor. |
| **5V Power Injection & Bulk Cap** | `5V / 20A` PSU | Inject `5V` + `GND` every `150` LEDs; place a **`1000µF 10V`** electrolytic capacitor across `5V` and `GND` at the strip start to absorb power-on inrush spikes. |
| **Common Ground Tie** | `ESP32 GND <-> PSU GND` | Mandatory shared ground reference between `3.3V` ESP32 logic and `5V` LED power supply. |
| **Strapping Pin Guard** | `GPIO 0, 2, 12, 15` | Never used for LED data lines (prevents boot failures when `74AHCT125` inputs load the pin). |

## Locked Hardware ↔ App JSON Contract
```json
{
  "universe": 1,
  "pixel_count": 1000,
  "fps": 60,
  "brightness_pct": 45,
  "wifi_rssi": -58
}
```

