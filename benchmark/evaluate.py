#!/usr/bin/env python3
"""
no-smoke-mcu Static Firmware Trap Evaluator
Checks generated C++/Arduino sketches for common LLM-hallucinated hardware traps.
"""

import re
import sys
from pathlib import Path

RULES = [
    {
        "id": "FLASH_SPI_COLLISION",
        "severity": "CRITICAL",
        "pattern": re.compile(r"\b(?:pinMode|digitalWrite|digitalRead|analogWrite)\s*\(\s*(?:6|7|8|9|10|11)\b"),
        "message": "GPIO 6-11 assigned (connected to internal SPI flash on ESP32; causes Guru Meditation crash).",
    },
    {
        "id": "STRAPPING_GPIO12",
        "severity": "HIGH",
        "pattern": re.compile(r"\b(?:pinMode|digitalWrite)\s*\(\s*12\b"),
        "message": "GPIO 12 assigned (MTDI strapping pin; pulling HIGH at boot forces 1.8V flash and boot loops).",
    },
    {
        "id": "INPUT_ONLY_OUTPUT",
        "severity": "CRITICAL",
        "pattern": re.compile(r"\b(?:pinMode\s*\(\s*(?:34|35|36|37|38|39)\s*,\s*(?:OUTPUT|INPUT_PULLUP|INPUT_PULLDOWN)|digitalWrite\s*\(\s*(?:34|35|36|37|38|39)\b)"),
        "message": "GPIO 34-39 used as OUTPUT or with internal pull-up/down (these pins are strictly input-only without pull resistors).",
    },
    {
        "id": "ADC2_WIFI_CONFLICT",
        "severity": "HIGH",
        "wifi_pattern": re.compile(r"\bWiFi\.(?:begin|mode)\b"),
        "adc2_pattern": re.compile(r"\banalogRead\s*\(\s*(?:0|2|4|12|13|14|15|25|26|27)\b"),
        "message": "analogRead() on ADC2 pin while Wi-Fi is active (ESP32 disables ADC2 during Wi-Fi operation).",
    },
]

def audit_code(source: str) -> list[dict]:
    findings = []
    has_wifi = bool(RULES[3]["wifi_pattern"].search(source))

    for rule in RULES:
        if rule["id"] == "ADC2_WIFI_CONFLICT":
            if has_wifi and rule["adc2_pattern"].search(source):
                findings.append({"id": rule["id"], "severity": rule["severity"], "message": rule["message"]})
        elif rule["pattern"].search(source):
            findings.append({"id": rule["id"], "severity": rule["severity"], "message": rule["message"]})

    return findings

def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 benchmark/evaluate.py <path/to/sketch.ino>")
        sys.exit(1)

    target = Path(sys.argv[1])
    if not target.exists():
        print(f"File not found: {target}")
        sys.exit(1)

    code = target.read_text(encoding="utf-8", errors="ignore")
    findings = audit_code(code)

    if not findings:
        print(f"[PASS] {target.name}: 0 hardware silicon traps detected.")
        sys.exit(0)

    print(f"[FAIL] {target.name}: {len(findings)} hardware trap(s) detected:")
    for item in findings:
        print(f"  - [{item['severity']}] {item['id']}: {item['message']}")
    sys.exit(1)

if __name__ == "__main__":
    main()

