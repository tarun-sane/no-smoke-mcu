# ESP32-P4 (`400MHz` Dual RISC-V High-Performance MCU) Silicon Safety Rulebook

## 1. Voltage & Current Hard Limits (`3.3V` Strict — Zero 5V Tolerance!)
- **3.3V GPIO Output (`HIGH = 3.3V`):** Connecting `5V` UART, ultrasonic `ECHO`, or `5V` sensors directly to any ESP32-P4 GPIO permanently destroys the chip—always use bidirectional level shifters or `1kΩ / 2kΩ` dividers.
- **Per-Pin Current Limit:** `20mA` recommended (`40mA` absolute max); keep total package current under `200mA`.
- **HP LDO & External Power Rails:** Ensure `VDD_HP` and `VDD_IO` decoupling capacitors (`10uF + 100nF`) sit close to the module to prevent brownout resets during MIPI/USB bursts.

## 2. Reserved, Strapping & Special Pins
- **No Built-In Wi-Fi or Bluetooth Radio:** ESP32-P4 has **zero on-chip RF**—never generate standalone `WiFi.h` / `BLEDevice.h` code unless wired to an external `ESP32-C6` co-processor via `esp_hosted` (`SDIO`).
- **Strapping Pins (`GPIO 34, 35, 36, 37, 38`):** Control boot mode, flash voltage, and JTAG selection—never attach external pull-ups/pull-downs that override boot states.
- **High-Speed PHY Pins (`MIPI-CSI`, `MIPI-DSI`, `USB 2.0 OTG HS`):** Dedicated differential lanes cannot be reassigned as standard GPIOs.

## 3. Memory & Cache Coherency Guards (`768KB HP SRAM` + `PSRAM`)
- **PSRAM DMA Cache Alignment:** Buffers allocated in external PSRAM (`heap_caps_malloc(..., MALLOC_CAP_SPIRAM)`) must be `64-byte` cache-line aligned and synced via `esp_cache_msync()` before `DMA2D` / `MIPI-DSI` transfers.
- **Keep ISRs in Internal HP SRAM:** Mark time-critical interrupt handlers with `IRAM_ATTR` so flash/PSRAM cache misses never stall real-time control loops.

