# Teensy 4.0 / 4.1 (`NXP i.MX RT1062` 600MHz ARM Cortex-M7) Safety Rulebook

## 1. Strict 3.3V Logic — ZERO 5V Tolerance (Even on Digital Pins!)
- **CRITICAL WARNING:** Unlike older Teensy 3.2/3.5 boards, **Teensy 4.0 and 4.1 are NOT 5V-tolerant on ANY pin**. Applying `5V` to any digital or analog pin instantly destroys the `i.MX RT1062` processor.
- **Per-Pin Current Limit:** `4mA`–`10mA` recommended (`3.3V` output); `250mA` max total on the `3.3V` regulator pin.

## 2. Reserved & Special Pins
- **`Pin 13` (Onboard LED):** Shares `SPI0 SCK`—avoid using `Pin 13` as a high-impedance analog/pull-down input.
- **`USB Host` (`5V` VBUS):** Teensy 4.1 `USB Host` port outputs `5V` directly from `VUSB`—never short to `3.3V` pins.
- **`On/Off` & `Program` Pins:** Pulling `Program` `LOW` halts execution and enters bootloader mode.

## 3. High-Speed Peripherals (`600MHz` Bus Rules)
- **Hardware I2C (`Wire`):** `Pin 18` (`SDA0`) / `Pin 19` (`SCL0`) — external `2.2kΩ`–`4.7kΩ` pull-ups to `3.3V` required.
- **Hardware CAN-FD (`CAN1` / `CAN2` / `CAN3`):** `Pin 22` (`TX1`) / `Pin 23` (`RX1`) — must use a `3.3V` CAN transceiver (`SN65HVD230` or `TCAN334`).
