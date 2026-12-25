# STM32F411 (Black Pill ARM Cortex-M4F) Safety Rulebook

## 1. Locked Debug, USB & Oscillator Pins
- **`PA13` & `PA14`:** `SWDIO` / `SWCLK` debug interface. Reassigning locks out ST-Link flashing until hardware `NRST` recovery.
- **`PA11` & `PA12`:** Native USB OTG FS (`D-` / `D+`). Keep free if using USB CDC serial or DFU bootloader.
- **`PC14` & `PC15`:** Wired to onboard `32.768kHz` LSE crystal—do not assign as general GPIO.
- **`PH0` & `PH1`:** Wired to `25MHz` HSE main crystal—never assign.

## 2. Boot Strapping & Voltage Limits
- **`BOOT0` Pin:** Must be pulled `LOW` (`10kΩ` to `GND`) at reset to boot user Flash (`HIGH` enters USB DFU bootloader).
- **Mixed `FT` vs. `TTa` Tolerance:** Most digital pins are `5V`-tolerant (`FT`), but `PA0`–`PA7`, `PB0`, `PB1` (ADC channels) are strictly **`3.3V` max** (`TTa`).
- **Unpowered Backfeed Guard:** `5V` tolerance on `FT` pins applies *only* when `3.3V` `VDD` is powered.

## 3. Safe Peripherals & Current Budget
- **Onboard LED & User Key:** `PC13` is active-LOW user LED (`3mA` sink limit—avoid heavy loads); `PA0` is active-LOW `KEY` button.
- **Safe `ADC1` (`12-bit`, `3.3V` max):** `PA0` through `PA7`, `PB0`, `PB1`.
- **Max GPIO Current:** `25mA` max per pin / **`120mA` total** across all `VDD`/`VSS` pairs.
