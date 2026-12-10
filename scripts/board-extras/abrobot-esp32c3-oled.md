## About this board

The all-in-one ESP32-C3 with a 0.42-inch OLED soldered on: the same
single-core RISC-V chip as the [C3 DevKit](/docs/boards/reference/esp32-c3/),
a 72x40 SSD1306 panel on its face, a blue LED, and BOOT and RST buttons. It
is sold under many names ("ESP32-C3 0.42 OLED", "ESP32-C3 OLED development
board"); the purple Abrobot design is the one drawn here.

| On the board                        | Pin                  | Notes                                                    |
| ----------------------------------- | -------------------- | -------------------------------------------------------- |
| 0.42-inch OLED (SSD1306, I2C, 0x3C) | SDA GPIO5, SCL GPIO6 | 72x40 pixels: columns 28 to 99 of the controller's 128   |
| Blue LED                            | GPIO8                | Lit while the pin is LOW                                 |
| BOOT button                         | GPIO9                | Reads LOW while held; the Arduino core calls it BOOT_PIN |
| RST button                          | EN                   | Restarts the board                                       |

The real board has no USB-to-UART chip, so its sketches print over the
ESP32-C3's own USB port (USB CDC On Boot), and that is what the Serial
Monitor shows here too. WiFi works as on the other C3 boards.

## The OLED needs its pins

The panel is wired to GPIO5 and GPIO6, not to the ESP32-C3's default I2C
pins (GPIO8 and GPIO9 are the LED and BOOT on this board). A sketch has to
name them, as on the hardware: one that starts I2C without pins leaves the
screen dark.

- **U8g2:** `U8G2_SSD1306_72X40_ER_F_HW_I2C u8g2(U8G2_R0, U8X8_PIN_NONE, 6, 5);`
  (reset, clock, data). The `72X40_ER` constructor knows the glass sits in
  the middle of the controller's columns.
- **MicroPython:** `I2C(0, scl=Pin(6), sda=Pin(5))`, then
  `ssd1306.SSD1306_I2C(72, 40, i2c)` with the `ssd1306.py` the example ships.
  An older copy of that driver only centres 64-wide panels, and a 72-wide
  picture lands 28 columns to the left.
- **Any other driver** written for a 128-wide panel draws there as well, but
  only columns 28 to 99 are on the glass.

Do not call your own constant `BOOT_PIN` in an Arduino sketch: the ESP32
Arduino core 3.x already declares it, and the sketch will not compile.

## Start here

Place the board from **Add Component** and it starts with a sketch that
already draws on the panel. The gallery has three examples for it; this is
[Hello on the board's own display](https://velxio.dev/example/abrobot-esp32c3-oled-hello):
three lines of text, a dot that runs along the bottom, the screen inverted
while BOOT is held, and the blue LED blinking.

{{example:abrobot-esp32c3-oled-hello}}

The other two:

- [Hello in MicroPython](https://velxio.dev/example/abrobot-esp32c3-oled-micropython):
  the same in MicroPython, with `ssd1306.py` beside `main.py`.
- [Knob gauge](https://velxio.dev/example/abrobot-esp32c3-oled-knob): a
  potentiometer on GPIO0, shown as a percentage and a bar.
