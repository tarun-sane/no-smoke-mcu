# Contributing to no-smoke-mcu ⚡

protect microcontrollers from AI-hallucinated wiring and firmware bugs!

## What You Can Contribute
1. **New Silicon Rulebooks (`boards/<chip-slug>.md`):** Datasheet-verified pinout locks, boot-strapping pins, flash/PSRAM reserved GPIOs, voltage limits, and current budgets.
2. **Verified Hardware Examples (`examples/`):** Tested pinout tables, level-shifter circuits, and locked firmware-to-app JSON contracts.
3. **MCP Server Improvements (`mcp-server/`):** Safe, non-blocking USB serial diagnostics or offline crash-decoder signatures. All serial reads **must** enforce strict time and byte caps (`15s` / `8KB` default).

## Rules Before Opening a Pull Request
- **Datasheet Accuracy First:** Every GPIO restriction, strapping state, or current limit must match official manufacturer datasheets—no guesses.
- **Update the Index Table:** If you add a new file in `boards/`, you must also add its row to the summary table in `boards/README.md`.
- **Keep `SKILL.md` Concise:** Core prompt rules must remain crisp and token-efficient.
- **One Feature Per PR:** Submit separate Pull Requests for separate boards or MCP tools so they can be reviewed and merged quickly.

## How to Submit
1. Fork `tarun-sane/no-smoke-mcu` and create a descriptive branch (`feat/add-esp32-c5` or `fix/rp2040-adc-note`).
2. Verify your markdown formatting and links.
3. Open a Pull Request explaining **which board or failure mode** your change guards against.
