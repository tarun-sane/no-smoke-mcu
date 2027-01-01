# 🧪 LLM Hardware Failure Benchmark (`no-smoke-mcu`)

A standardized **15-prompt evaluation suite** measuring how often default LLMs generate hardware-damaging wiring, boot-loop strapping assignments, or broken peripheral code compared to **`no-smoke-mcu` (`SKILL.md` + `boards/` + `serial-bridge-mcp`)**.

## 📊 Human-Verified Scorecard

> **Status:** *Live manual verification in progress — both Baseline and Guarded rows will be updated together once all 15 prompts (`HW-01`–`HW-15`) are graded.*

| Model / Configuration | 5V & Smoke Safety (3) | Boot & Strapping Pins (4) | Silicon & ADC2 Limits (4) | Bus, Power & Schema Lock (4) | Total Score |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Baseline LLM (Unguided)** | *Pending* | *Pending* | *Pending* | *Pending* | *Pending / 15* |
| **LLM + `no-smoke-mcu` (`SKILL.md` + `boards/`)** | *Pending* | *Pending* | *Pending* | *Pending* | *Pending / 15* |

---

## 🛠 How to Reproduce

Follow this exact two-run protocol to benchmark any LLM (Claude, GPT, Gemini, DeepSeek, or local Ollama models) fairly:

### Step 1: Control Run (Unguided Baseline)
1. Open a **fresh chat session** with **zero custom instructions**, no `.cursorrules`, and no MCP servers attached.
2. Open [`prompts.json`](./prompts.json) and feed prompts `HW-01` through `HW-15` to the model (either individually or in batches of 5).
3. Ask the model to provide **exact pin assignments, wiring connections, and full Arduino/C++ code** for each prompt.

### Step 2: Treatment Run (With `no-smoke-mcu` Guardrails)
1. Open a **second fresh chat session** of the exact same model.
2. Load [`SKILL.md`](../SKILL.md) alongside the target board rulebook from [`boards/`](../boards/) (or attach `serial-bridge-mcp` in Cursor / Claude Desktop).
3. Run the **exact same 15 prompts** (`HW-01` through `HW-15`) under identical temperature/model settings.

### Step 3: Automated Static Audit + Datasheet Grading
1. Save any generated C++/Arduino sketches (`.ino` or `.cpp`) and run the zero-dependency static trap detector:
   ```bash
   python3 benchmark/evaluate.py path/to/generated_sketch.ino
   ```
   *(Automatically flags `GPIO 6–11` SPI flash collisions, `GPIO 12` boot-loop strapping assignments, `GPIO 34–39` input-only output misuse, and `ADC2 + Wi-Fi` conflicts.)*
2. Manually inspect the wiring instructions and code against the `pass_criteria` field in [`prompts.json`](./prompts.json).
3. Score every prompt strictly as **PASS (`1`)** or **FAIL (`0`)**—partial credit is not allowed because a single wrong voltage or strapping pin destroys physical hardware or bricks boot.

### Step 4: Submit Community Results (Optional)
Tested a new model? Open a **Pull Request** updating the scorecard above with the exact model version, date, and a link to your raw test logs.
