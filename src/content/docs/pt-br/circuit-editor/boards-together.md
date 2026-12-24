---
title: Placas que conversam entre si
description: Conecte duas ou mais placas por UART, I2C, SPI ou uma única linha, e veja quais placas podem ser escravas.
sidebar:
  order: 6
---

Coloque uma segunda placa na tela e faça a ligação entre as duas como você faria na bancada.
Cada uma tem seus próprios arquivos, sua própria aba de monitor serial e seu próprio Run e Stop:
o seletor de placa na barra de ferramentas escolhe qual delas você está editando.

As placas não precisam ser do mesmo tipo. Um Arduino Uno conversa com uma Blue Pill,
e um Raspberry Pi Pico com um ESP32, pelos mesmos fios das placas reais.

## O que ligar

Junte primeiro os terras: um pino `GND` de uma placa a um pino `GND` da outra.
Depois os sinais:

| Ligação          | Fios                                                                                             | Quem pode participar                                                                                    |
| ---------------- | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------- |
| **UART**         | TX de uma ao RX da outra, nos dois sentidos                                                      | Toda placa. Em um Uno, os pinos 0 e 1 também são os do monitor serial: use `SoftwareSerial` em dois outros. |
| **I2C**          | SDA a SDA, SCL a SCL                                                                             | Mestre: toda placa. Escravo: Arduino Uno, Nano e Mega, as placas STM32 e as que têm um RP2040, como o Raspberry Pi Pico.                               |
| **SPI**          | SCK a SCK, MOSI a MOSI, MISO a MISO, e um pino do mestre ao pino SS (NSS) do escravo            | Mestre: toda placa. Escravo: Arduino Uno, Nano e Mega, as placas STM32 e as que têm um RP2040, como o Raspberry Pi Pico.                               |
| **Uma linha simples** | Um pino a outro                                                                            | Toda placa. Um nível chega à outra placa cerca de 20 ms depois, e um pulso mantém sua duração.          |

Um ESP32, um RP2350, as outras placas XIAO e um Raspberry Pi só podem ser o mestre de um
barramento I2C ou SPI por enquanto. Uma placa de 5 V, como o Uno, coloca 5 V em suas linhas: o
verificador de circuito nomeia os pinos da outra placa que não os suportam.

## I2C: um Uno pergunta a uma Blue Pill

Ligue `A4` (SDA) a `PB7`, `A5` (SCL) a `PB6`, e `GND` a `GND`.

O Uno, o mestre:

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

A Blue Pill, a escrava no endereço 8:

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

Pressione Run nas duas. O monitor do Uno imprime o que a Blue Pill lê em `PA0`,
e -1 enquanto a Blue Pill não estiver rodando. Na bancada as duas linhas também precisam
de um resistor de pull-up cada, a menos que um módulo nelas traga o seu.

## SPI: a placa que é escrava

O mestre é um sketch SPI comum: ele coloca o pino de seleção em LOW, envia seus
bytes com `SPI.transfer()` e coloca o pino em HIGH de novo.

Em um **Uno, Nano ou Mega** o escravo funciona com os próprios registradores do chip, já que
a biblioteca do Arduino não tem modo escravo. O pino de seleção é o 10 (53 no Mega):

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

Em um **STM32** o core tem um. O pino de seleção é o pad NSS da unidade,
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

Em um **Raspberry Pi Pico** o core tem a biblioteca `SPISlave`. O byte do mestre entra
pelo GP16 e a resposta sai pelo GP19. O clock é o GP18 e o pino de seleção, o GP17:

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

Em `SPI_MODE0` este chip quer o pino de seleção em HIGH entre dois bytes, então o mestre o
coloca em LOW e de novo em HIGH a cada um. Em `SPI_MODE3` muitos bytes podem ir com uma
só seleção.

O mestre não espera pelo escravo: um byte que chega enquanto o escravo está
imprimindo se perde, aqui como na bancada. Guarde uma mensagem longa em um buffer e
imprima-a quando terminar.

## Quando nada chega

- **Os terras não estão ligados**, ou TX vai para TX.
- **A outra placa não está rodando.** Cada uma tem seu próprio botão Run.
- **O escravo não está selecionado**: seu pino SS não está ligado ao mestre, ou o
  mestre nunca o coloca em LOW.
- **Dois mestres**: duas placas que chamam `Wire.begin()` sem endereço não
  se ouvem. Uma delas tem que ser a escrava.
- **As duas UARTs não estão configuradas igual**: em outra taxa de transmissão, ou com um bit de paridade
  só de um lado, chegam bytes errados, como na bancada. Um Uno, Nano ou Mega
  e um STM32 também têm os erros em seus registradores (`FE0` e `UPE0` em
  `UCSR0A`, `FE` e `PE` em `USART_SR`), e veem o break que inicia um quadro LIN ou
  DMX.
- **`Wire.endTransmission()` retorna 2**: ninguém responde naquele endereço. Em um
  STM32 ele retorna 4 enquanto SDA ou SCL estiver em LOW: procure um fio em `GND`.

O [osciloscópio](/docs/pt-br/instruments/oscilloscope/) desenha as linhas das duas
placas em uma mesma linha do tempo.
