---
title: Boards that talk to each other
description: Join two or more boards over a UART, I2C, SPI or a single line, and see which boards can be the slave.
sidebar:
  order: 6
---

Put a second board on the canvas and wire the two as you would on the bench.
Each one has its own files, its own serial monitor tab and its own Run and Stop:
the board selector in the toolbar chooses which one you are editing.

The boards need not be of the same kind. An Arduino Uno talks to a Blue Pill,
and a Raspberry Pi Pico to an ESP32, over the same wires as the real ones.

## What to wire

Join the grounds first: a `GND` pin of one board to a `GND` pin of the other.
Then the signals:

| Link             | Wires                                                                                            | Who can take part                                                                                                                               |
| ---------------- | ------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| **UART**         | TX of one to RX of the other, both ways                                                          | Every board. On an Uno, pins 0 and 1 are also the serial monitor's: use `SoftwareSerial` on two others.                                         |
| **I2C**          | SDA to SDA, SCL to SCL                                                                           | Master: every board. Slave: Arduino Uno, Nano and Mega, the STM32 boards, and those with an RP2040 or an RP2350, such as the Raspberry Pi Pico. |
| **SPI**          | SCK to SCK, MOSI to MOSI, MISO to MISO, and a pin of the master to the SS (NSS) pin of the slave | Master: every board. Slave: Arduino Uno, Nano and Mega, the STM32 boards, and those with an RP2040 or an RP2350, such as the Raspberry Pi Pico. |
| **A plain line** | One pin to another                                                                               | Every board. A level reaches the other board about 20 ms later, and a pulse keeps its length.                                                   |

An ESP32, a Raspberry Pi and the XIAO boards without an RP2040 or an RP2350 can only be
the master of an I2C or an SPI bus for now. The Badger 2350 and the two Unicorns have no
SPI on their pads, so they can be the slave on I2C only. A 5 V board, such as the Uno,
puts 5 V on its lines: the circuit verifier names the pins of the other board that do
not take them.

## I2C: an Uno asks a Blue Pill

Wire `A4` (SDA) to `PB7`, `A5` (SCL) to `PB6`, and `GND` to `GND`.

The Uno, the master:

```cpp
#include <Wire.h>

void setup() {
  Serial.begin(115200);
  Wire.begin();
}

void loop() {
  Wire.requestFrom(8, 2);
  int value = Wire.read() << 8;
  value |= Wire.read();
  Serial.println(value);
  delay(500);
}
```

The Blue Pill, the slave at address 8:

```cpp
#include <Wire.h>

volatile int value = 0;

void answer() {  // the master is asking: runs as an interrupt
  Wire.write(value >> 8);
  Wire.write(value & 0xFF);
}

void setup() {
  Wire.begin(8);
  Wire.onRequest(answer);
}

void loop() {
  value = analogRead(PA0);
}
```

Press Run on both. The Uno's monitor prints what the Blue Pill reads on `PA0`,
and -1 while the Blue Pill is not running. On the bench the two lines also need
a pull-up resistor each, unless a module on them brings its own.

A board with an RP2040 or an RP2350 takes the slave's sketch as it is, with `A0` for
`PA0`. SDA is `GP4` and SCL `GP5`, the `SDA` and `SCL` pads of a Badger 2350 or a
Galactic Unicorn. On a XIAO they are `D4` and `D5`, which on the XIAO RP2350 belong to
`Wire1`: write `Wire1` for `Wire` there.

## SPI: the board that is the slave

The master is an ordinary SPI sketch: it takes the select pin LOW, sends its
bytes with `SPI.transfer()` and takes the pin HIGH again.

On an **Uno, Nano or Mega** the slave works with the chip's own registers, since
the Arduino library has no slave mode. The select pin is 10 (53 on the Mega):

```cpp
volatile byte last = 0;

ISR(SPI_STC_vect) {
  last = SPDR;      // the byte that came
  SPDR = last + 1;  // the one that goes out with the next
}

void setup() {
  Serial.begin(115200);
  pinMode(MISO, OUTPUT);
  SPCR |= _BV(SPE) | _BV(SPIE);
}

void loop() {
  Serial.println(last);
  delay(500);
}
```

On an **STM32** the core has one. The select pin is the NSS pad of the unit,
`PA4` for `SPI`:

```cpp
#include <SPI.h>

void setup() {
  Serial.begin(115200);
  SPI.setSSEL(PA4);
  SPI.begin(SPI_PERIPHERAL);
}

void loop() {
  byte got = SPI.transfer(0x42);  // waits for a byte of the master
  Serial.println(got);
}
```

On a **Raspberry Pi Pico** the core has the `SPISlave` library. The byte of the master
comes in on GP16 and the answer goes out on GP19. The clock is GP18, the select pin GP17:

```cpp
#include <SPISlave.h>

volatile byte last = 0;
byte answer = 0;

void received(uint8_t *data, size_t length) {  // runs as an interrupt
  last = data[length - 1];       // the byte that came
  answer = last + 1;
  SPISlave.setData(&answer, 1);  // the one that goes out with the next
}

void setup() {
  Serial.begin(115200);
  SPISlave.onDataRecv(received);
  SPISlave.begin(SPISettings(1000000, MSBFIRST, SPI_MODE0));
}

void loop() {
  Serial.println(last);
  delay(500);
}
```

In `SPI_MODE0` this chip wants the select pin HIGH between two bytes, so the master takes
it LOW and HIGH again for each one. In `SPI_MODE3` many bytes can go under one select.

A board with an RP2350 takes the same sketch. On a **XIAO RP2350** the byte comes in on
`D9` and the answer goes out on `D10`; the clock is `D8`, the select pin `D3`. On a
**Pico Plus 2 W** name the Pico's pins ahead of `SPISlave.begin()`, because its core has
those of the SP/CE connector: `SPISlave.setRX(16)`, `SPISlave.setTX(19)`,
`SPISlave.setSCK(18)` and `SPISlave.setCS(17)`.

The master does not wait for the slave: a byte that comes while the slave is
printing is lost, here as on the bench. Keep a long message in a buffer and
print it when it is over.

## When nothing arrives

- **The grounds are not joined**, or TX goes to TX.
- **The other board is not running.** Each has its own Run button.
- **The slave is not selected**: its SS pin is not wired to the master, or the
  master never takes it LOW.
- **Two masters**: two boards that both call `Wire.begin()` with no address do
  not hear each other. One of them has to be the slave.
- **The two UARTs are not set up alike**: at another baud rate, or with a parity
  bit on one side only, wrong bytes arrive, as on the bench. An Uno, Nano or Mega
  and an STM32 also have the errors in their registers (`FE0` and `UPE0` in
  `UCSR0A`, `FE` and `PE` in `USART_SR`), and see the break that begins a LIN or a
  DMX frame.
- **`Wire.endTransmission()` returns 2**: nobody answers at that address. On an
  STM32 it returns 4 while SDA or SCL is held LOW: look for a wire on `GND`.

The [oscilloscope](/docs/instruments/oscilloscope/) draws the lines of both
boards on one time line.
