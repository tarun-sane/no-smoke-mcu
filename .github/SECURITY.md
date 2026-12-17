# Security Policy

## Supported Versions

Security updates and patches are currently provided for the latest release of **no-smoke-mcu** (`v2.0+`), including `SKILL.md`, board rulebooks, and `serial-bridge-mcp`.

| Version | Supported          |
| ------- | ------------------ |
| v2.0.x  | :white_check_mark: |
| < v2.0  | :x:                |

## Scope

I especially welcome security reports regarding:
* **`mcp-server/` (`serial-bridge-mcp`):** Arbitrary code execution, serial port lockups/DoS bypassing the 15s/8KB caps, or unsafe handling of serial data.
* **Hardware Guardrail Bypasses:** Edge cases in `SKILL.md` or `boards/` where dangerous electrical configurations (e.g., 5V-to-3.3V overvoltage or unsafe strapping pins) slip past the anti-hallucination checks.

## Reporting a Vulnerability

**Please do not report security vulnerabilities through public GitHub issues.**

Instead, report them privately using one of the following methods:
1. **GitHub Private Vulnerability Reporting:** Navigate to the **Security** tab of this repository and click **"Report a vulnerability"**.
2. **Direct Message:** Reach out directly to me (**Taruntej / `x.com/@_Taruntej`**).
3. **DM on X:** [@_Taruntej](https://x.com/@_taruntej)

### What to Include
To help me triage the issue quickly, please include:
* A clear description of the vulnerability and potential impact (software or hardware).
* Steps to reproduce (including OS, Python version, AI client, and target MCU board).
* Any proof-of-concept code, serial logs, or prompt inputs that trigger the behavior.

### Response Timeline
* **Acknowledgment:** Within 48–72 hours.
* **Resolution:** Critical vulnerabilities in `serial-bridge-mcp` or safety rulebooks are prioritized for a patch within 7 days.
