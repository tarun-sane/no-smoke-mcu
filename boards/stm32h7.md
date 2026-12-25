# STM32H7 (STM32H743 / H753 ARM Cortex-M7) Safety Rulebook

## 1. Locked Debug & Oscillator Pins
- **`PA13` & `PA14`:** `SWDIO` / `SWCLK` debug interface [1.3.6]. Reassigning locks out ST-Link flashing until hardware `NRST` recovery.
- **`PC14` & `PC15`:** Connected to `32.768kHz` LSE crystal on Nucleo/dev boards—do not assign as general GPIO.
- **`PH0` & `PH1`:** Connected to HSE main crystal/clock bypass—never assign.

## 2. Boot Strapping & Voltage Limits
- **`BOOT0` Pin:** Must be pulled `LOW` at reset to boot user Flash (`HIGH` enters system bootloader via USB DFU/UART/CAN) [1.3.2].
- **Mixed `FT` vs. `TTa` Tolerance:** `5V` tolerance applies *only* to pins marked `FT` in the datasheet pinout table. Analog pins (`TTa`) clamp at `VDD + 0.3V` (`3.6V` max) [1.3.2]—`5V` destroys the GPIO bank.
- **Unpowered `5V` Backfeed:** `FT` pins tolerate `5V` *only* when `3.3V` `VDD` is powered [1.3.2]. Never drive `FT` pins in push-pull mode against a `5V` rail; use **Open-Drain** mode.

## 3. Safe Peripherals & Current Budget
- **Supply Voltage (`VDD`):** `1.71V`–`3.6V` nominal (`3.3V` on standard dev boards) [1.3.2].
- **ADC Inputs (`16-bit`, `3.3V` max):** Strictly `0V` to `VDDA` (`3.3V`) [1.3.2, 1.3.4].
- **Max GPIO Current:** `20mA` max per pin (`8mA` recommended for full logic level margin).
