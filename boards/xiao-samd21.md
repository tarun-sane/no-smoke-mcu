# Seeed XIAO SAMD21 (Cortex-M0+ 3.3V) Safety Rulebook

## 1. Locked Debug & Shared Interrupt Pins
- **`SWDIO` & `SWCLK` (Back Pads):** Serial Wire Debug pads; keep clean for bootloader recovery [1.4.3].
- **Shared Interrupt Trap (`D5` & `D7`):** `D5` (`PA9`) and `D7` (`PB09`) share an external interrupt line and cannot trigger interrupts simultaneously [1.4.1, 1.4.3].
- **Active-LOW User LED (`D13`):** Built-in yellow LED turns `ON` when driven `LOW` [1.4.1].

## 2. Voltage & Current Budgets
- **Zero `5V` Tolerance:** All `11` I/O pins are strictly **`3.3V` max**; feeding `5V` signals destroys the `SAMD21G18` [1.4.4].
- **Low Default Pin Drive:** Pins default to **`2mA` source / `2.5mA` sink** (`7mA` source / `10mA` sink max in strong drive mode) [1.4.2].
- **`3V3` Regulator Cap:** Onboard `XC6206` LDO is capped at **`200mA` max** [1.4.2, 1.4.5].

## 3. Safe Peripherals
- **True `10-bit` DAC Output:** `A0` (`D0` / `PA2`) provides true analog voltage output (`0V`–`3.3V`) [1.4.3, 1.4.4].
- **Hardware Buses:** `I2C` on `D4`/`D5` (`SDA`/`SCL`), `UART` on `D6`/`D7` (`TX`/`RX`), `SPI` on `D8`/`D9`/`D10` (`SCK`/`MISO`/`MOSI`) [1.4.3].
