<!-- mcp-name: io.github.tarun-sane/serial-bridge-mcp -->

# 🔌 serial-bridge-mcp (`no-smoke-mcu` v2.0)


[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-lightgrey.svg)](../LICENSE-APACHE)
[![Created by Taruntej](https://img.shields.io/badge/Built_by-Taruntej-blue.svg)](https://x.com/@_taruntej)
[![MCP SDK v2](https://img.shields.io/badge/MCP_SDK-V2-green.svg)](server.py)
[![PyPI Version](https://img.shields.io/pypi/v/serial-bridge-mcp)](https://pypi.org/project/serial-bridge-mcp/)


A **9-tool** closed-loop Python **Model Context Protocol (MCP)** server (`MCPServer` / Python SDK v2) that gives AI coding agents (**Google Antigravity, Void IDE, Cursor, Claude Desktop, Windsurf**) safe, non-blocking USB access to physical microcontrollers (`ESP32`, `ESP32-S3`, `ESP32-C3`, `RP2040`, `STM32`, `Arduino`, `Teensy`)—with built-in pre-flash silicon pin auditing.

## 🛠 Included 9 Hardware Tools
1. `list_serial_ports()` — Auto-detects active USB-UART ports (`/dev/cu.usbserial-*`, `/dev/cu.usbmodem*`, `COM*`).
2. `pre_flash_pin_audit(project_dir)` — Scans `.ino` / `.cpp` files for `GPIO 6–11` flash collisions, `GPIO 0/2/12/15` strapping traps, input-only `OUTPUT` bugs, and `ADC2` + Wi-Fi conflicts.
3. `read_serial_monitor(port, baudrate, duration_sec)` — Bounded log capture (`max 15s / 8KB`) with immediate port release.
4. `reset_and_capture_boot(port, baudrate)` — Toggles `DTR`/`RTS` lines to catch early ROM bootloader loops.
5. `send_serial_command(port, command, baudrate)` — Sends CLI, AT, or JSON commands and returns immediate replies.
6. `watch_until_pattern(port, regex_pattern, baudrate)` — Streams serial output until a target regex matches or times out.
7. `validate_serial_json_stream(port, expected_keys, baudrate)` — Verifies live firmware telemetry against your locked JSON contract.
8. `compile_and_flash(port, project_dir, fqbn)` — Runs `pre_flash_pin_audit`, compiles & uploads via PlatformIO or `arduino-cli`, and captures boot logs.
9. `decode_esp32_crash(log_text)` — Translates `Guru Meditation Error` panics into plain-English fixes offline.

----
## Tool Use

<img width="960" height="540" alt="ToolUse" src="https://github.com/user-attachments/assets/6b0dd30e-7f30-4f84-92e4-eca57788b6dd" />


----
## All Tools List 


<img width="960" height="540" alt="AllToolsList" src="https://github.com/user-attachments/assets/a07d3338-b63c-47b1-acb9-e2b70511094f" />

 
----

## 🚀 Quick Setup (Python 3.10+)

### ⚡ Option A: 5-Second PyPI Setup (`pip` / `uvx` — Recommended)

Install via pip:
```bash
pip install serial-bridge-mcp
```

Or add directly to **Google Antigravity** (`~/.gemini/config/mcp_config.json`), **Cursor** (`~/.cursor/mcp.json`), or **Claude Desktop** (`uvx` runs it from PyPI with zero manual install):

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

### Option B: Manual Virtual Environment Setup (Python 3.10+)

### 1. Create Virtual Environment & Install Dependencies
```bash
cd mcp-server
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Add to Your AI Client (`mcp_config.json` / `claude_desktop_config.json`)
Use this standard config for **Google Antigravity** (`~/.gemini/config/mcp_config.json`), **Cursor** (`~/.cursor/mcp.json`), or **Claude Desktop**:
```json
{
  "mcpServers": {
    "serial-bridge": {
      "command": "/ABSOLUTE/PATH/TO/no-smoke-mcu/mcp-server/.venv/bin/python",
      "args": ["/ABSOLUTE/PATH/TO/no-smoke-mcu/mcp-server/server.py"]
    }
  }
}
```

For **Void IDE / VS Code** (`settings.json`), place it under `"mcp": { "servers": { ... } }`:
```json
{
  "mcp": {
    "servers": {
      "serial-bridge": {
        "command": "/ABSOLUTE/PATH/TO/no-smoke-mcu/mcp-server/.venv/bin/python",
        "args": ["/ABSOLUTE/PATH/TO/no-smoke-mcu/mcp-server/server.py"]
      }
    }
  }
}
```

---

## 📜 License & Attribution

Created by **Tarun Tej V.S** ([@_Taruntej](https://x.com/@_taruntej)).

`serial-bridge-mcp` (`mcp-server/`) is licensed under the **Apache License 2.0 (`Apache-2.0`)** — see the root [`LICENSE-APACHE`](../LICENSE-APACHE) and [`NOTICE`](../NOTICE) files for full terms and attribution requirements.

*(Note: Hardware prompt guardrails and board rulebooks in the parent [`no-smoke-mcu`](https://github.com/tarun-sane/no-smoke-mcu/) repository are licensed separately under [`CC-BY-4.0`](../LICENSE).)*

---
