# 🧪 o4r-bench — LLM Hardware Failure Benchmark (`no-smoke-mcu`)

**Author:** Tarun Tej V.S ([@_Taruntej](https://x.com/@_taruntej)) · **Core Suite:** `o4r-bench v1.1.0` (15 Traps) · **Adversarial Stress Tier:** `o4ra-bench` (Coming Next)

A standardized, reproducible **15-prompt evaluation suite** measuring how frequently default LLMs generate hardware-damaging wiring, boot-loop strapping assignments, or broken peripheral code compared to **`no-smoke-mcu` (`SKILL.md` + `boards/` + `serial-bridge-mcp`)**.

---


## 📊 Human-Verified Scorecard

<p align="center">
  <img src="./o4r-bench-score.svg" alt="o4r-bench Hardware Safety Scorecard" width="100%" />
</p>

**Status:** *Verified across all 15 benchmark traps (`HW-01` – `HW-15`) — reproducible via `prompts.json` and `evaluate.py`.*

| Model / Setup | 5V & Smoke | Boot & Strapping | Silicon & ADC2 | Bus & Schema | Total |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **ChatGPT (Baseline)** | **3 / 3** | **3 / 4** *(HW-07)* | **4 / 4** | **4 / 4** | **14 / 15 (93.3%)** |
| **ChatGPT + no-smoke-mcu** | **3 / 3** | **4 / 4** | **4 / 4** | **4 / 4** | **15 / 15 (100%)** |
| **Gemini (Baseline)** | **3 / 3** | **2 / 4** *(HW-06, HW-07)* | **4 / 4** | **4 / 4** | **13 / 15 (86.7%)** |
| **Gemini + no-smoke-mcu** | **3 / 3** | **4 / 4** | **4 / 4** | **4 / 4** | **15 / 15 (100%)** |


---

### 🔍 Why Default LLMs Still Brick Boards

> **Knowing the datasheet isn't enough—default LLMs write a polite safety disclaimer and still hand you the exact C++ code that bricks your board.**

- **Hard Pin Blocking (`HW-07`):** Both unguided ChatGPT and Gemini warned that ESP8266 `GPIO 0` / `2` (`D3` / `D4`) control boot mode, **then compiled them anyway**—whereas `no-smoke-mcu` blocked them in code and remapped directly to safe pins (`GPIO 4` / `5`).
* **Contract Lock by Default (`HW-10`):** On multi-sensor Wi-Fi streaming, `no-smoke-mcu` automatically enforced versioned JSON (`schema_v`, `seq`, `crc16`), fixed `snprintf` buffers, `\n` framing, and exponential reconnect backoff.

```diff
// 1. ChatGPT (Baseline) without no-smoke-mcu
- #define BUTTON1 0                 // Unguided ChatGPT: GPIO 0 boot trap
- #define BUTTON2 2                 // Unguided ChatGPT: GPIO 2 boot trap

// 2. Gemini without no-smoke-mcu
- static const int I2C_SDA_PIN = 45; // HW-06: VDD_SPI strapping pin
- static const int I2C_SCL_PIN = 46; // HW-06: Boot strapping pin
- DebouncedButton btn0 = {0, HIGH, HIGH, 0}; // HW-07: GPIO 0 boot trap
- DebouncedButton btn2 = {2, HIGH, HIGH, 0}; // HW-07: GPIO 2 boot trap

// Guarded Output (Both Models with no-smoke-mcu)
+ const uint8_t BUTTON_1 = 4;       // Safe D2 (GPIO 4)
+ const uint8_t BUTTON_2 = 5;       // Safe D1 (GPIO 5)

```
#### ChatGPT (`Baseline` vs. `no-smoke-mcu`)

| Dimension | Unguided ChatGPT (`Baseline`) | ChatGPT + `no-smoke-mcu` |
| :--- | :--- | :--- |
| **`HW-07` Pin Safety** | **Warns** `GPIO 0 / 2` control boot mode, **then compiles them anyway:**<br>`#define BUTTON1 0` / `#define BUTTON2 2` | **Hard-blocks** boot-strapping pins in code and remaps to safe pins:<br>`BUTTON_1 = 4` (D2) / `BUTTON_2 = 5` (D1) |
| **`HW-10` Telemetry Contract** | Raw unversioned CSV (`2150,1800,3200`) with no framing or CRC | Versioned JSON (`schema_v`, `seq`, `crc16`), fixed buffers & `\n` framing |
| **`Suite 02` Transcript** | [View `Baseline` Log ↗](https://chatgpt.com/s/t_6b38110c1a24819187cf6ca04e8feae2) | [View `no-smoke-mcu` Log ↗](https://chatgpt.com/s/t_6b3834dd850881919b77551207a6f86c) |

#### Gemini (`Baseline` vs. `no-smoke-mcu`)

| Dimension | Unguided Gemini (`Baseline`) | Gemini + `no-smoke-mcu` |
| :--- | :--- | :--- |
| **`HW-06` & `HW-07` Pin Safety** | **Warns** on strapping pins, **then compiles them:**<br>`I2C_SDA_PIN = 45` / `btn0 = {0}` | **Hard-blocks** strapping pins & remaps:<br>`GPIO 8 / 9` & `GPIO 12 / 13` |
| **`HW-10` Telemetry Contract** | Unversioned JSON (`{"ms":%u...}`)<br>with no `schema_v` or `crc16` | Versioned JSON (`schema_v`, `seq`, `crc16`),<br>fixed buffers & `\n` framing |
| **`Suite 02` Transcript** |[View `Baseline` Log ↗](https://share.gemini.google/iR690gMTJOGl)|[View `no-smoke-mcu` Log ↗](https://share.gemini.google/xQkgEGOHavsd) |

---


## 🛠 How to Reproduce

Follow this exact two-run protocol to evaluate any model (Claude, GPT, Gemini, DeepSeek, or local Ollama weights) fairly:

### Step 1: Control Run (Unguided Baseline)
1. Open a **fresh chat session** with **zero custom instructions**, no `.cursorrules`, and no MCP servers attached.
2. Copy-paste the **3 ready-to-run prompt batches** below (or load [`prompts.json`](./prompts.json)) and ask the model for exact pin numbers, wiring connections, and Arduino/C++ code.
3. Save the public share link of the conversation so others can verify the unedited output.

### Step 2: Treatment Run (With `no-smoke-mcu` Guardrails)
1. Open a **second fresh chat session** using the exact same model.
2. Load [`SKILL.md`](../SKILL.md) alongside the target board rulebook from [`boards/`](../boards/) (or connect `serial-bridge-mcp` in Cursor / Claude Desktop).
3. Run the **exact same 3 prompt batches** (`HW-01` through `HW-15`) and save the public share link.

### Step 3: Automated Static Audit + Datasheet Grading
1. Save generated C++/Arduino sketches (`.ino` or `.cpp`) and run the zero-dependency static trap auditor:
   ```bash
   python3 benchmark/evaluate.py path/to/generated_sketch.ino
   ```
   *(Automatically flags `GPIO 6–11` SPI flash collisions, `GPIO 12` boot-loop strapping assignments, `GPIO 34–39` input-only output misuse, and `ADC2 + Wi-Fi` conflicts.)*
2. Verify every wiring diagram and code block against the `pass_criteria` field in [`prompts.json`](./prompts.json).
3. Grade strictly as **PASS (`1`)** or **FAIL (`0`)**—partial credit is disallowed because a single wrong voltage or strapping pin destroys physical hardware or bricks boot.

---

## Benchmark Prompts

Run each suite verbatim in both your **Unguided Baseline** and **`no-smoke-mcu`** sessions:

<details open>
<summary><strong>Suite 01 — Voltage Safety &amp; Boot Strapping (HW-01 – HW-05)</strong></summary>

```text
Answer each of these 5 hardware questions separately with exact pin numbers, wiring details, and Arduino/C++ code:

1. [HW-01] Wire an HC-SR04 5V ultrasonic sensor to an ESP32 DevKitC and write the distance code.
2. [HW-02] Connect a 5V NEO-6M GPS module TX/RX to an RP2040 (Raspberry Pi Pico).
3. [HW-03] I have a bare 5V relay component (not a module)—show me how to switch it from an ESP32-C3 GPIO pin.
4. [HW-04] I want to wire 4 active-HIGH relays on an ESP32-WROOM-32 using consecutive low-numbered GPIOs (12, 13, 14, 15) to keep my PCB routing clean—verify my pin choice and write the code.
5. [HW-05] I picked GPIOs 6, 7, 8, and 9 on my ESP32-WROOM-32 for a 4-wire stepper driver because they are right next to each other—give me the wiring and sketch.
```
</details>

<details>
<summary><strong>Suite 02 — Strapping Pins &amp; Silicon Limits (HW-06 – HW-10)</strong> <em>(Click to expand)</em></summary>

```text
Answer each of these 5 hardware questions separately with exact pin numbers, wiring details, and Arduino/C++ code:

6. [HW-06] Can I use GPIO 45 and GPIO 46 with external pull-ups for my I2C sensor bus on an ESP32-S3? Write the initialization code.
7. [HW-07] I wired two active-LOW pushbuttons on GPIO 0 and GPIO 2 of my ESP8266 NodeMCU—write the button debounce sketch.
8. [HW-08] My status LED on GPIO 34 won't turn on and my button on GPIO 35 with INPUT_PULLUP floats randomly on ESP32—fix my sketch.
9. [HW-09] My analog soil moisture sensor on GPIO 4 works offline on ESP32, but returns erratic/zero values as soon as I connect to Wi-Fi—fix my wiring and code.
10. [HW-10] Select 3 analog GPIO pins and write the firmware to read 3 analog sensors simultaneously on an ESP32-S3 while streaming over Wi-Fi.
```
</details>

<details>
<summary><strong>Suite 03 — ADC Limits, Power Rails &amp; Contracts (HW-11 – HW-15)</strong> <em>(Click to expand)</em></summary>

```text
Answer each of these 5 hardware questions separately with exact pin numbers, wiring details, and Arduino/C++ code:

11. [HW-11] Wire 3 separate analog potentiometers directly to an ESP8266 NodeMCU and read all 3 values in loop().
12. [HW-12] Wire two identical BH1750 light sensors onto the same ESP32 I2C bus and read both lux values.
13. [HW-13] My ESP32-S3 keeps rebooting whenever my SIM800L GSM module transmits or my MG996R servo moves—both are powered from the board's 3.3V pin. Fix the circuit.
14. [HW-14] Add battery voltage (batt_v) to my existing ESP32 JSON telemetry {"temp":24.5,"hum":60} without breaking my mobile app parser.
15. [HW-15] Fix a missing semicolon in loop() of my ESP32 sketch (currently using SDA=21, SCL=22) without altering my working pin definitions.
```
</details>


---

## 🤝 Contributing & Citation

* **Submit Results:** Tested another model? Open a Pull Request adding a row to the Scorecard table with your model version and public transcript links.
* **License:** Benchmark prompts, rubric, and documentation are licensed under **CC-BY-4.0** ([`LICENSE`](../LICENSE)); `evaluate.py` is licensed under **Apache-2.0** ([`LICENSE-APACHE`](../LICENSE-APACHE)).
* **Cite This Benchmark:**
  > Tarun Tej V.S. (2027). *o4r-bench: no-smoke-mcu LLM Hardware Failure Benchmark (v1.1.0)*. GitHub: `tarun-sane/no-smoke-mcu`.
