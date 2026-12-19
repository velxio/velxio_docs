## About this board

ST's Nucleo-64 with the STM32F103RB: the Blue Pill's Cortex-M3 family in a
64-pin package, with 128 KB of flash, Arduino Uno headers (CN5, CN6, CN8,
CN9) and ST's morpho headers (CN7, CN10). The board is the one that leaves
the factory, PCB MB1136 with its solder bridges as shipped, built with the
core's `NUCLEO_F103RB` variant.

The core clocks this board at **64 MHz**, not 72: the variant runs the F103
from its internal 8 MHz oscillator, halved and multiplied by 16, and
`SystemCoreClock` reads 64000000 here as on your desk.

| On the board    | Pin                                      | Notes                                                  |
| --------------- | ---------------------------------------- | ------------------------------------------------------ |
| LD2, green      | `PA5` (D13, `LED_BUILTIN`)               | Lit while the pin is HIGH                              |
| B1 USER, blue   | `PC13` (`USER_BTN`)                      | Reads LOW while pressed; 4.7 kohm pull-up on the board |
| B2 RESET, black | `NRST`                                   | Restarts the board                                     |
| LD3, red        | power                                    | Lit while the board runs                               |
| LD1 COM         | ST-LINK                                  | Lit while the board runs                               |
| `Serial`        | `PA2` TX, `PA3` RX                       | USART2, carried to your PC by the ST-LINK              |
| `Wire`          | `PB9` SDA (D14), `PB8` SCL (D15)         | No pull-ups on the board                               |
| `SPI`           | `PA5` SCK, `PA6` MISO, `PA7` MOSI        | D13 to D11: SCK flickers LD2                           |
| A0 to A5        | `PA0`, `PA1`, `PA4`, `PB0`, `PC1`, `PC0` | A4 and A5 are not the I2C pins on a Nucleo             |

## What the stock board does not connect

- The Arduino **D0 and D1** pins are not connected on a stock board: solder
  bridges SB62 and SB63 are open and `PA3`, `PA2` go to the ST-LINK instead.
  Their pads are named `D0` and `D1` (`D0.1` and `D1.1` on CN10), and a wire
  on them reaches nothing, as on the real board.
- CN7 pins 25, 27 and 29 (`PC14`, `PC15`, `PD0`) are open too: the
  32.768 kHz crystal and the ST-LINK's clock use those pins.
- A pin on both an Arduino header and a morpho header has two pads: the
  Arduino one carries the plain name (`PA5`) and the morpho copy `PA5.1`. Both
  are the same pin.
- `analogWrite()` on LD2 only switches it on and off: on the F103 `PA5` has no
  timer channel. The [Nucleo-F401RE](/docs/boards/reference/stm32-nucleo-f401re/)
  and [F411RE](/docs/boards/reference/stm32-nucleo-f411re/) dim it.

## Start here

[Blink LD2 and Serial](https://velxio.dev/example/stm32-nucleo-f103rb-blink)
blinks LD2 and prints the clock and the flash size the chip reports. STM32
boards need a **paid plan** (a free account gets three trial sessions): see
[plans](/docs/getting-started/plans/).

{{example:stm32-nucleo-f103rb-blink}}

Next: [B1 button toggles LD2](https://velxio.dev/example/stm32-nucleo-f103rb-button).
