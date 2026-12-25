# Raspberry Pi Pico 2 (RP2350A Cortex-M33 / RISC-V) Safety Rulebook

## 1. Locked Board & Power Sense Pins
- **`GP23`:** Onboard SMPS power-save control; do not assign as general GPIO.
- **`GP24`:** `VBUS` (`5V` USB presence) sense input; never drive as an output.
- **`GP25`:** Wired to onboard green user LED.
- **`GP29` (`ADC3`):** Internal `VSYS / 3` divider sense; never apply external voltage.

## 2. Voltage Tolerance & Erratum Traps
- **Mixed `5V` Tolerance:** `GP0`–`GP22` tolerate `5V` inputs *only while `3V3` is powered*; analog pins `GP26`–`GP28` clamp at `3.3V` and burn out at `5V`.
- **Unpowered Backfeed Guard:** Never feed `5V` into any GPIO while `3V3` is unpowered.
- **`RP2350-E9` Pull-Down Erratum:** On A2 stepping chips, internal pull-downs can latch around `~2.1V`; use external `<= 8.2kΩ` pull-downs for buttons.

## 3. Safe Peripherals & Current Budget
- **Safe `ADC` (`12-bit`, `3.3V` max):** `GP26` (`ADC0`), `GP27` (`ADC1`), `GP28` (`ADC2`).
- **Total `3V3(OUT)` & GPIO Caps:** Keep external `3V3(OUT)` load under **`300mA`**, and total GPIO current under **`50mA`** (`16mA` max per pin).
