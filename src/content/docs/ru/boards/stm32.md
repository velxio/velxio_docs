---
title: STM32
description: "Blue Pill, Black Pill, Nucleo, F4 Discovery и компания: платы ARM Cortex-M, которые работают в вашем браузере."
sidebar:
  badge: PRO
  order: 6
---

Классические платы STM32, эмулируемые чип и плата, в вашем браузере:

| Плата                            | MCU                              | Ядро           |
| -------------------------------- | -------------------------------- | -------------- |
| **Blue Pill**                    | STM32F103C8 (64 KB)              | Cortex-M3      |
| **Blue Pill F103CB**             | STM32F103CB (128 KB)             | Cortex-M3      |
| **Black Pill**                   | STM32F411CE                      | Cortex-M4      |
| **Black Pill F401**              | STM32F401CE                      | Cortex-M4      |
| **STM32F4 Discovery**            | STM32F407VG                      | Cortex-M4      |
| **Olimex STM32-H405**            | STM32F405RG                      | Cortex-M4      |
| **Netduino Plus 2 / Netduino 2** | STM32F405 / F205                 | Cortex-M4 / M3 |
| **Nucleo-F103RB**                | STM32F103RB (128 KB)             | Cortex-M3      |
| **Nucleo-F401RE**                | STM32F401RE                      | Cortex-M4      |
| **Nucleo-F411RE**                | STM32F411RE                      | Cortex-M4      |
| **Black F407VE / F407VG**        | STM32F407VE (512 KB) / VG (1 MB) | Cortex-M4      |
| **Maple Mini**                   | STM32F103CB (128 KB)             | Cortex-M3      |
| **Black Pill F103C8**            | STM32F103C8 (64 KB)              | Cortex-M3      |
| **Adafruit Feather STM32F405**   | STM32F405RG                      | Cortex-M4      |

**Язык:** Arduino C++ (ядро STM32duino).

![STM32 Blue Pill на холсте Velxio](../../../../assets/docs/boards/stm32-bluepill.png)

## Где это работает

Плата работает во вкладке вашего браузера, на собственном движке STM32 от Velxio, на
собственной частоте чипа: прошивка та же, что принимает реальная плата, собранная с
настоящим ядром Arduino `stm32` (STM32duino 3.1.0), поэтому код уровня регистров (вызовы
`HAL_`, прямой доступ к периферии) собирается и ведёт себя так же, как на вашем столе. GPIO,
прерывания, таймеры и PWM, `Servo`, `tone()`, АЦП, все UART, I2C,
SPI, CAN, RTC, `EEPROM`, сторожевые таймеры, режимы сна и FreeRTOS работают,
как и [3D World](/docs/ru/worlds/overview/). Платы STM32 относятся к платному семейству
с тремя пробными сессиями на бесплатном аккаунте: см.
[тарифы](/docs/ru/getting-started/plans/).

STM32 также общается с другими платами, любого типа, по UART, I2C и SPI, и
может быть ведомым: `Wire.begin(8)`, или `SPI.setSSEL(PA4)` и
`SPI.begin(SPI_PERIPHERAL)`. См.
[Платы, которые общаются друг с другом](/docs/ru/circuit-editor/boards-together/).

Выберите точный вариант, который у вас есть: различия в размере флеш-памяти, распиновке и тактировании
между F103C8 и F103CB, F401 и F411, или F407VE и F407VG,
смоделированы. Nucleo нарисованы такими, какими выходят с завода, включая перемычки
пайкой, а Nucleo-F103RB работает на 64 МГц, которые настраивает для него ядро,
а не на 72.

## Плата за платой

| Плата                         | Светодиод на плате                                   | Кнопка                                                                                                              | `Serial`                                  | `Wire` SDA / SCL          |
| ----------------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- | ------------------------- |
| Blue Pill (F103C8, F103CB)    | `PC13`, горит при низком уровне                      | только сброс                                                                                                        | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Black Pill (F411, F401)       | `PC13`, горит при низком уровне                      | KEY на `PA0`, низкий уровень при нажатии (`INPUT_PULLUP`)                                                           | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| STM32F4 Discovery             | `PD12` до `PD15`, горят при высоком уровне           | B1 на `PA0`, высокий уровень при нажатии                                                                            | `PA2` TX, `PA3` RX                        | `PB7` / `PB8`             |
| Olimex STM32-H405             | `PC12`, горит при низком уровне                      | BUT на `PA0`, низкий уровень при нажатии                                                                            | `PA0` TX, `PA1` RX                        | `PB7` / `PB6`             |
| Netduino 2 / Plus 2           | `PA10`, горит при высоком уровне                     | SW1 на `PB11`, высокий уровень при нажатии                                                                          | `PA0` TX, `PA1` RX                        | `PB7` / `PB6`             |
| Nucleo-F103RB, F401RE, F411RE | LD2 `PA5` (D13), горит при высоком уровне            | B1 на `PC13`, низкий уровень при нажатии (подтяжка на плате)                                                        | `PA2` TX, `PA3` RX, к ST-LINK             | `PB9` / `PB8` (D14 / D15) |
| Black F407VE / F407VG         | `LED_D2` `PA6` и `LED_D3` `PA7`, горят при низком уровне | K0 на `PE4` и K1 на `PE3`, низкий уровень при нажатии (`INPUT_PULLUP`); K_UP на `PA0`, высокий уровень при нажатии (`INPUT_PULLDOWN`) | `PA9` TX, `PA10` RX                       | `PB9` / `PB8`             |
| Maple Mini                    | `PB1` (вывод 33), горит при высоком уровне           | BUT на `PB8` (вывод 32), высокий уровень при нажатии                                                                | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Black Pill F103C8             | `PB12`, горит при низком уровне                      | только сброс                                                                                                        | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Feather STM32F405             | красный `PC1` (13), горит при высоком уровне; NeoPixel на `PC0` (8) | только сброс                                                                                                        | `PB10` TX, `PB11` RX (контактные площадки TX и RX) | `PB7` / `PB6`             |

SPI находится на `PA5` (SCK), `PA6` (MISO) и `PA7` (MOSI), кроме чёрной
F407 (`PB3`, `PB4`, `PB5`, разъём NRF24L01) и Feather (SPI2 на
`PB13`, `PB14`, `PB15`, его площадки SCK, MI и MO). На Nucleo эти три это
D13 до D11, а SCK мигает LD2. Логика 3,3 В, и 3,0 В на Discovery,
где за регулятором стоит диод: его выводы HIGH, его площадки `3V3` и полная
шкала его `analogRead()`. `analogRead()` даёт от 0 до 1023,
пока не вызван `analogReadResolution(12)`. Аналоговые площадки это `PA0` до `PA7`, `PB0` и
`PB1` на pill-платах; те же и `PC0` до `PC5` на Nucleo, Discovery,
чёрной F407, Olimex и Netduino; `PA0` до `PA7` и `PB0` на Maple
Mini (`PB1` это его светодиод); а на Feather только A0 до A5 (`PA4` до `PA7`, `PC4`,
`PC5`), единственные площадки, которые его ядро отображает на АЦП. A0 до A5 это `PA0`, `PA1`, `PA4`,
`PB0`, `PC1`, `PC0` на Nucleo.

## Что сама плата подаёт на свои выводы

- **Площадка сброса** (`NRST`, `RST` или `R` на шелкографии) работает: чип
  остаётся в сбросе, пока схема удерживает её на LOW, ни один из его выводов не управляется,
  и скетч запускается заново, когда её отпускают. У неё своя подтяжка, поэтому
  кнопке сброса между ней и `GND` резистор не нужен.
- **Резисторы, припаянные на плате**, являются частью схемы: 10 кОм от
  `PA12` до 3,3 В на Blue Pill, 4,7 кОм на `PB6` и `PB9` у Discovery,
  10 кОм на `PB6` и `PB7` у Feather, чьему I2C больше ничего не нужно.
- **Акселерометр Discovery**, LIS3DSH, отвечает на `SPI` (`PA5`, `PA6`,
  `PA7`) с CS на `PE3`, INT1 на `PE0` и INT2 на `PE1`. Нажмите **Sensors**
  под платой и перетащите площадку Tilt, чтобы наклонить её. X указывает на левый
  край платы, а Y на нижний; в горизонтальном положении Z показывает 1 g. Новый
  отсчёт сигнализируется на INT1. Его FIFO и конечных автоматов здесь нет, поэтому
  INT2 никогда не меняется. Держите `PE3` на HIGH, пока `SPI` использует другая деталь.

## Что ломает скетч здесь, и на реальной плате тоже

- **Библиотеки Adafruit TFT** (ILI9341, ST7735, ST7789): ставьте CS и RST на вывод,
  который ядро нумерует как цифровой, например `PB12` и `PB10` (11 и 12, `PC3`
  и `PC2`, на Feather), никогда на тот, который оно нумерует как аналоговый.
  Библиотека хранит CS и RST в 8-битном знаковом числе, которое вмещает до 127,
  ядро нумерует свои аналоговые выводы от 192 и выше, и библиотека принимает их за "нет
  вывода": CS никогда не меняется, и экран остаётся чёрным. D/C может идти куда угодно. Выводы,
  нумеруемые как аналоговые, это `PA0` до `PA7`, `PB0` и `PB1` на pill-платах, `PA0` до
  `PA7` и `PB0` на Maple Mini, A0 до A5 (`PA4` до `PA7`, `PC4`, `PC5`) на
  Feather, и `PA0` до `PA7`, `PB0`, `PB1` и `PC0` до `PC5` на остальных
  платах (Nucleo-F103RB нумерует `PA2` и `PA3` как цифровые выводы 1 и 0).
- **`Keypad.h`** пропускает или повторяет клавиши с ядром 3.x: его строки не получают
  подтяжку. Добавьте в проект файл `hal_conf_extra.h` с
  `#define INPUT_PULLUP INPUT_PULLUP`.
- **`pulseIn()`** возвращает 0 на выводах 8 до 15 порта (`PB8`...`PB15`) с
  ядром 3.x. Используйте вывод 0 до 7 порта, например `PB1` или `PA0`, для
  ECHO у HC-SR04.
- **`printf`** не поддерживает числа с плавающей точкой: печатайте их через `Serial.print(x, 2)`.
- **FastLED** не работает на этих платах: используйте **Adafruit NeoPixel**.
- **Линия I2C на `GND`** держит шину занятой, и `Wire.endTransmission()`
  возвращает 4, пока её не отпустят. Ищите провод не на том выводе.
- **Буфер байтов, читаемый как `uint64_t`, `double` или структура по нечётному
  адресу**, останавливает плату в `HardFault_Handler`, здесь как и на чипе: сначала
  скопируйте байты через `memcpy`.
- На **Olimex STM32-H405** кнопка делит `PA0` с TX у `Serial`: скетч,
  который печатает, не может её прочитать. `LED_BUILTIN` не существует на Olimex
  или Netduino: используйте имя вывода.
- На **Nucleo** выводы Arduino D0 и D1 не подключены так, как плата
  выходит с завода (перемычки пайкой SB62 и SB63 разомкнуты): `Serial` идёт к ST-LINK, а
  провод на `D0` или `D1` никуда не доходит. Его A4 и A5 это `PC1` и `PC0`,
  не I2C. На **Nucleo-F103RB** `analogWrite()` на LD2 только включает и выключает его:
  у `PA5` там нет таймера; F401RE и F411RE регулируют его яркость.
- На **чёрной F407** `D2` и `D3` это имена ядра для выводов Arduino 2
  и 3, поэтому `const int D2 = PA6;` не компилируется: светодиоды это `LED_D2` и
  `LED_D3`, и они горят при LOW.
- На **Black Pill F103C8** светодиод это `PB12`, а не `PC13`: скетч для Blue Pill,
  который мигает `PC13`, оставляет его тёмным, как и на реальной плате.
- На **Feather STM32F405** `Serial` печатает на площадки TX и RX, а не на
  порт USB-C.
- У **Maple Mini** нет кварца 32,768 кГц: RTC, настроенный работать от
  LSE, никогда не запускается.

## Чего в симуляторе нет

- **USB**: `Serial` через USB CDC, `Keyboard` и `Mouse`. `Serial` идёт через
  UART, как в таблице выше.
- **I2S, SDIO, Ethernet, FSMC и интерфейс камеры**, а значит и слоты microSD
  у чёрной F407 и Feather, и аудио ЦАП и микрофон Discovery. Модуль microSD
  на `SPI` работает.
- Микросхемы SPI-флеш у чёрной F407 и Feather.
- Режимы LIN, smartcard, IrDA и синхронный у UART, а также RTS / CTS.
- Детектор напряжения питания (PVD) и систему контроля тактирования.

## Изображения плат и распиновки

Изображение каждой платы на холсте и полная карта выводов, сгенерированные симулятором:

[Blue Pill F103C8](/docs/ru/boards/reference/stm32-bluepill/) ·
[Blue Pill F103CB](/docs/ru/boards/reference/stm32-bluepill-f103cb/) ·
[Black Pill F411CE](/docs/ru/boards/reference/stm32-blackpill/) ·
[Black Pill F401CE](/docs/ru/boards/reference/stm32-blackpill-f401/) ·
[F4 Discovery](/docs/ru/boards/reference/stm32-f4-discovery/) ·
[Olimex H405](/docs/ru/boards/reference/stm32-olimex-h405/) ·
[Netduino Plus 2](/docs/ru/boards/reference/stm32-netduino-plus2/) ·
[Netduino 2](/docs/ru/boards/reference/stm32-netduino2/) ·
[Nucleo-F103RB](/docs/ru/boards/reference/stm32-nucleo-f103rb/) ·
[Nucleo-F401RE](/docs/ru/boards/reference/stm32-nucleo-f401re/) ·
[Nucleo-F411RE](/docs/ru/boards/reference/stm32-nucleo-f411re/) ·
[Black F407VE](/docs/ru/boards/reference/stm32-black-f407ve/) ·
[Black F407VG](/docs/ru/boards/reference/stm32-black-f407vg/) ·
[Maple Mini](/docs/ru/boards/reference/stm32-maple-mini/) ·
[Black Pill F103C8](/docs/ru/boards/reference/stm32-blackpill-f103c8/) ·
[Feather STM32F405](/docs/ru/boards/reference/stm32-feather-f405/)
