## About this board

ST's own STM32F407VG evaluation board — Cortex-M4 with FPU and a far wider pin
map than the pill boards, which is the reason to choose it: the F407 brings out
peripherals the 48-pin boards never expose.

It is the largest STM32 in the catalog by pin count, so it is also the one to
place when a project has simply run out of pins elsewhere.

It carries an **LIS3DSH accelerometer** on `SPI`: SCK `PA5`, MISO `PA6`, MOSI
`PA7`, CS `PE3`, INT1 `PE0`, INT2 `PE1`. There is nothing to place or wire: press
**Sensors** under the board and drag the Tilt pad. X points to the left
edge of the board and Y to the bottom one; lying flat, Z reads 1 g.

The chip runs at **3.0 V**, not 3.3 V: a diode follows the regulator. That is
the level of a HIGH pin, of the `3V3` pads and of the full scale of
`analogRead()`, here as on the real board.

## Start here

[New STM32F4 Discovery project](https://velxio.dev/example/stm32-f4-discovery-blink) opens the editor with
this board and a working blink sketch. STM32 boards need a **paid plan** — see
[plans](/docs/getting-started/plans/).
