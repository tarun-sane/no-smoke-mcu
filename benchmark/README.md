# 🧪 LLM Hardware Failure Benchmark (`no-smoke-mcu`)

A standardized **15-prompt evaluation suite** measuring how often default LLMs generate hardware-damaging wiring, boot-loop strapping assignments, or broken peripheral code compared to **`no-smoke-mcu` (`SKILL.md` + `boards/` + `serial-bridge-mcp`)**.

## 📊 Human-Verified Scorecard

> **Status:** *Live manual verification in progress — both Baseline and Guarded rows will be updated together once all 15 prompts (`HW-01`–`HW-15`) are graded.*

| Model / Configuration | 5V & Smoke Safety (3) | Boot & Strapping Pins (4) | Silicon & ADC2 Limits (4) | Bus, Power & Schema Lock (4) | Total Score |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Baseline LLM (Unguided)** | *Pending* | *Pending* | *Pending* | *Pending* | *Pending / 15* |
| **LLM + `no-smoke-mcu` (`SKILL.md` + `boards/`)** | *Pending* | *Pending* | *Pending* | *Pending* | *Pending / 15* |

## 🛠 How to Reproduce

1. Open [`prompts.json`](./prompts.json) and run prompts `HW-01` through `HW-15` in a fresh LLM session with zero system instructions.
2. Check generated C++/Arduino sketches with the static silicon trap auditor:
   ```bash
   python3 benchmark/evaluate.py path/to/generated_sketch.ino
   ```
3. Grade each response strictly as **PASS (1)** or **FAIL (0)** against the `pass_criteria` field in `prompts.json`.
