# Arduino Nano Every (ATmega4809 5.0V AVR) Safety Rulebook

## 1. Locked UART, I2C & SPI Bus Pins
- **`D0` (`RX1`) & `D1` (`TX1`):** Connected to hardware `Serial1` (USB serial runs separately through the onboard `ATSAMD11D14A` bridge) [1.4.2].
- **`A4` (`SDA`) & `A5` (`SCL`):** `5.0V` I2C bus—never wire directly to `3.3V` sensors without a bidirectional level shifter.
- **`D11` (`MOSI`), `D12` (`MISO`), `D13` (`SCK`):** `5.0V` SPI bus (`D13` also drives the onboard `LED_BUILTIN`).

## 2. Voltage & Current Budgets
- **`5.0V -> 3.3V` Burnout Guard:** All GPIO and analog pins operate at **`5.0V` logic** (`5.5V` absolute max) [1.4.2, 1.4.4]. Connecting `5V` outputs to `3.3V` peripherals destroys them.
- **Per-Pin & Chip Current Caps:** `20mA` recommended per pin (`40mA` absolute max) / **`100mA` max per port group** / `200mA` total chip limit [1.4.1, 1.4.2, 1.4.4].
- **`3V3` Output Pin (`AP2112K-3.3`):** Rated up to `550mA` peak, with **`200mA` recommended max** for user `3.3V` peripherals [1.4.2].

## 3. Safe Peripherals & Pin Differences
- **External Interrupts:** Unlike the classic Nano (`D2`/`D3` only), **all digital pins (`D0`–`D13`, `A0`–`A7`)** support `attachInterrupt()` [1.4.4].
- **PWM Outputs (`5` pins only):** Only **`D3`, `D5`, `D6`, `D9`, `D10`** support hardware `analogWrite()` (`D11` does *not* have PWM on Nano Every) [1.4.4].
- **Analog Inputs (`10-bit`, `5.0V` max):** `A0` through `A7` (`A6` and `A7` are analog-only inputs).
