## Summary
<!-- What board rulebook, wiring example, or fix does this PR add, and what hardware failure mode does it prevent? -->


## Related Issue
<!-- Link the issue this resolves (e.g., Closes #12), or write "N/A". -->
Closes #

## Contribution Category
- [ ] **Silicon Safety Rulebook** (`boards/<chip-slug>.md`)
- [ ] **Verified Hardware Example** (`examples/`)
- [ ] **Documentation / Typo Fix**

## Target Silicon & Datasheet Reference
<!-- Required for board rulebooks & examples so specs can be verified quickly. -->
- **Chip / Dev Board:** <!-- e.g., ESP32-C5, STM32H743, RP2350 -->
- **Official Datasheet / Reference Manual:** <!-- Paste official manufacturer datasheet link or section number -->

## Engineering & Safety Checklist
- [ ] **Datasheet-Verified Specs:** Every GPIO restriction, boot-strapping state, ADC conflict, and voltage/current limit matches official manufacturer documentation.
- [ ] **Index Table Updated:** If adding a new file under `boards/`, its row has been added to `boards/README.md`.
- [ ] **Scope Respected:** This PR does not modify author-maintained files (`SKILL.md` or `mcp-server/`).
- [ ] **Single-Feature PR:** Focused on one board rulebook or hardware example for clean review.
- [ ] **Clean Formatting:** All Markdown tables, code blocks, and links render properly.
