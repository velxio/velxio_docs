---
title: Cartes qui communiquent entre elles
description: Reliez deux cartes ou plus par un UART, I2C, SPI ou une simple ligne, et voyez quelles cartes peuvent être l'esclave.
sidebar:
  order: 6
---

Placez une seconde carte sur le canevas et câblez les deux comme vous le feriez sur le banc.
Chacune a ses propres fichiers, son propre onglet de moniteur série et ses propres Run et Stop (Exécuter et Arrêter) :
le sélecteur de carte dans la barre d'outils choisit celle que vous êtes en train de modifier.

Les cartes n'ont pas besoin d'être du même type. Un Arduino Uno parle à une Blue Pill,
et une Raspberry Pi Pico à un ESP32, par les mêmes fils que les vraies.

## Ce qu'il faut câbler

Reliez d'abord les masses : une broche `GND` d'une carte à une broche `GND` de l'autre.
Puis les signaux :

| Liaison          | Fils                                                                                             | Qui peut participer                                                                                     |
| ---------------- | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------- |
| **UART**         | TX de l'une vers RX de l'autre, dans les deux sens                                              | Toutes les cartes. Sur un Uno, les broches 0 et 1 sont aussi celles du moniteur série : utilisez `SoftwareSerial` sur deux autres. |
| **I2C**          | SDA vers SDA, SCL vers SCL                                                                       | Maître : toutes les cartes. Esclave : Arduino Uno, Nano et Mega, les cartes STM32 et celles à RP2040 ou à RP2350, comme la Raspberry Pi Pico.                   |
| **SPI**          | SCK vers SCK, MOSI vers MOSI, MISO vers MISO, et une broche du maître vers la broche SS (NSS) de l'esclave | Maître : toutes les cartes. Esclave : Arduino Uno, Nano et Mega, les cartes STM32 et celles à RP2040 ou à RP2350, comme la Raspberry Pi Pico.                   |
| **Une simple ligne** | Une broche vers une autre                                                                     | Toutes les cartes. Un niveau atteint l'autre carte environ 20 ms plus tard, et une impulsion conserve sa durée. |

Un ESP32, une Raspberry Pi et les cartes XIAO sans RP2040 ni RP2350 ne peuvent être que le
maître d'un bus I2C ou SPI pour l'instant. Le Badger 2350 et les deux Unicorn n'ont pas de
SPI sur leurs pads : ils ne peuvent être l'esclave qu'en I2C. Une carte 5 V, comme l'Uno,
met 5 V sur ses lignes : le vérificateur de circuit nomme les broches de l'autre carte qui
ne les supportent pas.

## I2C : un Uno interroge une Blue Pill

Câblez `A4` (SDA) vers `PB7`, `A5` (SCL) vers `PB6`, et `GND` vers `GND`.

L'Uno, le maître :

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

La Blue Pill, l'esclave à l'adresse 8 :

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

Appuyez sur Run sur les deux. Le moniteur de l'Uno affiche ce que la Blue Pill lit sur `PA0`,
et -1 tant que la Blue Pill ne tourne pas. Sur le banc, les deux lignes ont aussi besoin
d'une résistance de tirage chacune, sauf si un module présent sur ces lignes en apporte une.

Une carte à RP2040 ou à RP2350 prend le sketch de l'esclave tel quel, avec `A0` à la place
de `PA0`. SDA est `GP4` et SCL `GP5`, les pads `SDA` et `SCL` d'un Badger 2350 ou d'un
Galactic Unicorn. Sur un XIAO, ce sont `D4` et `D5`, qui appartiennent à `Wire1` sur le XIAO
RP2350 : écrivez-y `Wire1` à la place de `Wire`.

## SPI : la carte qui est l'esclave

Le maître est un sketch SPI ordinaire : il met la broche de sélection à LOW, envoie ses
octets avec `SPI.transfer()` et remet la broche à HIGH.

Sur un **Uno, Nano ou Mega**, l'esclave fonctionne avec les registres de la puce, puisque
la bibliothèque Arduino n'a pas de mode esclave. La broche de sélection est 10 (53 sur la Mega) :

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

Sur un **STM32**, le cœur en a un. La broche de sélection est le pad NSS de l'unité,
`PA4` pour `SPI` :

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

Sur une **Raspberry Pi Pico**, le cœur a la bibliothèque `SPISlave`. L'octet du maître
entre par GP16 et la réponse sort par GP19. L'horloge est GP18 et la broche de sélection GP17 :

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

En `SPI_MODE0`, cette puce veut la broche de sélection à HIGH entre deux octets : le maître
la met à LOW puis de nouveau à HIGH pour chacun. En `SPI_MODE3`, plusieurs octets peuvent
passer sous une seule sélection.

Une carte à RP2350 prend le même sketch. Sur un **XIAO RP2350**, l'octet entre par `D9` et
la réponse sort par `D10` ; l'horloge est `D8` et la broche de sélection `D3`. Sur une
**Pico Plus 2 W**, indiquez les broches de la Pico avant `SPISlave.begin()`, car son cœur a
celles du connecteur SP/CE : `SPISlave.setRX(16)`, `SPISlave.setTX(19)`,
`SPISlave.setSCK(18)` et `SPISlave.setCS(17)`.

Le maître n'attend pas l'esclave : un octet qui arrive pendant que l'esclave
imprime est perdu, ici comme sur le banc. Gardez un long message dans un tampon et
imprimez-le une fois terminé.

## Quand rien n'arrive

- **Les masses ne sont pas reliées**, ou TX va vers TX.
- **L'autre carte ne tourne pas.** Chacune a son propre bouton Run.
- **L'esclave n'est pas sélectionné** : sa broche SS n'est pas câblée au maître, ou le
  maître ne la met jamais à LOW.
- **Deux maîtres** : deux cartes qui appellent toutes deux `Wire.begin()` sans adresse ne
  s'entendent pas. L'une des deux doit être l'esclave.
- **Les deux UART ne sont pas configurés de la même façon** : à un autre débit, ou avec un
  bit de parité d'un seul côté, des octets erronés arrivent, comme sur le banc. Un Uno, Nano ou Mega
  et un STM32 ont aussi les erreurs dans leurs registres (`FE0` et `UPE0` dans
  `UCSR0A`, `FE` et `PE` dans `USART_SR`), et voient la coupure qui commence une trame LIN ou
  DMX.
- **`Wire.endTransmission()` renvoie 2** : personne ne répond à cette adresse. Sur un
  STM32, il renvoie 4 tant que SDA ou SCL est maintenu à LOW : cherchez un fil sur `GND`.

L'[oscilloscope](/docs/fr/instruments/oscilloscope/) trace les lignes des deux
cartes sur une même échelle de temps.
