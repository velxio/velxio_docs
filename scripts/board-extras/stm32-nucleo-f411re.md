## About this board

ST's Nucleo-64 with the STM32F411RE: a Cortex-M4 with FPU at 100 MHz, 512 KB
of flash and 128 KB of RAM, the [Black Pill](/docs/boards/reference/stm32-blackpill/)'s
chip in a 64-pin package. It has Arduino Uno headers (CN5, CN6, CN8, CN9)
and ST's morpho headers (CN7, CN10), and the board is the one that leaves the
factory, PCB MB1136 with its solder bridges as shipped.

The core's `NUCLEO_F411RE` variant clocks it from the ST-LINK's 8 MHz clock
output, fed into the chip's oscillator input (HSE bypass), and so does the
simulator: the PLL takes it to 100 MHz.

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

[Blink LD2 and Serial](https://velxio.dev/example/stm32-nucleo-f411re-blink)
blinks LD2 and prints the clock and the flash size the chip reports. STM32
boards need a **paid plan** (a free account gets three trial sessions): see
[plans](/docs/getting-started/plans/).

{{example:stm32-nucleo-f411re-blink}}

Next:

- [Breathing LD2 with PWM](https://velxio.dev/example/stm32-nucleo-f411re-breathe):
  `analogWrite()` on TIM2 channel 1.
- [Potentiometer dims LD2](https://velxio.dev/example/stm32-nucleo-f411re-pot-dimmer):
  a potentiometer on A0.
