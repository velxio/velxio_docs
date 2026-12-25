---
title: Chips API reference
description: The velxio-chip.h API — pins, attributes, I2C, SPI, UART, timers, framebuffer, ROM.
sidebar:
  order: 6
---

Everything a chip can do is declared in **`velxio-chip.h`**. The host
calls your exported `chip_setup()` once per instance; there you register
pins and peripherals and hook callbacks. All later execution happens in
those callbacks.

## Pins

```c
vx_pin vx_pin_register(const char* name, vx_pin_mode mode);
int    vx_pin_read(vx_pin p);
void   vx_pin_write(vx_pin p, int value);          // VX_LOW / VX_HIGH
double vx_pin_read_analog(vx_pin p);               // volts
void   vx_pin_dac_write(vx_pin p, double voltage); // drive analog out
void   vx_pin_pwm_write(vx_pin p, double duty);    // duty 0.0 .. 1.0
int    vx_pin_wired(vx_pin p);                     // 1: a wire reaches it
void   vx_pin_set_mode(vx_pin p, vx_pin_mode mode);
```

Modes: `VX_INPUT`, `VX_OUTPUT`, `VX_INPUT_PULLUP`, `VX_INPUT_PULLDOWN`,
`VX_ANALOG`, plus `VX_OUTPUT_LOW` / `VX_OUTPUT_HIGH` to come up already
driving a known level (no glitch between registration and the first
write).

A plain `VX_OUTPUT` drives nothing until the chip's first `vx_pin_write`:
until then the line is left to the rest of the circuit (a pull resistor,
another driver), which is what a shared line such as MISO wants.

`vx_pin_pwm_write` reports a duty cycle, from 0.0 to 1.0, for a driver
stage that chops its output: the part at the other end of the wire reads
it as a motor's speed or an LED's brightness, where a bare digital level
would read as full on. The pin's digital level stays as it was.
`vx_pin_wired` answers 1 when the diagram puts a wire on the pin and 0
when its pad is in the air, so a model with a slider that stands in for a
missing wire (an ADC channel) reads the slider only on a free pin.

Watch for edges:

```c
void vx_pin_watch(vx_pin p, vx_edge edge,
                  void (*cb)(void* ud, vx_pin pin, int value), void* ud);
void vx_pin_watch_stop(vx_pin p);
```

with `VX_EDGE_RISING`, `VX_EDGE_FALLING` or `VX_EDGE_BOTH`.

## Attributes

User-editable parameters. Defaults live in the part inspector; declare a
`controls` section in `chip.json` and each one gets a **live slider
while the simulation runs** (see
[Programmable sensors](/docs/custom-chips/programmable-sensors/)):

```c
vx_attr vx_attr_register(const char* name, double default_val);
double  vx_attr_read(vx_attr a);   // re-read in callbacks — sliders move it live

// String attributes (a device id, an SSID, a preset name):
vx_attr  vx_attr_register_string(const char* name, const char* default_val);
uint32_t vx_attr_string_len(vx_attr a);
uint32_t vx_attr_string_read(vx_attr a, char* buf, uint32_t cap);
```

Declare them in `chip.json` too so the editor can render them.

## I2C slave

```c
vx_i2c vx_i2c_attach(const vx_i2c_config* cfg);
```

The config carries the 7-bit `address`, the `scl`/`sda` pins and four
callbacks: `on_connect(addr, is_read)`, `on_read()` (return the next
byte), `on_write(byte)` (ack/nack), `on_stop()`. Enough to implement any
register-style I2C device — see the PCF8574 and DS3231 examples.
Like the UART and SPI configs, it also carries `user_data`: the pointer
each callback gets as its first argument, usually your chip's state.

## UART

```c
vx_uart vx_uart_attach(const vx_uart_config* cfg); // rx, tx, baud_rate
bool    vx_uart_write(vx_uart u, const uint8_t* buf, uint32_t count);
```

`on_rx_byte` fires per received byte; `on_tx_done` when your buffer went
out.

## SPI slave

```c
vx_spi vx_spi_attach(const vx_spi_config* cfg);
void   vx_spi_start(vx_spi s, uint8_t* buffer, uint32_t count);
void   vx_spi_stop(vx_spi s);
```

Exchange buffers while chip-select is asserted — the MCP3008 example
shows the full request/response dance.

The config names the `sck`, `mosi`, `miso` and `cs` pins and the SPI
`mode` (0 to 3). `on_done(buffer, count)` fires once per transfer: when
the buffer is full, or when `vx_spi_stop` ends it part-way, with the bytes
exchanged so far.

A buffer answers one byte behind the question: the host loads MISO from
it before the chip has seen the byte it answers. A chip whose answer
depends on bits of the same byte (the MCP3008 puts the top bits of its
result in the byte that carries the channel number) also sets
`on_exchange`. The host calls it with each byte a hardware SPI controller
exchanges, and sends its return value as the MISO of that same byte:

```c
static uint8_t on_exchange(void* ud, uint8_t mosi) {
  chip_state_t* s = ud;
  return clock_byte(s, mosi);  /* your shift logic: DIN in, DOUT out */
}
```

Keep a transfer armed with `vx_spi_start` as well: a bit-banged master
reads MISO before its byte is complete, and that comes from the buffer.
If `on_exchange` fails (a failed `assert`, a bad pointer), the master
reads `0xFF` for that byte.

Where no chip answers, the master reads the level of its own MISO pin:
`0x00` with the pin on `GND`, `0xFF` with a pull-up or with nothing on the
pin, and `0x00` on a free pin of a Raspberry Pi Pico, whose pull-down is on.

## Time and timers

```c
uint64_t vx_sim_now_nanos(void);
vx_timer vx_timer_create(void (*cb)(void* ud), void* ud);
void     vx_timer_start(vx_timer t, uint64_t period_nanos, bool repeat);
void     vx_timer_stop(vx_timer t);
```

Timers run on **simulation time**, so your chip stays cycle-consistent
with the boards around it.

## Framebuffer

```c
vx_buffer vx_framebuffer_init(uint32_t* out_width, uint32_t* out_height);
void      vx_buffer_write(vx_buffer b, uint32_t offset,
                          const void* data, uint32_t len);
void      vx_buffer_read(vx_buffer b, uint32_t offset,
                         void* data, uint32_t len);
```

For chips that _are_ displays: write RGBA pixels and the part renders
them on the canvas.

The size is the one `chip.json` declares under `display: { width, height }`
— that is what `vx_framebuffer_init` returns, and writes past it are
dropped. Wokwi's `chip.json` declares a display with the same key, so a
display chip ported from Wokwi keeps its size. **A `chip.json` without
`display` gets a 128x64 buffer**: a 480x320 ILI9488 chip whose `chip.json`
lacks the key draws into 128x64 and shows almost nothing.

Where the chip runs decides nothing here. In the browser (AVR, Pico, STM32,
the in-browser ESP32 engines) the part paints the buffer straight to its
canvas; on the QEMU ESP32 path the chip runs next to the guest and the
worker streams the rows it touched back to the part, at up to 20 frames a
second. Both paint at most once per animation frame, however often the
chip calls `vx_buffer_write`.

## ROM blobs and logging

```c
uint32_t vx_rom_size(void);
void     vx_rom_read(uint32_t offset, uint8_t* dst, uint32_t len);
void     vx_log(const char* msg);   // appears in the browser console
```

ROM lets a chip carry external data (character ROMs, microcode) injected
by the host before `chip_setup()`.

Named blobs are byte storage that a part gives its chip and the chip can
write back to, such as a microSD card's image:

```c
uint32_t vx_blob_size(const char* name);
uint32_t vx_blob_read(const char* name, uint32_t offset, uint8_t* dst, uint32_t len);
uint32_t vx_blob_write(const char* name, uint32_t offset, const uint8_t* src, uint32_t len);
```

`vx_blob_size` answers the blob's length. `vx_blob_read` and
`vx_blob_write` copy what fits and return how many bytes they copied:
check it, since it is the only sign of a short transfer. A blob never
grows, and a chip cannot create one. For now the only part that declares a blob
is the microSD card (its `card` image); a chip you write yourself has
none, so every name answers 0.

## The chip's face

The body is drawn from `chip.json`. Pins given as names fill two columns:
the first half (the larger half for an odd count) down the left side, the
rest down the right side, **both top to bottom**, so write the right column
as you read it on the chip, top pin first. An empty string keeps its row
empty. A pin with `x` and `y` goes exactly there. An optional
`display: { width, height }` reserves a framebuffer area.

A chip is drawn in one of two layouts, the **Layout** field of its
properties:

- **Breakout** — every chip placed now: a board with its pads 0.1 in
  (2.54 mm) apart, the pitch of the boards' headers; pin 1's pad is square.
- **Classic** — the larger layout chips were drawn with before. A chip saved
  before the breakout layout keeps it, so the wires laid to it stay where
  they were.

Switching the layout moves the pins, and the wires follow them.

A chip can also carry an **image** — a PNG, JPEG or SVG added to its file
section as `chip.png` / `chip.jpg` / `chip.svg` — which covers the body
without moving any pin. See
[Giving the chip a face](/docs/custom-chips/getting-started/#giving-the-chip-a-face).

:::note[Chips written for Wokwi]
Wokwi numbers a chip's pins counter-clockwise, like a DIP: its right column
runs bottom to top. Velxio runs both columns top to bottom, so a Wokwi
chip's right-hand pins appear in the reverse order. The pins, their names
and the wiring are the same.
:::

## The manifest (`chip.json`)

```json
{
  "schema": "velxio-chip/v1",
  "name": "My Chip",
  "author": "you",
  "description": "What it does",
  "pins": ["IN", "OUT", "GND", "VCC"],
  "attributes": []
}
```

`pins` defines the physical footprint order; names must match what the C
source registers. Optional sections: `attributes` (tunable values),
`controls` (live sliders/buttons during the simulation), `display`
(`{"width", "height"}` for framebuffer chips) and `programTargets`
(retro-CPU chips that run a user program).
