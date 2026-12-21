# Contributing to no-smoke-mcu ⚡

Welcome! Community pull requests are open for new silicon safety rulebooks and verified wiring examples. Follow the engineering guidelines below so your submission can be reviewed and merged quickly.

## Open for Community Pull Requests
1. **Silicon Safety Rulebooks (`boards/<chip-slug>.md`):** Datasheet-verified pinout locks, boot-strapping states, flash/PSRAM reserved GPIOs, voltage tolerances, and current limits.
2. **Verified Hardware Examples (`examples/`):** Tested pinout tables, level-shifter circuits, and locked firmware-to-app JSON contracts.

## Suggestions & Feature Requests (Issues Only)
- **New Board Requests:** Want a specific microcontroller architecture added? Open an **Issue** with the target chip and any critical pinout or voltage constraints you want covered.
- **Core Guardrail (`SKILL.md`) & MCP Server (`mcp-server/`) Suggestions:** To preserve strict token efficiency and bounded serial safety caps (`15s` / `8KB`), `SKILL.md` and `mcp-server/` are maintained directly by the repository author. To suggest a new universal guardrail or diagnostic tool, please open an **Issue** with a reproducible example.

## Engineering Standards
- **Datasheet-Backed Specs:** Every GPIO restriction, strapping state, or current limit must align with official manufacturer documentation.
- **Keep the Board Index Synced:** When adding a new file under `boards/`, include its entry in the summary table in `boards/README.md`.
- **Focused PRs:** Submit one board rulebook or hardware example per pull request for fast, clean reviews.

## How to Submit
1. Fork `tarun-sane/no-smoke-mcu` and create a feature branch (`feat/add-esp32-c5` or `fix/rp2040-adc-note`).
2. Verify all Markdown tables and links.
3. Open a Pull Request and complete the pre-filled checklist.

## Licensing
By submitting a pull request or contribution, you agree that content contributions to `SKILL.md`, `boards/`, and `examples/` will be licensed under **Creative Commons Attribution 4.0 International (CC-BY-4.0)**, and code contributions to `mcp-server/` will be licensed under **Apache License 2.0 (Apache-2.0)**.
