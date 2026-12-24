---
title: Schede che comunicano tra loro
description: Collega due o più schede tramite UART, I2C, SPI o una singola linea e scopri quali schede possono fare da slave.
sidebar:
  order: 6
---

Metti una seconda scheda sulla tela e collega le due come faresti sul banco.
Ognuna ha i propri file, la propria scheda del monitor seriale e i propri Run e Stop:
il selettore di scheda nella barra degli strumenti sceglie quale stai modificando.

Le schede non devono essere dello stesso tipo. Un Arduino Uno comunica con una Blue Pill,
e un Raspberry Pi Pico con un ESP32, sugli stessi fili di quelli reali.

## Cosa collegare

Unisci prima le masse: un pin `GND` di una scheda a un pin `GND` dell'altra.
Poi i segnali:

| Collegamento     | Fili                                                                                             | Chi può partecipare                                                                                     |
| ---------------- | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------- |
| **UART**         | TX di una a RX dell'altra, in entrambe le direzioni                                              | Ogni scheda. Su un Uno, i pin 0 e 1 sono anche quelli del monitor seriale: usa `SoftwareSerial` su altri due. |
| **I2C**          | SDA a SDA, SCL a SCL                                                                             | Master: ogni scheda. Slave: Arduino Uno, Nano e Mega, le schede STM32 e quelle con un RP2040 o un RP2350, come il Raspberry Pi Pico.                                |
| **SPI**          | SCK a SCK, MOSI a MOSI, MISO a MISO, e un pin del master al pin SS (NSS) dello slave             | Master: ogni scheda. Slave: Arduino Uno, Nano e Mega, le schede STM32 e quelle con un RP2040 o un RP2350, come il Raspberry Pi Pico.                                |
| **Una linea semplice** | Un pin a un altro                                                                          | Ogni scheda. Un livello raggiunge l'altra scheda dopo circa 20 ms, e un impulso mantiene la sua durata. |

Un ESP32, un Raspberry Pi e le schede XIAO senza un RP2040 o un RP2350 per ora possono
essere solo il master di un bus I2C o SPI. Il Badger 2350 e i due Unicorn non hanno l'SPI
sui loro pad, quindi possono essere lo slave solo su I2C. Una scheda a 5 V, come l'Uno,
mette 5 V sulle sue linee: il verificatore di circuito indica i pin dell'altra scheda che
non li tollerano.

## I2C: un Uno interroga una Blue Pill

Collega `A4` (SDA) a `PB7`, `A5` (SCL) a `PB6` e `GND` a `GND`.

L'Uno, il master:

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

La Blue Pill, lo slave all'indirizzo 8:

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

Premi Run su entrambe. Il monitor dell'Uno stampa ciò che la Blue Pill legge su `PA0`,
e -1 mentre la Blue Pill non è in esecuzione. Sul banco le due linee hanno bisogno anche di
una resistenza di pull-up ciascuna, a meno che un modulo collegato non ne porti una propria.

Una scheda con un RP2040 o un RP2350 accetta lo sketch dello slave così com'è, con `A0` al
posto di `PA0`. SDA è `GP4` e SCL è `GP5`, i pad `SDA` e `SCL` di un Badger 2350 o di un
Galactic Unicorn. Su una XIAO sono `D4` e `D5`, che sulla XIAO RP2350 appartengono a
`Wire1`: lì scrivi `Wire1` al posto di `Wire`.

## SPI: la scheda che fa da slave

Il master è un normale sketch SPI: porta il pin di selezione a LOW, invia i suoi
byte con `SPI.transfer()` e riporta il pin a HIGH.

Su un **Uno, Nano o Mega** lo slave funziona con i registri del chip, poiché
la libreria Arduino non ha una modalità slave. Il pin di selezione è 10 (53 sul Mega):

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

Su un **STM32** il core ne ha una. Il pin di selezione è il pad NSS dell'unità,
`PA4` per `SPI`:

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

Su un **Raspberry Pi Pico** il core ha la libreria `SPISlave`. Il byte del master entra da
GP16 e la risposta esce da GP19. Il clock è GP18 e il pin di selezione è GP17:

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

In `SPI_MODE0` questo chip vuole il pin di selezione a HIGH tra due byte, quindi il master
lo porta a LOW e di nuovo a HIGH per ognuno. In `SPI_MODE3` molti byte possono passare con
una sola selezione.

Una scheda con un RP2350 accetta lo stesso sketch. Su una **XIAO RP2350** il byte entra da
`D9` e la risposta esce da `D10`; il clock è `D8` e il pin di selezione è `D3`. Su un
**Pico Plus 2 W** indica i pin del Pico prima di `SPISlave.begin()`, perché il suo core ha
quelli del connettore SP/CE: `SPISlave.setRX(16)`, `SPISlave.setTX(19)`,
`SPISlave.setSCK(18)` e `SPISlave.setCS(17)`.

Il master non aspetta lo slave: un byte che arriva mentre lo slave sta
stampando va perso, qui come sul banco. Tieni un messaggio lungo in un buffer e
stampalo quando è finito.

## Quando non arriva nulla

- **Le masse non sono unite**, oppure TX va a TX.
- **L'altra scheda non è in esecuzione.** Ognuna ha il proprio pulsante Run.
- **Lo slave non è selezionato**: il suo pin SS non è collegato al master, oppure il
  master non lo porta mai a LOW.
- **Due master**: due schede che chiamano entrambe `Wire.begin()` senza indirizzo non
  si sentono. Una delle due deve fare da slave.
- **Le due UART non sono configurate allo stesso modo**: a un'altra velocità di baud, o con un bit di parità
  su un solo lato, arrivano byte sbagliati, come sul banco. Un Uno, Nano o Mega
  e un STM32 hanno anche gli errori nei loro registri (`FE0` e `UPE0` in
  `UCSR0A`, `FE` e `PE` in `USART_SR`), e rilevano il break che inizia un frame LIN o
  DMX.
- **`Wire.endTransmission()` restituisce 2**: nessuno risponde a quell'indirizzo. Su un
  STM32 restituisce 4 mentre SDA o SCL è tenuto a LOW: cerca un filo su `GND`.

L'[oscilloscopio](/docs/it/instruments/oscilloscope/) disegna le linee di entrambe le
schede su un'unica linea temporale.
