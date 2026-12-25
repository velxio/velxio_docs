## About this board

The common black STM32F407 development board (STM32_F4VE V2.0 on its back),
here with an **STM32F407VGT6**: a Cortex-M4 with FPU at 168 MHz, 1 MB of flash
and 192 KB of RAM, an 8 MHz and a 32.768 kHz crystal, and most of the 100-pin
chip on two long headers. The same board with the 512 KB chip is the
[Black F407VE](/docs/boards/reference/stm32-black-f407ve/): read the marking
on your chip and pick that one. Velxio builds it with the core's
`BLACK_F407VG` variant. The USB port works as a serial port, a keyboard or a
mouse ([the USB port](/docs/boards/stm32/#the-usb-port)); the W25Q16 SPI flash
is not simulated.

| On the board | Pin                               | Notes                                             |
| ------------ | --------------------------------- | ------------------------------------------------- |
| D2, red      | `PA6` (`LED_D2`, `LED_BUILTIN`)   | Lit while LOW: 510 ohm from 3.3 V                 |
| D3, red      | `PA7` (`LED_D3`)                  | Lit while LOW                                     |
| D1, red      | power                             | Lit while the board runs                          |
| K0           | `PE4` (`BTN_K0`, `USER_BTN`)      | Closes to GND, no resistor: `INPUT_PULLUP`        |
| K1           | `PE3` (`BTN_K1`)                  | Closes to GND, no resistor: `INPUT_PULLUP`        |
| K_UP         | `PA0` (`BTN_K_UP`)                | Closes to 3.3 V through 10 kohm: `INPUT_PULLDOWN` |
| RST          | `NRST`                            | Restarts the board                                |
| `Serial`     | `PA9` TX, `PA10` RX               | USART1, also on the 4-pin TX/RX header            |
| `Wire`       | `PB9` SDA, `PB8` SCL              | No pull-ups on the board                          |
| `SPI`        | `PB3` SCK, `PB4` MISO, `PB5` MOSI | The NRF24L01 socket's; `PB4` is on no long header |
| microSD slot | `PC12`, `PD2`, `PC8` to `PC11`    | The chip's SDIO; library STM32duino STM32SD       |

## The microSD card

The slot has a card in it, with the data files of the project. The **SD card
files** button under the board adds your own and lists what the sketch wrote.
Install the library **STM32duino STM32SD**, which brings FatFs, and call
`SD.begin()` with no pin.
[Log to the microSD card](https://velxio.dev/example/stm32-black-f407ve-microsd),
made for the F407VE, runs here as well.

## What breaks a sketch on this board

- `D2` and `D3` are the core's names for Arduino pins 2 and 3, so
  `const int D2 = PA6;` does not compile: the LEDs are `LED_D2` and `LED_D3`.
- The LEDs light on LOW. A blink written for `LED_BUILTIN` still blinks, in
  the opposite phase.
- K_UP is on `PA0`, the chip's WKUP pin: it can also wake the F407 from
  Standby.
- The variant's pin list calls `PE5` "K1"; its `BTN_K1` and the board's
  schematic say `PE3`, and `PE3` is what the board does.
- A pin that is also on the TFT, NRF24L01, TX/RX or JTAG header has more
  pads, named with `.1`, `.2` (`PB3.1`): the same pin.

## Start here

[Blink D2 and D3](https://velxio.dev/example/stm32-black-f407vg-blink) blinks
the two LEDs in turn and prints the clock and the flash size the chip
reports, 1024 KB. STM32 boards need a **paid plan** (a free account gets
three trial sessions): see [plans](/docs/getting-started/plans/).

{{example:stm32-black-f407vg-blink}}

Next: [K_UP wakes it from Standby](https://velxio.dev/example/stm32-black-f407vg-standby).
