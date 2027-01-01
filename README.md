# <a name="top"></a>⚡ no-smoke-mcu

**Stop AI from frying your ESP32/Arduino. ⚡ An open-source, anti-hallucination embedded & electronics skill prompt (`SKILL.md`) & MCP built for vibe-coders, makers, robotics hackers, and hardware builders.**

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE) 
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-green.svg)](LICENSE-APACHE)
[![Created by Taruntej](https://img.shields.io/badge/Built_by-Taruntej-blue.svg)](https://x.com/@_taruntej)
[![PyPI Version](https://img.shields.io/pypi/v/serial-bridge-mcp)](https://pypi.org/project/serial-bridge-mcp/)
[![Official MCP Registry](https://img.shields.io/badge/MCP_Registry-serial--bridge--mcp-111111?logo=modelcontextprotocol&logoColor=white)](https://registry.modelcontextprotocol.io/?q=serial-bridge-mcp)
[![PyPI Downloads](https://img.shields.io/pypi/dm/serial-bridge-mcp)](https://pypistats.org/packages/serial-bridge-mcp)

---

> **Verified Adoption (within First 2 Weeks):** `490` unique GitHub cloners (`1,368` clones) · `965` repo views · `103` direct PyPI installs on Dec 31 (`242` total, excluding mirrors) · Listed in the [Official MCP Registry](https://registry.modelcontextprotocol.io/?q=serial-bridge-mcp)

---

Vibe-coding web apps is fast—until you try it on physical hardware. Ask a default LLM to wire an ESP32 and it will happily assign boot-loop strapping pins, feed 5V signals into 3.3V GPIOs, or break your Bluetooth JSON payloads.

**`no-smoke-mcu`** (`SKILL.md`) forces Cursor, Claude, Gemini, and ChatGPT to run strict hardware engineering guardrails *before* writing a single line of firmware.

---
 
 <h1>umel</h1>

> 🌐 **Interactive Web Workbench:** Try **[Umel (`umel.vercel.app`)](https://umel.vercel.app)** — a zero-API, local-first Swiss hardware suite to visually audit GPIO pin-drift, board pinouts, rail power budgets, I2C collisions, and live WebSerial crashes in 1 click!
 
<img width="1470" height="956" alt="Screenshot 2026-12-14 at 3 01 51 PM" src="https://github.com/user-attachments/assets/f64f8ce2-13d9-4432-846e-c9c566784fcd" />

---

## ⚡ Before vs. After `no-smoke-mcu`

| Scenario | ❌ Default LLM Output | ✅ With `no-smoke-mcu` (`SKILL.md`) |
| :--- | :--- | :--- |
| **Analog Sensor + Wi-Fi** | Assigns **GPIO 4 or GPIO 15 (ADC2)** — silently fails as soon as Wi-Fi turns on. | Flags the **ADC2/Wi-Fi conflict** and assigns **GPIO 34 (ADC1)** instead. |
| **5V Ultrasonic Sensor on ESP32** | Wires Echo pin directly to 3.3V GPIO — risks letting the magic smoke out. | Adds a **1kΩ / 2kΩ voltage divider warning** in the Pinout Table first. |
| **Firmware ↔ Mobile/Web App** | Changes C++ BLE/Serial struct without updating your React Native / Web JSON parser. | Outputs a **locked Hardware ↔ Software JSON Contract** so both stay synced. |
| **Existing Firmware Edits** | Rewrites your entire `.ino` / `.cpp` file and accidentally deletes working pin setups. | Outputs **only minimal modified functions** and preserves working logic. |

---

## ⚡ In One Minute

1. **Pre-Code Silicon Audits (`SKILL.md` + 23 `boards/`):** Forces Cursor, Claude, Gemini, and ChatGPT to verify strapping pins (`GPIO 0/2/12`), `VDD_SPI` flash voltages (`GPIO 45`), ADC2/Wi-Fi conflicts, and `1kΩ/2kΩ` voltage dividers *before* generating `.ino`/`.cpp` code.
2. **Locked Firmware ↔ App Contracts:** Freezes BLE/Serial JSON schemas so firmware refactors never silently break your React Native or web dashboard.
3. **Bounded USB Serial MCP (`serial-bridge-mcp`):** A 9-tool Python MCP server with hard **15s / 8KB** read caps so AI agents can inspect live `Guru Meditation` or brownout crash loops without freezing your terminal.
4. **Zero-API Browser X-Ray (`Umel`):** Visual pin-drift diffing, power rail budgets, and offline WebSerial crash decoding in 1 click at [umel.vercel.app](https://umel.vercel.app).

## ⚠️ Honest Limits
- **Pre-Flash & Firmware Guardrail Only:** Catches AI-hallucinated pin assignments, voltage mismatches, and dropped `Wire.begin()` calls before flashing—it cannot detect loose breadboard jumpers or physical short circuits.
- **23 Dedicated Boards + Universal Fallback:** Enforces datasheet-specific rules for 23 microcontrollers (see `boards/`). Unlisted chips fall back to universal 3.3V/5V logic-level and I2C/SPI safety checks.

---

## 🚀 Quick Install (30 Seconds)

### Option 1: One-Line Terminal Install (Cursor / Windsurf)
Run this in your project root to drop `no-smoke-mcu` straight into `.cursorrules`:
```bash
curl -sL https://raw.githubusercontent.com/tarun-sane/no-smoke-mcu/refs/heads/main/SKILL.md -o .cursorrules
```
### Option 2: 5-Second USB Serial MCP Install (PyPI — `pip` / `uvx`)

Install via pip:
```bash
pip install serial-bridge-mcp
```

Or add directly to **Cursor**, **Claude Desktop**, **Windsurf**, or **Google Antigravity** (`uvx` runs it from PyPI with zero manual install):
```json
{
  "mcpServers": {
    "serial-bridge": {
      "command": "uvx",
      "args": ["serial-bridge-mcp"]
    }
  }
}
```

*Or from GitHub `main` (bleeding-edge):*
```json
{
  "mcpServers": {
    "serial-bridge": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/tarun-sane/no-smoke-mcu#subdirectory=mcp-server",
        "serial-bridge-mcp"
      ]
    }
  }
}
```

### Option 3: Manual Setup (Any AI Tool)
1. Copy the contents of [`SKILL.md`](./SKILL.md)  (and your specific microcontroller rulebook from [`boards/`](./boards/)).
2. Paste it into:
   - **Cursor / Windsurf:** `.cursorrules` or `.windsurfrules` in your project root.
   - **Claude Projects / Gemini Gems:** **Custom Instructions**.
   - **ChatGPT / Claude Web:** Paste at the start of your hardware build chat.

---

> **🛡️ Saved a board from the magic smoke?** Click **[⭐ Jump to Top & Star](#top)**  to bookmark these 23 microcontroller rulebooks—and drop your build in [Discussions](https://github.com/tarun-sane/no-smoke-mcu/discussions/)!

---

## 📂 Repository Map

- **[`SKILL.md`](SKILL.md):** Core anti-hallucination prompt rules for logic levels, strapping pins, memory limits, and locked firmware-to-app JSON contracts.
- **[`boards/`](boards/README.md):**  Dedicated silicon safety rulebooks across 23 boards (`ESP32-WROOM-32`, `ESP32-S2`, `ESP32-S3`, `ESP32-C2`, `ESP32-C3`, `ESP32-C5`, `ESP32-C6`, `ESP32-H2`, `ESP32-P4`, `ESP8266`, `RP2040`, `RP2350`, `STM32F103`, `STM32F411`, `STM32H7`, `Arduino Uno R3`, `Arduino Mega 2560`, `Arduino Nano R3`, `Arduino Nano Every`, `ATtiny85`, `nRF52840`, `Teensy 4.0/4.1`, and `XIAO SAMD21`).
- **[`mcp-server/`](mcp-server/README.md):** 9-tool Python MCP server (`serial-bridge-mcp`) with hard time and byte caps (`15s` / `8KB`) so serial ports never lock up.
- **[`examples/`](examples/):** Verified pinout tables, level-shifter audits, and JSON contracts covering sensors, motors, displays, rockets, drones, and robotics.
- **benchmark/ :** [`o4r-bench`](./benchmark/) — Reproducible 15-prompt LLM hardware failure benchmark (`prompts.json` + zero-dependency `evaluate.py` static silicon auditor) with public chat transcript verification.


---

## 🗺 Roadmap

- [x] **v1.0 (Live):** `SKILL.md` — Anti-hallucination GPIO, voltage, memory, and firmware-to-app contract guardrails.
- [x] **v1.2 (Live):** **[Umel (`umel.vercel.app`)](https://vercel.app)** — 8-tool local-first Swiss browser workbench for pin-drift diffing, pinout X-ray, power budgets & WebSerial crash decoding.
- [x] **v1.5 (Live):** **[`examples/`](examples/)** — Verified pinout tables, level-shifter audits, and locked JSON contracts across sensors, motors, rockets, drones, and robotics.
- [x] **v1.9 (Live):** **[`boards/`](boards/README.md)** — Dedicated silicon safety rulebooks across 23 microcontroller architectures (`ESP32`, `S3`, `C3`, `C6`, `ESP8266`, `RP2040`, `STM32`, `Uno R3`, `nRF52840`, `Teensy 4` , `ESP32-h2` , `ESP32-p4`  ).
- [x] **v2.0 (Live):** **[`mcp-server/`](mcp-server/README.md)** (`serial-bridge-mcp`) — 9-tool Python MCP server connecting USB serial ports directly to AI agents for bounded live crash-log debugging (`15s / 8KB`) without hanging terminals.


---
      
### ⭐ Star this repo for upcoming v3.0 hardware tools, new board rulebooks & live firmware blueprints!

---

## 📜 License & Attribution

Created by **Tarun Tej V.S** ([@_Taruntej](https://x.com/@_taruntej)).

This repository uses a dual-license split so both hardware rulebooks and executable code remain easy to adopt with clear attribution:

* **Prompts, Board Rulebooks & Examples (`SKILL.md`, `boards/`, `examples/`):** Licensed under **Creative Commons Attribution 4.0 International (`CC-BY-4.0`)** — see [`LICENSE`](LICENSE). Please keep the attribution header and credit [@_Taruntej](https://x.com/@_taruntej) / link back to [`tarun-sane/no-smoke-mcu`](https://github.com/tarun-sane/no-smoke-mcu).
* **Software & MCP Server (`mcp-server/` and source code):** Licensed under the **Apache License 2.0 (`Apache-2.0`)** — see [`LICENSE-APACHE`](LICENSE-APACHE) and [`NOTICE`](NOTICE).


