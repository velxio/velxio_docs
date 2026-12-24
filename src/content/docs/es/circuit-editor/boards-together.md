---
title: Placas que se comunican entre sí
description: Conecta dos o más placas por UART, I2C, SPI o una sola línea, y descubre qué placas pueden ser el esclavo.
sidebar:
  order: 6
---

Coloca una segunda placa en el lienzo y cablea las dos como lo harías en el banco de trabajo.
Cada una tiene sus propios archivos, su propia pestaña de monitor serie y su propio Run y Stop:
el selector de placa de la barra de herramientas elige cuál estás editando.

Las placas no tienen que ser del mismo tipo. Un Arduino Uno se comunica con una Blue Pill,
y una Raspberry Pi Pico con un ESP32, por los mismos cables que las reales.

## Qué cablear

Une primero las tierras: un pin `GND` de una placa a un pin `GND` de la otra.
Después las señales:

| Enlace           | Cables                                                                                           | Quién puede participar                                                                                  |
| ---------------- | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------- |
| **UART**         | TX de una a RX de la otra, en ambos sentidos                                                     | Todas las placas. En un Uno, los pines 0 y 1 son también los del monitor serie: usa `SoftwareSerial` en otros dos. |
| **I2C**          | SDA a SDA, SCL a SCL                                                                             | Maestro: todas las placas. Esclavo: Arduino Uno, Nano y Mega, las placas STM32 y las que llevan un RP2040 o un RP2350, como la Raspberry Pi Pico.                       |
| **SPI**          | SCK a SCK, MOSI a MOSI, MISO a MISO, y un pin del maestro al pin SS (NSS) del esclavo            | Maestro: todas las placas. Esclavo: Arduino Uno, Nano y Mega, las placas STM32 y las que llevan un RP2040 o un RP2350, como la Raspberry Pi Pico.                       |
| **Una línea simple** | Un pin a otro                                                                                | Todas las placas. Un nivel llega a la otra placa unos 20 ms después, y un pulso conserva su duración.   |

Un ESP32, una Raspberry Pi y las placas XIAO que no llevan un RP2040 ni un RP2350 solo
pueden ser el maestro de un bus I2C o SPI por ahora. La Badger 2350 y las dos Unicorn no
tienen SPI en sus pads, así que solo pueden ser el esclavo en I2C. Una placa de 5 V, como el
Uno, pone 5 V en sus líneas: el verificador de circuitos nombra los pines de la otra placa
que no los admiten.

## I2C: un Uno pregunta a una Blue Pill

Cablea `A4` (SDA) a `PB7`, `A5` (SCL) a `PB6`, y `GND` a `GND`.

El Uno, el maestro:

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

La Blue Pill, el esclavo en la dirección 8:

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

Pulsa Run en ambas. El monitor del Uno imprime lo que la Blue Pill lee en `PA0`,
y -1 mientras la Blue Pill no está en ejecución. En el banco de trabajo las dos líneas también necesitan
una resistencia de pull-up cada una, salvo que un módulo conectado a ellas traiga la suya.

Una placa con un RP2040 o un RP2350 acepta el sketch del esclavo tal cual, con `A0` en lugar
de `PA0`. SDA es `GP4` y SCL es `GP5`, los pads `SDA` y `SCL` de una Badger 2350 o una
Galactic Unicorn. En una XIAO son `D4` y `D5`, que en la XIAO RP2350 pertenecen a `Wire1`:
ahí escribe `Wire1` en lugar de `Wire`.

## SPI: la placa que es el esclavo

El maestro es un sketch SPI normal: pone el pin de selección en LOW, envía sus
bytes con `SPI.transfer()` y vuelve a poner el pin en HIGH.

En un **Uno, Nano o Mega** el esclavo funciona con los registros propios del chip, ya que
la biblioteca de Arduino no tiene modo esclavo. El pin de selección es el 10 (53 en el Mega):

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

En un **STM32** el core tiene uno. El pin de selección es el pad NSS de la unidad,
`PA4` para `SPI`:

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

En una **Raspberry Pi Pico** el core trae la biblioteca `SPISlave`. El byte del maestro
entra por GP16 y la respuesta sale por GP19. El reloj es GP18 y el pin de selección, GP17:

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

En `SPI_MODE0` este chip quiere el pin de selección en HIGH entre dos bytes, así que el
maestro lo pone en LOW y de nuevo en HIGH para cada uno. En `SPI_MODE3` pueden ir muchos
bytes con una sola selección.

Una placa con un RP2350 acepta el mismo sketch. En una **XIAO RP2350** el byte entra por
`D9` y la respuesta sale por `D10`; el reloj es `D8` y el pin de selección, `D3`. En una
**Pico Plus 2 W** indica los pines de la Pico antes de `SPISlave.begin()`, porque su core
trae los del conector SP/CE: `SPISlave.setRX(16)`, `SPISlave.setTX(19)`,
`SPISlave.setSCK(18)` y `SPISlave.setCS(17)`.

El maestro no espera al esclavo: un byte que llega mientras el esclavo está
imprimiendo se pierde, aquí como en el banco de trabajo. Guarda un mensaje largo en un búfer e
imprímelo cuando termine.

## Cuando no llega nada

- **Las tierras no están unidas**, o TX va a TX.
- **La otra placa no está en ejecución.** Cada una tiene su propio botón Run.
- **El esclavo no está seleccionado**: su pin SS no está cableado al maestro, o el
  maestro nunca lo pone en LOW.
- **Dos maestros**: dos placas que llaman a `Wire.begin()` sin dirección no
  se oyen entre sí. Una de ellas tiene que ser el esclavo.
- **Las dos UART no están configuradas igual**: a otra velocidad en baudios, o con un bit
  de paridad solo en un lado, llegan bytes incorrectos, como en el banco de trabajo. Un Uno, Nano o Mega
  y un STM32 también tienen los errores en sus registros (`FE0` y `UPE0` en
  `UCSR0A`, `FE` y `PE` en `USART_SR`), y detectan la interrupción que inicia una trama LIN o
  DMX.
- **`Wire.endTransmission()` devuelve 2**: nadie responde en esa dirección. En un
  STM32 devuelve 4 mientras SDA o SCL está en LOW: busca un cable conectado a `GND`.

El [osciloscopio](/docs/es/instruments/oscilloscope/) dibuja las líneas de ambas
placas en una misma línea de tiempo.
