---
title: STM32
description: Blue Pill, Black Pill, F4 Discovery and friends — ARM Cortex-M boards that run in your browser.
sidebar:
  badge: PRO
  order: 6
---

The classic hobbyist STM32 boards, emulated chip and board, in your browser:

| Board                            | MCU                  | Core           |
| -------------------------------- | -------------------- | -------------- |
| **Blue Pill**                    | STM32F103C8 (64 KB)  | Cortex-M3      |
| **Blue Pill F103CB**             | STM32F103CB (128 KB) | Cortex-M3      |
| **Black Pill**                   | STM32F411CE          | Cortex-M4      |
| **Black Pill F401**              | STM32F401CE          | Cortex-M4      |
| **STM32F4 Discovery**            | STM32F407VG          | Cortex-M4      |
| **Olimex STM32-H405**            | STM32F405RG          | Cortex-M4      |
| **Netduino Plus 2 / Netduino 2** | STM32F405 / F205     | Cortex-M4 / M3 |

**Language:** Arduino C++ (the STM32duino core).

![STM32 Blue Pill on the Velxio canvas](../../../assets/docs/boards/stm32-bluepill.png)

## Where it runs

The board runs in your browser tab, on Velxio's own STM32 engine, at the
chip's own speed: the firmware is the one a real board takes, built with the
real `stm32` Arduino core (STM32duino 3.1.0), so register-level code (`HAL_`
calls, direct peripheral access) builds and behaves as on your desk. GPIO,
interrupts, timers and PWM, `Servo`, `tone()`, the ADC, every UART, I2C,
SPI, the RTC, `EEPROM`, the watchdogs, the sleep modes and FreeRTOS work, and
so does a [3D World](/docs/worlds/overview/). STM32 boards are a paid family
with three trial sessions on a free account: see
[plans](/docs/getting-started/plans/).

Pick the exact variant you own: flash size, pinout and clock differences
between the F103C8 and F103CB, or the F401 and F411, are modeled.

## Board by board

| Board                      | LED on the board                | Button                                          | `Serial`            | `Wire` SDA / SCL |
| -------------------------- | ------------------------------- | ----------------------------------------------- | ------------------- | ---------------- |
| Blue Pill (F103C8, F103CB) | `PC13`, lit when low            | reset only                                      | `PA9` TX, `PA10` RX | `PB7` / `PB6`    |
| Black Pill (F411, F401)    | `PC13`, lit when low            | KEY on `PA0`, low when pressed (`INPUT_PULLUP`) | `PA9` TX, `PA10` RX | `PB7` / `PB6`    |
| STM32F4 Discovery          | `PD12` to `PD15`, lit when high | B1 on `PA0`, high when pressed                  | `PA2` TX, `PA3` RX  | `PB7` / `PB8`    |
| Olimex STM32-H405          | `PC12`, lit when low            | BUT on `PA0`, low when pressed                  | `PA0` TX, `PA1` RX  | `PB7` / `PB6`    |
| Netduino 2 / Plus 2        | `PA10`, lit when high           | SW1 on `PB11`, high when pressed                | `PA0` TX, `PA1` RX  | `PB7` / `PB6`    |

SPI is on `PA5` (SCK), `PA6` (MISO) and `PA7` (MOSI) on every board. Logic is
3.3 V. `analogRead()` gives 0 to 1023 until `analogReadResolution(12)`; the
analog pads are `PA0` to `PA7`, `PB0` and `PB1`, plus `PC0` to `PC5` on the
Discovery, the Olimex and the Netduinos.

## What breaks a sketch here, and on the real board too

- **Adafruit TFT libraries** (ILI9341, ST7735, ST7789): put CS and RST on a
  plain digital pad such as `PB12` and `PB10`, never on `PA0` to `PA7`, `PB0`
  or `PB1`. The library keeps those pins in an 8-bit signed number, the core
  numbers the analog pads above 127, and the library takes them for "no pin":
  CS never moves and the screen stays black. D/C can go anywhere.
- **`Keypad.h`** misses or repeats keys with the core 3.x: its rows get no
  pull-up. Add a file `hal_conf_extra.h` to the project with
  `#define INPUT_PULLUP INPUT_PULLUP`.
- **`pulseIn()`** returns 0 on pins 8 to 15 of a port (`PB8`...`PB15`) with the
  core 3.x. Use `PB1` or `PA0` for an HC-SR04's ECHO.
- **`printf`** has no floats: print them with `Serial.print(x, 2)`.
- **FastLED** does not work on these boards: use **Adafruit NeoPixel**.
- **A byte buffer read as a `uint64_t`, a `double` or a struct at an odd
  address** stops the board in `HardFault_Handler`, here as on the chip: copy
  the bytes out with `memcpy` first.
- On the **Olimex STM32-H405** the button shares `PA0` with `Serial`'s TX: a
  sketch that prints cannot read it. `LED_BUILTIN` does not exist on the Olimex
  or the Netduinos: use the pin name.

## What the simulator does not have

- **USB**: `Serial` over USB CDC, `Keyboard` and `Mouse`. `Serial` is on a
  UART, as in the table above.
- The chip as an **I2C or SPI slave** of another board: link two boards by UART.
- The Discovery's own accelerometer, audio DAC and microphone.
- The multi-ADC modes, and the RTC's tamper and time-stamp inputs.

## Board art and pinouts

Each board's canvas art and full pin map, generated from the simulator:

[Blue Pill F103C8](/docs/boards/reference/stm32-bluepill/) ·
[Blue Pill F103CB](/docs/boards/reference/stm32-bluepill-f103cb/) ·
[Black Pill F411CE](/docs/boards/reference/stm32-blackpill/) ·
[Black Pill F401CE](/docs/boards/reference/stm32-blackpill-f401/) ·
[F4 Discovery](/docs/boards/reference/stm32-f4-discovery/) ·
[Olimex H405](/docs/boards/reference/stm32-olimex-h405/) ·
[Netduino Plus 2](/docs/boards/reference/stm32-netduino-plus2/) ·
[Netduino 2](/docs/boards/reference/stm32-netduino2/)
