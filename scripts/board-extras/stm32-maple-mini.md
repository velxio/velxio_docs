## About this board

LeafLabs' Maple Mini, one of the first Arduino-style STM32 boards, as its
clones are sold today: an STM32F103CB (Cortex-M3) at 72 MHz from an 8 MHz
crystal, with 128 KB of flash and 20 KB of RAM, on two rows of 20 pins. The
chip sits on the bottom of the board. Velxio builds it with the core's
`MAPLEMINI_F103CB` variant, which numbers the pins as the silkscreen does: 0
to 32 on the headers, where 32 is BUT's pin (`PB8`, the pad marked `but`),
and 33 for the LED.

| On the board | Pin                                           | Notes                                                        |
| ------------ | --------------------------------------------- | ------------------------------------------------------------ |
| LED, blue    | `PB1` (pin 33, `LED_BUILTIN`)                 | Lit while HIGH                                               |
| BUT          | `PB8` (pin 32)                                | Reads HIGH while pressed: 1 kohm to 3.3 V, 10 kohm pull-down |
| RESET        | `NRST`                                        | Restarts the board                                           |
| `Serial`     | `PA9` TX (pin 26), `PA10` RX (pin 25)         | USART1                                                       |
| `Wire`       | `PB7` SDA (pin 15), `PB6` SCL (pin 16)        |                                                              |
| `SPI`        | `PA5` SCK (6), `PA6` MISO (5), `PA7` MOSI (4) | `PA4` (7) is the SS                                          |

## What breaks a sketch on this board

- There is **no 32.768 kHz crystal**: `PC14` and `PC15` are header pins, and
  an RTC set to run from the LSE never starts, here as on the board.
- BUT shares its net with the chip's BOOT0, and the core's `USER_BTN` names
  no pin on this board: read `PB8` (or pin 32) yourself.
- `PB9` drives the USB disconnect transistor and is on no pad. The USB port
  works ([Board Options](/docs/boards/stm32/#the-usb-port)), and a sketch needs
  neither it nor the Maple bootloader to run here.

## Start here

[Blink the LED and Serial](https://velxio.dev/example/stm32-maple-mini-blink)
blinks the blue LED and prints the clock and the flash size the chip reports.
STM32 boards need a **paid plan** (a free account gets three trial sessions):
see [plans](/docs/getting-started/plans/).

{{example:stm32-maple-mini-blink}}

Next:

- [BUT button toggles the LED](https://velxio.dev/example/stm32-maple-mini-button).
- [Servo follows a potentiometer](https://velxio.dev/example/stm32-maple-mini-servo-knob):
  the Arduino Knob example, with a potentiometer on `PA0` and a servo on
  `PA8`.

**Drawing credit.** The board drawing is adapted from LeafLabs' Maple Mini
([design files](https://github.com/leaflabs/maplemini)), licensed
[CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/); the drawing
is shared under the same licence.
