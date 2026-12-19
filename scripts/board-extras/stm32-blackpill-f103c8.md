## About this board

The STM32F103C8 board that was called Black Pill before the F411 boards
took the name: the [Blue Pill](/docs/boards/reference/stm32-bluepill/)'s
Cortex-M3 at 72 MHz with 64 KB of flash, on a black board with its LED on
`PB12` and its own pin order, two rows of 17 pins and a 4-pin SWD header.
Velxio builds it with the core's `BLACKPILL_F103C8` variant, so
`LED_BUILTIN` is `PB12`. Looking for the [F411](/docs/boards/reference/stm32-blackpill/)
or [F401](/docs/boards/reference/stm32-blackpill-f401/) Black Pill? They have
pages of their own.

| On the board | Pin                               | Notes                    |
| ------------ | --------------------------------- | ------------------------ |
| LED          | `PB12` (`LED_BUILTIN`)            | Lit while LOW            |
| Power LED    | 3.3 V                             | Lit while the board runs |
| RST          | `NRST`                            | Restarts the board       |
| `Serial`     | `PA9` TX, `PA10` RX               | USART1                   |
| `Wire`       | `PB7` SDA, `PB6` SCL              |                          |
| `SPI`        | `PA5` SCK, `PA6` MISO, `PA7` MOSI | `PA4` is the SS          |

## What breaks a sketch on this board

- `PC13` is a header pin here, not an LED: a Blue Pill sketch that blinks
  `PC13` leaves the LED dark, as on the real board. Use `LED_BUILTIN`.
- The board has no user button: reset only.
- The STM32duino wiki publishes this board's schematic: the LED on `PB12`
  runs from 3.3 V through a 1 kohm resistor to the pin, so it lights while
  `PB12` is LOW, and the power LED runs from 3.3 V through another 1 kohm.
  No source gives the LEDs' colour (Velxio lights both red), and no silk
  names them: Velxio takes the one beside the `B12` pad as the `PB12` LED.

## Start here

[Blink PB12 and Serial](https://velxio.dev/example/stm32-blackpill-f103c8-blink)
blinks the LED and prints the clock and the flash size the chip reports,
64 KB. STM32 boards need a **paid plan** (a free account gets three trial
sessions): see [plans](/docs/getting-started/plans/).

{{example:stm32-blackpill-f103c8-blink}}

Next: [SSD1306 OLED (I2C)](https://velxio.dev/example/stm32-blackpill-f103c8-oled)
on `PB7` and `PB6`.
