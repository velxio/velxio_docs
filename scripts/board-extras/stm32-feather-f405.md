## About this board

Adafruit's Feather STM32F405 Express: an STM32F405RG (Cortex-M4 with FPU) at
168 MHz from a 12 MHz crystal, with 1 MB of flash and 192 KB of RAM, a red
LED, a NeoPixel and a STEMMA QT connector in the Feather shape. Velxio builds
it with the core's `FEATHER_F405` variant, so the pin numbers are the ones on
the silkscreen. The USB-C port works as a serial port, a keyboard or a mouse
([the USB port](/docs/boards/stm32/#the-usb-port)). The 2 MB SPI flash and the
LiPo charger are not simulated, and the board runs Arduino C++ here, not
CircuitPython. The charger's CHG LED is drawn dark: on the real board it lights
while a battery charges, and may flicker with no battery connected.

| On the board   | Pin                                      | Notes                                     |
| -------------- | ---------------------------------------- | ----------------------------------------- |
| Red LED, "#13" | `PC1` (pin 13, `LED_BUILTIN`)            | Lit while HIGH                            |
| NeoPixel, "D8" | `PC0` (pin 8)                            | Drive it with Adafruit NeoPixel           |
| CHG LED        | charger                                  | Not simulated: drawn dark                 |
| RST            | `NRST`                                   | Restarts the board                        |
| `Serial`       | `PB10` TX, `PB11` RX                     | USART3, the TX and RX pads                |
| `Wire`         | `PB7` SDA, `PB6` SCL                     | 10 kohm pull-ups on the board (STEMMA QT) |
| `SPI`          | `PB13` SCK, `PB14` MISO, `PB15` MOSI     | SPI2, the SCK, MI and MO pads             |
| microSD slot   | `PC12`, `PD2`, `PC8` to `PC11`           | The chip's SDIO, on no header             |
| A0 to A5       | `PA4`, `PA5`, `PA6`, `PA7`, `PC4`, `PC5` | A0 and A1 are also the chip's DAC outputs |

## The microSD card

The slot has a card in it, with the data files of the project. The **SD card
files** button under the board adds your own and lists what the sketch wrote.
Install the library **STM32duino STM32SD**, which brings FatFs, and call
`SD.begin()` with no pin.
[Log to the microSD card](https://velxio.dev/example/stm32-black-f407ve-microsd),
made for the black F407, runs here once its LED and its key are taken out.

## What breaks a sketch on this board

- `Serial` prints on the **TX and RX pads**, not on the USB-C port, unless you
  choose **Serial port, as Serial** in **Board Options**. `SerialUSB` prints on
  the USB-C port.
- The board has no user button: reset only.
- For a TFT's CS and RST pick digital pins such as 11 and 12 (`PC3` and
  `PC2`), never A0 to A5 (`PA4` to `PA7`, `PC4`, `PC5`): the core numbers
  those as analog pins, from 192 up, and the Adafruit TFT libraries keep CS
  and RST in an 8-bit number that takes such a pin for "no pin".

## Start here

[Blink the red LED and Serial](https://velxio.dev/example/stm32-feather-f405-blink)
blinks the red LED and prints the clock and the flash size the chip reports
on the TX pad. STM32 boards need a **paid plan** (a free account gets three
trial sessions): see [plans](/docs/getting-started/plans/).

{{example:stm32-feather-f405-blink}}

Next:

- [NeoPixel colour wheel](https://velxio.dev/example/stm32-feather-f405-neopixel):
  the board's own NeoPixel, nothing to wire.
- [0.91" OLED 128x32 (I2C)](https://velxio.dev/example/stm32-feather-f405-oled):
  the FeatherWing OLED's panel on `PB7` and `PB6`.

**Drawing credit.** The board drawing is adapted from the Adafruit Feather
STM32F405 Express PCB by Limor Fried (Ladyada) for Adafruit Industries
([design files](https://github.com/adafruit/Adafruit-Feather-STM32F405-Express-PCB)),
licensed [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/); the
drawing is shared under the same licence.
