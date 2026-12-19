## About this board

ST's Nucleo-64 with the STM32F401RE: a Cortex-M4 with FPU at 84 MHz, 512 KB
of flash and 96 KB of RAM, with Arduino Uno headers (CN5, CN6, CN8, CN9) and
ST's morpho headers (CN7, CN10). The board is the one that leaves the
factory, PCB MB1136 with its solder bridges as shipped, built with the
core's `NUCLEO_F401RE` variant (84 MHz from the internal oscillator).

| On the board    | Pin                                      | Notes                                                  |
| --------------- | ---------------------------------------- | ------------------------------------------------------ |
| LD2, green      | `PA5` (D13, `LED_BUILTIN`)               | Lit while HIGH; PWM on TIM2 channel 1                  |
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
- CN7 pins 25, 27 and 29 (`PC14`, `PC15`, `PH0`) are open too: the
  32.768 kHz crystal and the ST-LINK's clock use those pins.
- A pin on both an Arduino header and a morpho header has two pads: the
  Arduino one carries the plain name (`PA5`) and the morpho copy `PA5.1`. Both
  are the same pin.

## Start here

[Blink LD2 and Serial](https://velxio.dev/example/stm32-nucleo-f401re-blink)
blinks LD2 and prints the clock and the flash size the chip reports. STM32
boards need a **paid plan** (a free account gets three trial sessions): see
[plans](/docs/getting-started/plans/).

{{example:stm32-nucleo-f401re-blink}}

Next:

- [Count B1 presses with an interrupt](https://velxio.dev/example/stm32-nucleo-f401re-button-interrupt):
  `attachInterrupt()` on `USER_BTN`.
- [SSD1306 OLED on the Arduino I2C pins](https://velxio.dev/example/stm32-nucleo-f401re-oled):
  a 4-pin OLED on D14 and D15.
