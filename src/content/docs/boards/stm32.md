---
title: STM32
description: "Blue Pill, Black Pill, Nucleo, F4 Discovery and friends: ARM Cortex-M boards that run in your browser."
sidebar:
  badge: PRO
  order: 6
---

The classic STM32 boards, emulated chip and board, in your browser:

| Board                            | MCU                              | Core           |
| -------------------------------- | -------------------------------- | -------------- |
| **Blue Pill**                    | STM32F103C8 (64 KB)              | Cortex-M3      |
| **Blue Pill F103CB**             | STM32F103CB (128 KB)             | Cortex-M3      |
| **Black Pill**                   | STM32F411CE                      | Cortex-M4      |
| **Black Pill F401**              | STM32F401CE                      | Cortex-M4      |
| **STM32F4 Discovery**            | STM32F407VG                      | Cortex-M4      |
| **Olimex STM32-H405**            | STM32F405RG                      | Cortex-M4      |
| **Netduino Plus 2 / Netduino 2** | STM32F405 / F205                 | Cortex-M4 / M3 |
| **Nucleo-F103RB**                | STM32F103RB (128 KB)             | Cortex-M3      |
| **Nucleo-F401RE**                | STM32F401RE                      | Cortex-M4      |
| **Nucleo-F411RE**                | STM32F411RE                      | Cortex-M4      |
| **Black F407VE / F407VG**        | STM32F407VE (512 KB) / VG (1 MB) | Cortex-M4      |
| **Maple Mini**                   | STM32F103CB (128 KB)             | Cortex-M3      |
| **Black Pill F103C8**            | STM32F103C8 (64 KB)              | Cortex-M3      |
| **Adafruit Feather STM32F405**   | STM32F405RG                      | Cortex-M4      |

**Language:** Arduino C++ (the STM32duino core).

![STM32 Blue Pill on the Velxio canvas](../../../assets/docs/boards/stm32-bluepill.png)

## Where it runs

The board runs in your browser tab, on Velxio's own STM32 engine, at the
chip's own speed: the firmware is the one a real board takes, built with the
real `stm32` Arduino core (STM32duino 3.1.0), so register-level code (`HAL_`
calls, direct peripheral access) builds and behaves as on your desk. GPIO,
interrupts, timers and PWM, `Servo`, `tone()`, the ADC, the DAC, every UART (with RTS and
CTS, LIN breaks and the synchronous clock), I2C with SMBus, SPI, I2S, CAN, the
USB port, the RTC, `EEPROM`, the watchdogs, the sleep modes, the memory protection
unit and FreeRTOS work, and so does a [3D World](/docs/worlds/overview/). STM32
boards are a paid family with three trial sessions on a free account: see
[plans](/docs/getting-started/plans/).

An STM32 also talks to other boards, of any kind, over UART, I2C and SPI, and
it can be the slave: `Wire.begin(8)`, or `SPI.setSSEL(PA4)` and
`SPI.begin(SPI_PERIPHERAL)`. See
[Boards that talk to each other](/docs/circuit-editor/boards-together/).

Pick the exact variant you own: flash size, pinout and clock differences
between the F103C8 and F103CB, the F401 and F411, or the F407VE and F407VG,
are modeled. The Nucleos are drawn as they leave the factory, solder bridges
included, and the Nucleo-F103RB runs at the 64 MHz the core sets up for it,
not 72.

## Board by board

| Board                         | LED on the board                                     | Button                                                                                                              | `Serial`                                  | `Wire` SDA / SCL          |
| ----------------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- | ------------------------- |
| Blue Pill (F103C8, F103CB)    | `PC13`, lit when low                                 | reset only                                                                                                          | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Black Pill (F411, F401)       | `PC13`, lit when low                                 | KEY on `PA0`, low when pressed (`INPUT_PULLUP`)                                                                     | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| STM32F4 Discovery             | `PD12` to `PD15`, lit when high                      | B1 on `PA0`, high when pressed                                                                                      | `PA2` TX, `PA3` RX                        | `PB7` / `PB8`             |
| Olimex STM32-H405             | `PC12`, lit when low                                 | BUT on `PA0`, low when pressed                                                                                      | `PA0` TX, `PA1` RX                        | `PB7` / `PB6`             |
| Netduino 2 / Plus 2           | `PA10`, lit when high                                | SW1 on `PB11`, high when pressed                                                                                    | `PA0` TX, `PA1` RX                        | `PB7` / `PB6`             |
| Nucleo-F103RB, F401RE, F411RE | LD2 `PA5` (D13), lit when high                       | B1 on `PC13`, low when pressed (pull-up on the board)                                                               | `PA2` TX, `PA3` RX, to the ST-LINK        | `PB9` / `PB8` (D14 / D15) |
| Black F407VE / F407VG         | `LED_D2` `PA6` and `LED_D3` `PA7`, lit when low      | K0 on `PE4` and K1 on `PE3`, low when pressed (`INPUT_PULLUP`); K_UP on `PA0`, high when pressed (`INPUT_PULLDOWN`) | `PA9` TX, `PA10` RX                       | `PB9` / `PB8`             |
| Maple Mini                    | `PB1` (pin 33), lit when high                        | BUT on `PB8` (pin 32), high when pressed                                                                            | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Black Pill F103C8             | `PB12`, lit when low                                 | reset only                                                                                                          | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Feather STM32F405             | red `PC1` (13), lit when high; NeoPixel on `PC0` (8) | reset only                                                                                                          | `PB10` TX, `PB11` RX (the TX and RX pads) | `PB7` / `PB6`             |

SPI is on `PA5` (SCK), `PA6` (MISO) and `PA7` (MOSI), except on the black
F407 (`PB3`, `PB4`, `PB5`, the NRF24L01 socket's) and the Feather (SPI2 on
`PB13`, `PB14`, `PB15`, its SCK, MI and MO pads). On a Nucleo those three are
D13 to D11, and SCK flickers LD2. Logic is 3.3 V, and 3.0 V on the Discovery,
where a diode follows the regulator: its HIGH pins, its `3V3` pads and the full
scale of its `analogRead()`. `analogRead()` gives 0 to 1023
until `analogReadResolution(12)`. The analog pads are `PA0` to `PA7`, `PB0` and
`PB1` on the pills; the same and `PC0` to `PC5` on the Nucleos, the Discovery, the
black F407, the Olimex and the Netduinos; `PA0` to `PA7` and `PB0` on the Maple
Mini (`PB1` is its LED); and on the Feather only A0 to A5 (`PA4` to `PA7`, `PC4`,
`PC5`), the only pads its core maps to the ADC. A0 to A5 are `PA0`, `PA1`, `PA4`,
`PB0`, `PC1`, `PC0` on a Nucleo.

## Analog outputs

The boards with an F405, an F407 or an F205 have a DAC on `PA4` and `PA5` (A0
and A1 of the Feather). `analogWrite()` there puts a steady voltage on the pin,
not a PWM: 0 to 255 is 0 V to 3.3 V (3.0 V on the Discovery), and so is 0 to
4095 after `analogWriteResolution(12)`. An analog input on the wire, of this
board or another, reads that voltage, and so do a custom chip and the
[oscilloscope](/docs/instruments/oscilloscope/).

The output is made for a load of 5 kohm or more: give an LED another pin, or put
a transistor or an op-amp behind the DAC. Straight on the DAC, a red LED stays
dark below about 1.7 V and is dim above it, here as on the bench.

## What the board itself puts on its pins

- **The reset pad** (`NRST`, `RST` or `R` on the silkscreen) works: the chip
  stays in reset while the circuit holds it LOW, with none of its pins driven,
  and the sketch starts over when it is let go. It has its own pull-up, so a
  reset button between it and `GND` needs no resistor.
- **The resistors soldered on the board** are part of the circuit: 10 kohm from
  `PA12` to 3.3 V on the Blue Pills, 4.7 kohm on `PB6` and `PB9` of the Discovery,
  10 kohm on `PB6` and `PB7` of the Feather, whose I2C needs no more.
- **The Discovery's accelerometer**, a LIS3DSH, answers on `SPI` (`PA5`, `PA6`,
  `PA7`) with CS on `PE3`, INT1 on `PE0` and INT2 on `PE1`. Press **Sensors**
  under the board and drag the Tilt pad to tilt it. X points to the left
  edge of the board and Y to the bottom one; lying flat, Z reads 1 g. A new
  sample is signalled on INT1. Its FIFO and its state machines are not there, so
  INT2 never moves. Keep `PE3` HIGH while another part uses `SPI`.
- **The microSD slot** of the black F407 and the Feather has a card in it, on
  the chip's SDIO: clock on `PC12`, command on `PD2`, data on `PC8` to `PC11`.
  There is nothing to place or to wire. Install the library **STM32duino
  STM32SD**, which brings FatFs, and call `SD.begin()` with no pin; the `SD`
  library is for a microSD module on `SPI`. The card has the data files of the
  project on it. The **SD card files** button under the board adds your own and
  lists what the sketch wrote. Example:
  [Log to the microSD card](https://velxio.dev/example/stm32-black-f407ve-microsd).

## The USB port

On every board here but the Nucleos, the USB socket is the chip's own, and Velxio has
a computer at the other end of the cable. It opens the serial port of the board, and
it hears the board as a keyboard and a mouse. What a sketch has there is set in the
menu **USB support** of the Arduino IDE. In Velxio, right-click the board and open
**Board Options**:

| Board Options             | USB support in the Arduino IDE           | What the sketch has                                                               |
| ------------------------- | ---------------------------------------- | --------------------------------------------------------------------------------- |
| What the sketch uses      |                                          | `Keyboard.h` and `Mouse.h`, or `SerialUSB`, if it uses them. `Serial` is the UART |
| None                      | None                                     | Nothing on the USB. `Serial` is the UART                                          |
| Serial port, as Serial    | CDC (generic 'Serial' supersede U(S)ART) | `Serial` over the USB                                                             |
| Serial port, as SerialUSB | CDC (no generic 'Serial')                | `SerialUSB` over the USB. `Serial` is the UART                                    |
| Keyboard and mouse        | HID (keyboard and mouse)                 | `Keyboard.h` and `Mouse.h`. `Serial` is the UART                                  |

A board starts with the first one, and the build log says what it took.

- **The Serial Monitor** is the terminal of the USB port from the first text that the
  sketch prints there, in both directions.
- **What the sketch prints first is lost**, as on the real board. The computer takes
  about 0.15 s from the start of `setup()` to open the port, and a real one often
  takes longer. `while (!Serial);` waits for it, or `while (!SerialUSB);`.
- **A keyboard or a mouse** has no window to type into here. The Serial Monitor tells
  what the board does: `USB keyboard: Hello`, `USB mouse: moved by 20, 10`.
- **`Keyboard.println()`** types the text and no Enter with this core: write
  `Keyboard.write(KEY_RETURN)` after `Keyboard.print()`.
- **`Mouse`** needs 10 ms between two calls. The computer takes a movement every 8 ms,
  and the core drops one that comes while another waits.

On a **Nucleo** the socket is the one of the ST-LINK, which passes on `Serial`. The
chip's own USB has no connector there.

## Sound over I2S

The F2 and F4 boards send sound to a **MAX98357A** or a **PCM5102A** over I2S2 or
I2S3 (the F411 has five I2S). The Arduino core has no library for it, but ST's HAL
is compiled in: call `HAL_I2S_Init()` and `HAL_I2S_Transmit_DMA()`. Example:
[A tune on a Black Pill and an amplifier](https://velxio.dev/example/stm32-blackpill-i2s-amplifier).

The **Discovery** has a DAC of its own behind the audio jack, a CS43L22. Its sound
comes from I2S3 (MCK `PC7`, CK `PC10`, WS `PA4`, SD `PC12`), and the sketch sets it
up over I2C at address 0x4A (SCL `PB6`, SDA `PB9`). `PD4` is its reset: LOW, until
the sketch drives it HIGH. What the jack plays comes out of your computer's sound.
A DAC that is held in reset, has no master clock, is powered down or has its
headphone outputs off is silent, and the serial monitor says which. Boards up to
MB997-E01 have the CS43L22; the newer MB997-G01 has a WM8904 at 0x1A, which this
example does not set up. Example:
[A tune through the audio jack](https://velxio.dev/example/stm32-f4-discovery-audio).

## What breaks a sketch here, and on the real board too

- **Adafruit TFT libraries** (ILI9341, ST7735, ST7789): put CS and RST on a pin
  the core numbers as a digital pin, such as `PB12` and `PB10` (11 and 12, `PC3`
  and `PC2`, on the Feather), never on one it numbers as an analog pin. The
  library keeps CS and RST in an 8-bit signed number, which holds up to 127, the
  core numbers its analog pins from 192 up, and the library takes them for "no
  pin": CS never moves and the screen stays black. D/C can go anywhere. The pins
  numbered as analog are `PA0` to `PA7`, `PB0` and `PB1` on the pills, `PA0` to
  `PA7` and `PB0` on the Maple Mini, A0 to A5 (`PA4` to `PA7`, `PC4`, `PC5`) on
  the Feather, and `PA0` to `PA7`, `PB0`, `PB1` and `PC0` to `PC5` on the other
  boards (the Nucleo-F103RB numbers `PA2` and `PA3` as digital pins 1 and 0).
- **`Keypad.h`** misses or repeats keys with the core 3.x: its rows get no
  pull-up. Add a file `hal_conf_extra.h` to the project with
  `#define INPUT_PULLUP INPUT_PULLUP`.
- **`pulseIn()`** returns 0 on pins 8 to 15 of a port (`PB8`...`PB15`) with the
  core 3.x. Use a pin 0 to 7 of a port, such as `PB1` or `PA0`, for an
  HC-SR04's ECHO.
- **`printf`** has no floats: print them with `Serial.print(x, 2)`.
- **FastLED** does not work on these boards: use **Adafruit NeoPixel**.
- **An I2C line on `GND`** keeps the bus busy, and `Wire.endTransmission()`
  returns 4 until it is let go. Look for a wire on the wrong pin.
- **`Wire` and an SPI on `PB3`, `PB4`, `PB5`** do not work together on an
  STM32F103 (the Blue Pills, the Black Pill F103C8, the Maple Mini and the
  Nucleo-F103RB). While I2C1 is on, its alert signal has `PB5`: the SPI sends
  nothing but ones, and a PWM on `PB5` stays HIGH. ST says so in the chip's errata
  sheet (ES096, 2.3.7), and the serial monitor in a line that begins with
  `[Velxio]`. Leave the SPI on `PA5`, `PA6`, `PA7`, or put `Wire` on I2C2 with
  `Wire.setSDA(PB11)` and `Wire.setSCL(PB10)` ahead of `Wire.begin()`.
- **A variable that is never set** has any value. The memory of a chip that has
  just been switched on holds noise, here too, and another noise at each Run: a
  local variable or a `malloc()` that the sketch reads before it writes gives
  something else each time. Global variables start at 0.
- **A write to the microSD slot** of the black F407 or the Feather may fail now
  and then, one block of 512 bytes out of thousands. STM32SD hands the chip a
  block word by word, and when the core's 1 ms interrupt falls on its first words
  the chip has nothing to send in time and drops the block. `print()` and
  `write()` then return less than they were given, and 0 from there on, until the
  file is opened again: look at what they return, as the example above does.
- **A byte buffer read as a `uint64_t`, a `double` or a struct at an odd
  address** stops the board in `HardFault_Handler`, here as on the chip: copy
  the bytes out with `memcpy` first.
- On the **Olimex STM32-H405** the button shares `PA0` with `Serial`'s TX: a
  sketch that prints cannot read it. `LED_BUILTIN` does not exist on the Olimex
  or the Netduinos: use the pin name.
- On a **Nucleo** the Arduino D0 and D1 pins are not connected as the board
  ships (solder bridges SB62 and SB63 open): `Serial` goes to the ST-LINK, and
  a wire on `D0` or `D1` reaches nothing. Its A4 and A5 are `PC1` and `PC0`,
  not I2C. On the **Nucleo-F103RB** `analogWrite()` on LD2 only switches it:
  `PA5` has no timer there; the F401RE and F411RE dim it.
- On the **black F407**, `D2` and `D3` are the core's names for Arduino pins 2
  and 3, so `const int D2 = PA6;` does not compile: the LEDs are `LED_D2` and
  `LED_D3`, and they light on LOW.
- On the **Black Pill F103C8** the LED is `PB12`, not `PC13`: a Blue Pill
  sketch that blinks `PC13` leaves it dark, as on the real board.
- On the **Feather STM32F405**, `Serial` prints on the TX and RX pads. For the
  USB-C port, choose it in **Board Options**.
- The **Maple Mini** has no 32.768 kHz crystal: an RTC set to run from the
  LSE never starts.

## What the simulator does not have

- **A USB device of another kind** than a serial port, a keyboard or a mouse. The
  computer sets it up as it does any other, and then nothing talks to it.
- **Ethernet, FSMC and the camera interface**.
- The Discovery's microphone, the SPI flash chips of the black F407 and the
  Feather, and the microSD slot of the Netduino Plus 2. A microSD module on `SPI`
  works on every board.
- The smartcard and IrDA modes of the UARTs.
- A supply or a crystal that fails: the voltage detector (PVD) reads the board's
  supply, which never moves, and the clock security system has nothing to report.

## Board art and pinouts

Each board's canvas art and full pin map, generated from the simulator:

[Blue Pill F103C8](/docs/boards/reference/stm32-bluepill/) ·
[Blue Pill F103CB](/docs/boards/reference/stm32-bluepill-f103cb/) ·
[Black Pill F411CE](/docs/boards/reference/stm32-blackpill/) ·
[Black Pill F401CE](/docs/boards/reference/stm32-blackpill-f401/) ·
[F4 Discovery](/docs/boards/reference/stm32-f4-discovery/) ·
[Olimex H405](/docs/boards/reference/stm32-olimex-h405/) ·
[Netduino Plus 2](/docs/boards/reference/stm32-netduino-plus2/) ·
[Netduino 2](/docs/boards/reference/stm32-netduino2/) ·
[Nucleo-F103RB](/docs/boards/reference/stm32-nucleo-f103rb/) ·
[Nucleo-F401RE](/docs/boards/reference/stm32-nucleo-f401re/) ·
[Nucleo-F411RE](/docs/boards/reference/stm32-nucleo-f411re/) ·
[Black F407VE](/docs/boards/reference/stm32-black-f407ve/) ·
[Black F407VG](/docs/boards/reference/stm32-black-f407vg/) ·
[Maple Mini](/docs/boards/reference/stm32-maple-mini/) ·
[Black Pill F103C8](/docs/boards/reference/stm32-blackpill-f103c8/) ·
[Feather STM32F405](/docs/boards/reference/stm32-feather-f405/)
