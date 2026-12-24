---
title: Boards, die miteinander sprechen
description: Verbinde zwei oder mehr Boards über UART, I2C, SPI oder eine einzelne Leitung und sieh, welche Boards als Slave arbeiten können.
sidebar:
  order: 6
---

Setze ein zweites Board auf die Zeichenfläche und verdrahte die beiden so, wie du es am Labortisch tun würdest.
Jedes hat seine eigenen Dateien, seinen eigenen Serial-Monitor-Tab und sein eigenes Run und Stop:
Die Board-Auswahl in der Werkzeugleiste bestimmt, welches du gerade bearbeitest.

Die Boards müssen nicht vom selben Typ sein. Ein Arduino Uno spricht mit einem Blue Pill, und ein Raspberry Pi Pico mit einem ESP32, über dieselben Leitungen wie die echten.

## Was zu verdrahten ist

Verbinde zuerst die Massen: einen `GND`-Pin des einen Boards mit einem `GND`-Pin des anderen.
Dann die Signale:

| Verbindung       | Leitungen                                                                                        | Wer teilnehmen kann                                                                                     |
| ---------------- | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------- |
| **UART**         | TX des einen mit RX des anderen, in beide Richtungen                                             | Jedes Board. Bei einem Uno sind die Pins 0 und 1 auch die des Serial-Monitors: nutze `SoftwareSerial` auf zwei anderen. |
| **I2C**          | SDA mit SDA, SCL mit SCL                                                                         | Master: jedes Board. Slave: Arduino Uno, Nano und Mega, die STM32-Boards und die mit einem RP2040 oder RP2350, etwa der Raspberry Pi Pico.                          |
| **SPI**          | SCK mit SCK, MOSI mit MOSI, MISO mit MISO und ein Pin des Masters mit dem SS- (NSS-)Pin des Slaves | Master: jedes Board. Slave: Arduino Uno, Nano und Mega, die STM32-Boards und die mit einem RP2040 oder RP2350, etwa der Raspberry Pi Pico.                          |
| **Eine einfache Leitung** | Ein Pin mit einem anderen                                                                 | Jedes Board. Ein Pegel erreicht das andere Board etwa 20 ms später, und ein Impuls behält seine Länge.  |

Ein ESP32, ein Raspberry Pi und die XIAO-Boards ohne RP2040 oder RP2350 können vorerst nur
der Master eines I2C- oder SPI-Busses sein. Das Badger 2350 und die beiden Unicorns haben
kein SPI auf ihren Pads und können daher nur an I2C der Slave sein. Ein 5-V-Board wie der
Uno legt 5 V auf seine Leitungen: Der Schaltungsprüfer nennt die Pins des anderen Boards,
die diese nicht vertragen.

## I2C: Ein Uno fragt einen Blue Pill

Verdrahte `A4` (SDA) mit `PB7`, `A5` (SCL) mit `PB6` und `GND` mit `GND`.

Der Uno, der Master:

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

Der Blue Pill, der Slave unter Adresse 8:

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

Drücke Run auf beiden. Der Monitor des Uno gibt aus, was der Blue Pill auf `PA0` liest,
und -1, solange der Blue Pill nicht läuft. Am Labortisch brauchen die beiden Leitungen außerdem
je einen Pull-up-Widerstand, sofern kein Modul an ihnen einen eigenen mitbringt.

Ein Board mit einem RP2040 oder RP2350 nimmt den Sketch des Slaves, wie er ist, mit `A0`
statt `PA0`. SDA ist `GP4` und SCL `GP5`, die Pads `SDA` und `SCL` eines Badger 2350 oder
Galactic Unicorn. Auf einem XIAO sind es `D4` und `D5`, die beim XIAO RP2350 zu `Wire1`
gehören: Schreibe dort `Wire1` statt `Wire`.

## SPI: Das Board, das der Slave ist

Der Master ist ein gewöhnlicher SPI-Sketch: Er zieht den Select-Pin auf LOW, sendet seine
Bytes mit `SPI.transfer()` und zieht den Pin wieder auf HIGH.

Bei einem **Uno, Nano oder Mega** arbeitet der Slave mit den Registern des Chips selbst, da
die Arduino-Bibliothek keinen Slave-Modus hat. Der Select-Pin ist 10 (53 beim Mega):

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

Bei einem **STM32** hat der Core einen. Der Select-Pin ist das NSS-Pad der Einheit,
`PA4` für `SPI`:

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

Bei einem **Raspberry Pi Pico** bringt der Core die Bibliothek `SPISlave` mit. Das Byte des
Masters kommt an GP16 herein, die Antwort geht an GP19 hinaus. Der Takt ist GP18, der
Select-Pin GP17:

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

Im `SPI_MODE0` will dieser Chip den Select-Pin zwischen zwei Bytes auf HIGH, der Master zieht
ihn also für jedes auf LOW und wieder auf HIGH. Im `SPI_MODE3` können viele Bytes unter einem
Select laufen.

Ein Board mit einem RP2350 nimmt denselben Sketch. Auf einem **XIAO RP2350** kommt das Byte
an `D9` herein und die Antwort geht an `D10` hinaus; der Takt ist `D8`, der Select-Pin `D3`.
Auf einem **Pico Plus 2 W** gib die Pins des Pico vor `SPISlave.begin()` an, weil sein Core
die des SP/CE-Steckers hat: `SPISlave.setRX(16)`, `SPISlave.setTX(19)`,
`SPISlave.setSCK(18)` und `SPISlave.setCS(17)`.

Der Master wartet nicht auf den Slave: Ein Byte, das eintrifft, während der Slave
ausgibt, geht verloren, hier wie am Labortisch. Sammle eine lange Nachricht in einem Puffer und
gib sie aus, wenn sie vollständig ist.

## Wenn nichts ankommt

- **Die Massen sind nicht verbunden**, oder TX geht auf TX.
- **Das andere Board läuft nicht.** Jedes hat seine eigene Run-Schaltfläche.
- **Der Slave ist nicht ausgewählt**: Sein SS-Pin ist nicht mit dem Master verdrahtet, oder der
  Master zieht ihn nie auf LOW.
- **Zwei Master**: Zwei Boards, die beide `Wire.begin()` ohne Adresse aufrufen,
  hören einander nicht. Eines von ihnen muss der Slave sein.
- **Die beiden UARTs sind nicht gleich eingestellt**: Bei einer anderen Baudrate oder mit einem
  Paritätsbit nur auf einer Seite kommen falsche Bytes an, wie am Labortisch. Ein Uno, Nano oder Mega
  und ein STM32 haben außerdem die Fehler in ihren Registern (`FE0` und `UPE0` in
  `UCSR0A`, `FE` und `PE` in `USART_SR`) und erkennen die Break-Bedingung, die einen LIN- oder
  DMX-Frame einleitet.
- **`Wire.endTransmission()` gibt 2 zurück**: Unter dieser Adresse antwortet niemand. Bei einem
  STM32 gibt sie 4 zurück, während SDA oder SCL auf LOW gehalten wird: Suche nach einer Leitung auf `GND`.

Das [Oszilloskop](/docs/de/instruments/oscilloscope/) zeichnet die Leitungen beider
Boards auf einer Zeitachse.
