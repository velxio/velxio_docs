---
title: STM32
description: Blue Pill, Black Pill, F4 Discovery и компания — платы ARM Cortex-M, которые работают в вашем браузере.
sidebar:
  badge: PRO
  order: 6
---

Классические платы STM32 для любителей, с эмуляцией чипа и платы, прямо в вашем браузере:

| Плата                            | MCU                  | Ядро           |
| -------------------------------- | -------------------- | -------------- |
| **Blue Pill**                    | STM32F103C8 (64 KB)  | Cortex-M3      |
| **Blue Pill F103CB**             | STM32F103CB (128 KB) | Cortex-M3      |
| **Black Pill**                   | STM32F411CE          | Cortex-M4      |
| **Black Pill F401**              | STM32F401CE          | Cortex-M4      |
| **STM32F4 Discovery**            | STM32F407VG          | Cortex-M4      |
| **Olimex STM32-H405**            | STM32F405RG          | Cortex-M4      |
| **Netduino Plus 2 / Netduino 2** | STM32F405 / F205     | Cortex-M4 / M3 |

**Язык:** Arduino C++ (ядро STM32duino).

![STM32 Blue Pill на холсте Velxio](../../../../assets/docs/boards/stm32-bluepill.png)

## Где это работает

Плата работает во вкладке вашего браузера, на собственном движке STM32 от Velxio, на
родной частоте чипа: прошивка та же, что принимает реальная плата, собранная с
настоящим ядром Arduino `stm32` (STM32duino 3.1.0), поэтому код уровня регистров (вызовы
`HAL_`, прямой доступ к периферии) собирается и ведёт себя так же, как на вашем столе. GPIO,
прерывания, таймеры и PWM, `Servo`, `tone()`, АЦП, все UART, I2C,
SPI, RTC, `EEPROM`, сторожевые таймеры, режимы сна и FreeRTOS работают, а
также работает [3D World](/docs/ru/worlds/overview/). Платы STM32 относятся к платному семейству
с тремя пробными сессиями на бесплатном аккаунте: см.
[тарифы](/docs/ru/getting-started/plans/).

Выбирайте именно тот вариант, который у вас есть: различия в размере флеш-памяти, распиновке и тактировании
между F103C8 и F103CB, а также между F401 и F411 смоделированы.

## Плата за платой

| Плата                      | Светодиод на плате              | Кнопка                                          | `Serial`            | `Wire` SDA / SCL |
| -------------------------- | ------------------------------- | ----------------------------------------------- | ------------------- | ---------------- |
| Blue Pill (F103C8, F103CB) | `PC13`, горит при низком уровне | только сброс                                    | `PA9` TX, `PA10` RX | `PB7` / `PB6`    |
| Black Pill (F411, F401)    | `PC13`, горит при низком уровне | KEY на `PA0`, низкий уровень при нажатии (`INPUT_PULLUP`) | `PA9` TX, `PA10` RX | `PB7` / `PB6`    |
| STM32F4 Discovery          | `PD12` до `PD15`, горят при высоком уровне | B1 на `PA0`, высокий уровень при нажатии                  | `PA2` TX, `PA3` RX  | `PB7` / `PB8`    |
| Olimex STM32-H405          | `PC12`, горит при низком уровне | BUT на `PA0`, низкий уровень при нажатии                  | `PA0` TX, `PA1` RX  | `PB7` / `PB6`    |
| Netduino 2 / Plus 2        | `PA10`, горит при высоком уровне           | SW1 на `PB11`, высокий уровень при нажатии                | `PA0` TX, `PA1` RX  | `PB7` / `PB6`    |

SPI находится на `PA5` (SCK), `PA6` (MISO) и `PA7` (MOSI) на всех платах. Логика
3.3 В. `analogRead()` возвращает от 0 до 1023, пока не вызван `analogReadResolution(12)`;
аналоговые выводы: `PA0` до `PA7`, `PB0` и `PB1`, плюс `PC0` до `PC5` на
Discovery, Olimex и Netduino.

## Что ломает скетч здесь, а также на реальной плате

- **Библиотеки Adafruit TFT** (ILI9341, ST7735, ST7789): размещайте CS и RST на
  обычном цифровом выводе, например `PB12` и `PB10`, никогда на `PA0` до `PA7`, `PB0`
  или `PB1`. Библиотека хранит эти выводы в 8-битном знаковом числе, ядро
  нумерует аналоговые выводы выше 127, и библиотека принимает их за "нет вывода":
  CS никогда не переключается, и экран остаётся чёрным. D/C можно ставить куда угодно.
- **`Keypad.h`** пропускает или повторяет нажатия клавиш с ядром 3.x: её строки не получают
  подтяжку. Добавьте в проект файл `hal_conf_extra.h` с
  `#define INPUT_PULLUP INPUT_PULLUP`.
- **`pulseIn()`** возвращает 0 на выводах с 8 по 15 порта (`PB8`...`PB15`) с
  ядром 3.x. Используйте `PB1` или `PA0` для ECHO у HC-SR04.
- **`printf`** не поддерживает числа с плавающей точкой: выводите их через `Serial.print(x, 2)`.
- **FastLED** не работает на этих платах: используйте **Adafruit NeoPixel**.
- **Буфер байтов, читаемый как `uint64_t`, `double` или структура по нечётному
  адресу**, останавливает плату в `HardFault_Handler`, здесь так же, как на чипе: сначала
  скопируйте байты через `memcpy`.
- На **Olimex STM32-H405** кнопка делит `PA0` с TX у `Serial`: скетч,
  который печатает, не может её прочитать. `LED_BUILTIN` не существует на Olimex
  и Netduino: используйте имя вывода.

## Чего в симуляторе нет

- **USB**: `Serial` через USB CDC, `Keyboard` и `Mouse`. `Serial` находится на
  UART, как в таблице выше.
- Чип в роли **I2C- или SPI-ведомого** другой платы: связывайте две платы по UART.
- Собственные акселерометр, аудио ЦАП и микрофон Discovery.
- Многоканальные режимы АЦП, а также входы tamper и time-stamp у RTC.

## Изображения плат и распиновка

Изображение каждой платы на холсте и полная карта выводов, сгенерированные симулятором:

[Blue Pill F103C8](/docs/ru/boards/reference/stm32-bluepill/) ·
[Blue Pill F103CB](/docs/ru/boards/reference/stm32-bluepill-f103cb/) ·
[Black Pill F411CE](/docs/ru/boards/reference/stm32-blackpill/) ·
[Black Pill F401CE](/docs/ru/boards/reference/stm32-blackpill-f401/) ·
[F4 Discovery](/docs/ru/boards/reference/stm32-f4-discovery/) ·
[Olimex H405](/docs/ru/boards/reference/stm32-olimex-h405/) ·
[Netduino Plus 2](/docs/ru/boards/reference/stm32-netduino-plus2/) ·
[Netduino 2](/docs/ru/boards/reference/stm32-netduino2/)
