---
title: Платы, которые общаются друг с другом
description: Соедините две или более платы по UART, I2C, SPI или одной линии и узнайте, какие платы могут быть ведомыми.
sidebar:
  order: 6
---

Поставьте вторую плату на холст и соедините их проводами, как на столе.
У каждой свои файлы, своя вкладка монитора порта и свои кнопки **Run** (запуск) и **Stop** (остановка):
переключатель плат на панели инструментов выбирает, какую из них вы редактируете.

Платы не обязаны быть одного типа. Arduino Uno общается с Blue Pill,
а Raspberry Pi Pico с ESP32, по тем же проводам, что и настоящие.

## Что соединять

Сначала соедините земли: вывод `GND` одной платы с выводом `GND` другой.
Затем сигналы:

| Связь             | Провода                                                                                            | Кто может участвовать                                                                                       |
| ---------------- | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------- |
| **UART**         | TX одной к RX другой, в обе стороны                                                          | Любая плата. На Uno выводы 0 и 1 также принадлежат монитору порта: используйте `SoftwareSerial` на двух других. |
| **I2C**          | SDA к SDA, SCL к SCL                                                                           | Ведущий: любая плата. Ведомый: Arduino Uno, Nano и Mega, платы STM32 и платы с RP2040 или RP2350, например Raspberry Pi Pico.                           |
| **SPI**          | SCK к SCK, MOSI к MOSI, MISO к MISO, и вывод ведущего к выводу SS (NSS) ведомого | Ведущий: любая плата. Ведомый: Arduino Uno, Nano и Mega, платы STM32 и платы с RP2040 или RP2350, например Raspberry Pi Pico.                           |
| **Обычная линия** | Один вывод к другому                                                                               | Любая плата. Уровень доходит до другой платы примерно через 20 мс, а импульс сохраняет свою длительность.           |

ESP32, Raspberry Pi и платы XIAO без RP2040 или RP2350 пока могут быть только ведущими шины
I2C или SPI. У Badger 2350 и двух Unicorn на площадках нет SPI, поэтому ведомыми они могут
быть только на I2C. Плата на 5 В, например Uno, подаёт 5 В на свои линии: верификатор схемы
называет выводы другой платы, которые этого не выдерживают.

## I2C: Uno спрашивает Blue Pill

Соедините `A4` (SDA) с `PB7`, `A5` (SCL) с `PB6`, а `GND` с `GND`.

Uno, ведущий:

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

Blue Pill, ведомый с адресом 8:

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

Нажмите **Run** на обеих. Монитор Uno печатает то, что Blue Pill читает на `PA0`,
и -1, пока Blue Pill не запущена. На столе обеим линиям также нужен
подтягивающий резистор, если только модуль на них не приносит свой.

Плата с RP2040 или RP2350 берёт скетч ведомого как есть, с `A0` вместо `PA0`. SDA - это
`GP4`, а SCL - `GP5`, площадки `SDA` и `SCL` у Badger 2350 и Galactic Unicorn. На XIAO это
`D4` и `D5`, которые у XIAO RP2350 относятся к `Wire1`: пишите там `Wire1` вместо `Wire`.

## SPI: плата, которая является ведомой

Ведущий - это обычный скетч SPI: он опускает вывод выбора в LOW, отправляет свои
байты через `SPI.transfer()` и снова поднимает вывод в HIGH.

На **Uno, Nano или Mega** ведомый работает с собственными регистрами чипа, поскольку
в библиотеке Arduino нет режима ведомого. Вывод выбора - 10 (53 на Mega):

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

На **STM32** в ядре он есть. Вывод выбора - это контакт NSS блока,
`PA4` для `SPI`:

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

На **Raspberry Pi Pico** в ядре есть библиотека `SPISlave`. Байт ведущего приходит на GP16,
а ответ уходит с GP19. Тактовый сигнал - GP18, вывод выбора - GP17:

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

В режиме `SPI_MODE0` этот чип требует, чтобы вывод выбора был в HIGH между двумя байтами,
поэтому ведущий опускает его в LOW и снова поднимает в HIGH для каждого. В режиме `SPI_MODE3`
за один выбор может пройти много байтов.

Плата с RP2350 берёт тот же скетч. На **XIAO RP2350** байт приходит на `D9`, а ответ уходит
с `D10`; тактовый сигнал - `D8`, вывод выбора - `D3`. На **Pico Plus 2 W** укажите выводы
Pico перед `SPISlave.begin()`, потому что в его ядре заданы выводы разъёма SP/CE:
`SPISlave.setRX(16)`, `SPISlave.setTX(19)`, `SPISlave.setSCK(18)` и `SPISlave.setCS(17)`.

Ведущий не ждёт ведомого: байт, пришедший, пока ведомый печатает, теряется,
здесь так же, как на столе. Храните длинное сообщение в буфере и
печатайте его, когда оно закончится.

## Когда ничего не приходит

- **Земли не соединены**, или TX идёт на TX.
- **Другая плата не запущена.** У каждой своя кнопка **Run**.
- **Ведомый не выбран**: его вывод SS не соединён с ведущим, или
  ведущий никогда не опускает его в LOW.
- **Два ведущих**: две платы, которые обе вызывают `Wire.begin()` без адреса,
  не слышат друг друга. Одна из них должна быть ведомой.
- **Два UART настроены по-разному**: на другой скорости, или с битом чётности
  только с одной стороны, приходят неверные байты, как на столе. У Uno, Nano или Mega
  и у STM32 также есть ошибки в их регистрах (`FE0` и `UPE0` в
  `UCSR0A`, `FE` и `PE` в `USART_SR`), и они видят break, с которого начинается кадр LIN или
  DMX.
- **`Wire.endTransmission()` возвращает 2**: по этому адресу никто не отвечает. На
  STM32 он возвращает 4, пока SDA или SCL удерживается в LOW: ищите провод на `GND`.

[Осциллограф](/docs/ru/instruments/oscilloscope/) рисует линии обеих
плат на одной временной шкале.
