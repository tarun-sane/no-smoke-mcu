# ESP32-S3 Edge AI Vision + Voice Assistant (`OV2640` + `INMP441` + Octal PSRAM)

## Prompt Given to AI (With `SKILL.md` Active)
> *"Build an offline Edge AI wake-word + camera object-detection node on an ESP32-S3 N16R8 (16MB Flash / 8MB Octal PSRAM) using an OV2640 camera and INMP441 I2S microphone."*

## Verified Pinout & Silicon Bus Audit Table

| Peripheral | ESP32-S3 GPIO | Hardware Guardrail & Reason |
| :--- | :--- | :--- |
| **Octal PSRAM (`N16R8`)** | `GPIO 33 – GPIO 37` | **LOCKED SILICON:** Reserved internally for Octal SPI PSRAM; assigning any camera/mic pin here causes instant `LoadProhibited` boot panic. |
| **Native USB CDC/JTAG** | `GPIO 19` / `GPIO 20` | **LOCKED:** Reserved for USB Serial/JTAG debugging & flashing. |
| **OV2640 `XCLK` / `PCLK`** | `GPIO 10` / `GPIO 13` | `20MHz` LEDC clock output; keep trace short (`< 5cm`) to prevent EMI frame tearing. |
| **OV2640 `SIOD` / `SIOC`** | `GPIO 4` / `GPIO 5` | Dedicated SCCB (I2C) camera control bus (`4.7kΩ` pull-ups to `3.3V`). |
| **OV2640 `D0–D7` Bus** | `GPIO 15, 17, 18, 16, 14, 12, 11, 48` | Clean non-strapping parallel data bus (`GPIO 45, 46` strictly avoided). |
| **INMP441 I2S `SCK / WS / SD`** | `GPIO 41 / GPIO 42 / GPIO 2` | Dedicated `I2S0` DMA audio bus (`L/R` tied to `GND` for Left channel; `3.3V` logic only). |

## Locked Hardware ↔ App JSON Contract
```json
{
  "node": "esp32s3-edge-ai",
  "wake_word": "hey_jarvis",
  "detected_class": "person",
  "confidence": 0.94,
  "psram_free_kb": 6840
}
```
