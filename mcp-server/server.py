# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Tarun Tej V.S (@_Taruntej)

import json
import os
import re
import subprocess
import time
from pathlib import Path
import serial
import serial.tools.list_ports
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("serial-bridge-mcp")

MAX_DURATION_SEC = 15.0
MAX_BYTES = 8192

SPI_FLASH_PINS = {6, 7, 8, 9, 10, 11}
STRAPPING_PINS = {0, 2, 12, 15}
INPUT_ONLY_PINS = {34, 35, 36, 39}
ADC2_PINS = {0, 2, 4, 12, 13, 14, 15, 25, 26, 27}


def _audit_firmware_source(code: str, filename: str) -> list[str]:
    issues = []
    uses_wifi = bool(re.search(r"\bWiFi\.begin\s*\(", code))

    pin_map: dict[str, int] = {}
    for name, val in re.findall(r"#define\s+([A-Za-z_]\w*)\s+(\d+)", code):
        pin_map[name] = int(val)
    for name, val in re.findall(r"(?:const|constexpr)\s+(?:int|uint8_t)\s+([A-Za-z_]\w*)\s*=\s*(\d+)", code):
        pin_map[name] = int(val)

    for name, pin in pin_map.items():
        if pin in SPI_FLASH_PINS:
            issues.append(f"[CRITICAL] {filename}: {name} uses GPIO {pin} (Internal SPI Flash — instant boot crash).")
        if pin in STRAPPING_PINS:
            issues.append(f"[HAZARD] {filename}: {name} uses GPIO {pin} (Boot strapping pin — can prevent booting).")

    for target in re.findall(r"pinMode\s*\(\s*([A-Za-z0-9_]+)\s*,\s*OUTPUT\s*\)", code):
        pin = int(target) if target.isdigit() else pin_map.get(target)
        if pin in INPUT_ONLY_PINS:
            issues.append(f"[ERROR] {filename}: GPIO {pin} ({target}) is INPUT-ONLY and cannot be configured as OUTPUT.")

    if uses_wifi:
        for target in re.findall(r"analogRead\s*\(\s*([A-Za-z0-9_]+)\s*\)", code):
            pin = int(target) if target.isdigit() else pin_map.get(target)
            if pin in ADC2_PINS:
                issues.append(
                    f"[CONFLICT] {filename}: analogRead({target} / GPIO {pin}) uses ADC2, which fails when WiFi.begin() is active. Move to ADC1 (GPIO 32-39)."
                )

    return issues


@mcp.tool()
def list_serial_ports() -> str:
    """Auto-detect active USB-UART ports (/dev/cu.usbserial-*, /dev/cu.usbmodem*) with OS path and hardware IDs."""
    ports = serial.tools.list_ports.comports()
    if not ports:
        return "No active USB serial ports detected. Check USB data cable and board power."
    return "\n".join(f"- {p.device} | Desc: {p.description} | HWID: {p.hwid}" for p in ports)


@mcp.tool()
def pre_flash_pin_audit(project_dir: str) -> str:
    """Scan all .ino and .cpp files in project_dir for ESP32 SPI flash, strapping, input-only, and ADC2+WiFi hazards."""
    root = Path(project_dir)
    if not root.exists():
        return f"Invalid path: {project_dir}"

    files = [root] if root.is_file() else list(root.rglob("*.ino")) + list(root.rglob("*.cpp"))
    if not files:
        return f"No .ino or .cpp firmware files found in {project_dir}"

    all_issues: list[str] = []
    for f in files:
        all_issues.extend(_audit_firmware_source(f.read_text(errors="ignore"), f.name))

    if all_issues:
        return "### ❌ Pre-Flash Silicon Audit Failed\n" + "\n".join(f"- {i}" for i in all_issues)
    return f"✅ Pre-Flash Silicon Audit Passed ({len(files)} file(s) checked): Zero ESP32 pin hazards detected."


@mcp.tool()
def read_serial_monitor(port: str, baudrate: int = 115200, duration_sec: float = 3.0) -> str:
    """Capture live USB serial logs for a bounded duration (max 15s / 8KB) and immediately release the port."""
    duration = max(0.5, min(duration_sec, MAX_DURATION_SEC))
    captured = bytearray()
    deadline = time.monotonic() + duration
    try:
        with serial.Serial(port, baudrate=baudrate, timeout=0.2) as ser:
            while time.monotonic() < deadline and len(captured) < MAX_BYTES:
                chunk = ser.read(ser.in_waiting or 1)
                if chunk:
                    captured.extend(chunk)
        text = captured.decode("utf-8", errors="replace").strip()
        return text if text else f"[No serial data received on {port} at {baudrate} baud in {duration}s]"
    except Exception as e:
        return f"Serial error on {port}: {e}"


@mcp.tool()
def reset_and_capture_boot(port: str, baudrate: int = 115200, capture_sec: float = 3.0) -> str:
    """Toggle DTR/RTS lines to hard-reset ESP32/Arduino and capture ROM/bootloader startup logs."""
    duration = max(1.0, min(capture_sec, 10.0))
    captured = bytearray()
    try:
        with serial.Serial(port, baudrate=baudrate, timeout=0.2) as ser:
            ser.dtr = False
            ser.rts = True
            time.sleep(0.1)
            ser.rts = False
            time.sleep(0.05)
            ser.reset_input_buffer()
            deadline = time.monotonic() + duration
            while time.monotonic() < deadline and len(captured) < MAX_BYTES:
                chunk = ser.read(ser.in_waiting or 1)
                if chunk:
                    captured.extend(chunk)
        text = captured.decode("utf-8", errors="replace").strip()
        return text if text else f"[Board reset on {port}, but no boot output captured at {baudrate} baud]"
    except Exception as e:
        return f"Reset/boot capture failed on {port}: {e}"


@mcp.tool()
def send_serial_command(port: str, command: str, baudrate: int = 115200, wait_sec: float = 1.5) -> str:
    """Send a single CLI, AT, or JSON command followed by newline and read the immediate response."""
    wait = max(0.2, min(wait_sec, 10.0))
    payload = command if command.endswith("\n") else f"{command}\n"
    captured = bytearray()
    try:
        with serial.Serial(port, baudrate=baudrate, timeout=0.2) as ser:
            time.sleep(0.1)
            ser.reset_input_buffer()
            ser.write(payload.encode("utf-8"))
            ser.flush()
            deadline = time.monotonic() + wait
            while time.monotonic() < deadline and len(captured) < MAX_BYTES:
                chunk = ser.read(ser.in_waiting or 1)
                if chunk:
                    captured.extend(chunk)
        text = captured.decode("utf-8", errors="replace").strip()
        return text if text else f"[Sent '{command.strip()}', no reply within {wait}s]"
    except Exception as e:
        return f"Command failed on {port}: {e}"


@mcp.tool()
def watch_until_pattern(port: str, regex_pattern: str, baudrate: int = 115200, timeout_sec: float = 10.0) -> str:
    """Stream serial lines until regex_pattern matches or timeout expires, then immediately close the port."""
    timeout = max(1.0, min(timeout_sec, MAX_DURATION_SEC))
    compiled = re.compile(regex_pattern, re.IGNORECASE)
    lines = []
    deadline = time.monotonic() + timeout
    try:
        with serial.Serial(port, baudrate=baudrate, timeout=0.25) as ser:
            while time.monotonic() < deadline:
                raw = ser.readline()
                if raw:
                    line = raw.decode("utf-8", errors="replace").rstrip()
                    lines.append(line)
                    if compiled.search(line):
                        return f"[MATCHED '{regex_pattern}']\n" + "\n".join(lines[-25:])
        return f"[TIMEOUT after {timeout}s without matching '{regex_pattern}']\n" + "\n".join(lines[-25:])
    except Exception as e:
        return f"Watch failed on {port}: {e}"


@mcp.tool()
def validate_serial_json_stream(
    port: str, expected_keys: str = "", baudrate: int = 115200, duration_sec: float = 4.0
) -> str:
    """Capture serial telemetry lines and verify valid JSON framing and required contract keys (comma-separated)."""
    raw_logs = read_serial_monitor(port=port, baudrate=baudrate, duration_sec=duration_sec)
    if raw_logs.startswith("[No serial data") or raw_logs.startswith("Serial error"):
        return raw_logs

    required = [k.strip() for k in expected_keys.split(",") if k.strip()]
    valid_packets = []
    parse_errors = []

    for line in raw_logs.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            obj = json.loads(line)
            missing = [k for k in required if k not in obj]
            if missing:
                parse_errors.append(f"Missing keys {missing} in: {line}")
            else:
                valid_packets.append(obj)
        except json.JSONDecodeError as e:
            parse_errors.append(f"Malformed JSON ({e}): {line}")

    summary = [
        f"Valid JSON packets: {len(valid_packets)}",
        f"Contract/Parse errors: {len(parse_errors)}",
    ]
    if valid_packets:
        summary.append(f"Latest valid payload: {json.dumps(valid_packets[-1])}")
    if parse_errors:
        summary.append("Errors:\n" + "\n".join(f"- {err}" for err in parse_errors[:5]))
    return "\n".join(summary)


@mcp.tool()
def compile_and_flash(
    port: str, project_dir: str, fqbn: str = "esp32:esp32:esp32", skip_audit: bool = False
) -> str:
    """Run pre-flash silicon audit, compile & upload via PlatformIO or arduino-cli, then capture 2s of boot logs."""
    if not os.path.isdir(project_dir):
        return f"Invalid project directory: {project_dir}"

    if not skip_audit:
        audit_result = pre_flash_pin_audit(project_dir)
        if "Audit Failed" in audit_result:
            return f"[FLASH BLOCKED BY NO-SMOKE-MCU GUARDRAIL]\n{audit_result}"

    try:
        if os.path.exists(os.path.join(project_dir, "platformio.ini")):
            cmd = ["pio", "run", "--target", "upload", "--upload-port", port]
        else:
            cmd = ["arduino-cli", "compile", "--upload", "-p", port, "--fqbn", fqbn, project_dir]

        proc = subprocess.run(cmd, cwd=project_dir, capture_output=True, text=True, timeout=90)
        output = (proc.stdout + "\n" + proc.stderr).strip()
        if proc.returncode != 0:
            return f"[BUILD/FLASH FAILED]\n{output[-3000:]}"

        boot_logs = read_serial_monitor(port=port, baudrate=115200, duration_sec=2.0)
        return f"[FLASH SUCCESS]\n{output[-1200:]}\n\n[BOOT LOGS]\n{boot_logs}"
    except Exception as e:
        return f"Compile/flash execution error: {e}"


@mcp.tool()
def decode_esp32_crash(log_text: str) -> str:
    """Translate ESP32 Guru Meditation Error panic reasons into plain-English hardware/firmware fixes."""
    patterns = {
        "LoadProhibited": "Null or invalid pointer dereference. Check uninitialized pointers, missing begin() calls, or out-of-bounds array indexing.",
        "StoreProhibited": "Attempted to write to an invalid or read-only memory address. Check buffer overflows or unallocated pointers.",
        "InstrFetchProhibited": "CPU jumped to invalid instruction address. Often caused by stack overflow or missing IRAM_ATTR on an interrupt handler (ISR).",
        "Task watchdog": "A loop or ISR blocked the CPU too long without yielding. Move heavy math/delays out of ISRs and call vTaskDelay() / yield().",
        "Brownout detector": "Supply voltage dipped below ~2.43V (common during Wi-Fi TX bursts). Add a 470uF capacitor across 3.3V/GND or use a stronger 5V regulator.",
        "flash read err": "Strapping pin conflict (GPIO 0, 2, 12, 15) or corrupted flash mode. Disconnect external loads from GPIO 12 (MTDI) during boot.",
    }
    findings = [f"- **{k}:** {v}" for k, v in patterns.items() if k.lower() in log_text.lower()]
    if not findings:
        return "No standard ESP32 Guru Meditation signature matched. Check baud rate (try 74880 or 115200) and power rail stability."
    return "### ESP32 Crash Root-Cause Diagnosis\n" + "\n".join(findings)


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()




