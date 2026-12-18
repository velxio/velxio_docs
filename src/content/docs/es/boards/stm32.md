---
title: STM32
description: "Blue Pill, Black Pill, F4 Discovery y compañía: placas ARM Cortex-M que funcionan en tu navegador."
sidebar:
  badge: PRO
  order: 6
---

Las placas STM32 clásicas para aficionados, con chip y placa emulados, en tu navegador:

| Placa                            | MCU                  | Núcleo         |
| -------------------------------- | -------------------- | -------------- |
| **Blue Pill**                    | STM32F103C8 (64 KB)  | Cortex-M3      |
| **Blue Pill F103CB**             | STM32F103CB (128 KB) | Cortex-M3      |
| **Black Pill**                   | STM32F411CE          | Cortex-M4      |
| **Black Pill F401**              | STM32F401CE          | Cortex-M4      |
| **STM32F4 Discovery**            | STM32F407VG          | Cortex-M4      |
| **Olimex STM32-H405**            | STM32F405RG          | Cortex-M4      |
| **Netduino Plus 2 / Netduino 2** | STM32F405 / F205     | Cortex-M4 / M3 |

**Lenguaje:** Arduino C++ (el core STM32duino).

![STM32 Blue Pill en el lienzo de Velxio](../../../../assets/docs/boards/stm32-bluepill.png)

## Dónde se ejecuta

La placa se ejecuta en la pestaña de tu navegador, sobre el propio motor STM32 de Velxio, a la
velocidad del chip: el firmware es el mismo que acepta una placa real, compilado con el
core `stm32` real de Arduino (STM32duino 3.1.0), así que el código a nivel de registro (llamadas
`HAL_`, acceso directo a periféricos) compila y se comporta como en tu escritorio. GPIO,
interrupciones, temporizadores y PWM, `Servo`, `tone()`, el ADC, todos los UART, I2C,
SPI, el RTC, `EEPROM`, los watchdogs, los modos de suspensión y FreeRTOS funcionan, y
también un [3D World](/docs/es/worlds/overview/). Las placas STM32 son una familia de pago
con tres sesiones de prueba en una cuenta gratuita: consulta
[planes](/docs/es/getting-started/plans/).

Elige la variante exacta que tienes: las diferencias de tamaño de flash, pinout y reloj
entre la F103C8 y la F103CB, o entre la F401 y la F411, están modeladas.

## Placa por placa

| Placa                      | LED en la placa                 | Botón                                           | `Serial`            | `Wire` SDA / SCL |
| -------------------------- | ------------------------------- | ----------------------------------------------- | ------------------- | ---------------- |
| Blue Pill (F103C8, F103CB) | `PC13`, encendido en bajo       | solo reset                                      | `PA9` TX, `PA10` RX | `PB7` / `PB6`    |
| Black Pill (F411, F401)    | `PC13`, encendido en bajo       | KEY en `PA0`, bajo al pulsar (`INPUT_PULLUP`)   | `PA9` TX, `PA10` RX | `PB7` / `PB6`    |
| STM32F4 Discovery          | `PD12` a `PD15`, encendido en alto | B1 en `PA0`, alto al pulsar                  | `PA2` TX, `PA3` RX  | `PB7` / `PB8`    |
| Olimex STM32-H405          | `PC12`, encendido en bajo       | BUT en `PA0`, bajo al pulsar                    | `PA0` TX, `PA1` RX  | `PB7` / `PB6`    |
| Netduino 2 / Plus 2        | `PA10`, encendido en alto       | SW1 en `PB11`, alto al pulsar                   | `PA0` TX, `PA1` RX  | `PB7` / `PB6`    |

SPI está en `PA5` (SCK), `PA6` (MISO) y `PA7` (MOSI) en todas las placas. La lógica es
de 3.3 V. `analogRead()` devuelve de 0 a 1023 hasta `analogReadResolution(12)`; los
pads analógicos son `PA0` a `PA7`, `PB0` y `PB1`, además de `PC0` a `PC5` en la
Discovery, la Olimex y las Netduino.

## Qué rompe un sketch aquí, y también en la placa real

- **Las librerías TFT de Adafruit** (ILI9341, ST7735, ST7789): pon CS y RST en un
  pad digital normal como `PB12` y `PB10`, nunca en `PA0` a `PA7`, `PB0`
  o `PB1`. La librería guarda esos pines en un número con signo de 8 bits, el core
  numera los pads analógicos por encima de 127, y la librería los toma por "sin pin":
  CS nunca se mueve y la pantalla se queda en negro. D/C puede ir en cualquier sitio.
- **`Keypad.h`** pierde o repite teclas con el core 3.x: sus filas no reciben
  pull-up. Añade al proyecto un archivo `hal_conf_extra.h` con
  `#define INPUT_PULLUP INPUT_PULLUP`.
- **`pulseIn()`** devuelve 0 en los pines 8 a 15 de un puerto (`PB8`...`PB15`) con el
  core 3.x. Usa `PB1` o `PA0` para el ECHO de un HC-SR04.
- **`printf`** no admite flotantes: imprímelos con `Serial.print(x, 2)`.
- **FastLED** no funciona en estas placas: usa **Adafruit NeoPixel**.
- **Un búfer de bytes leído como `uint64_t`, `double` o struct en una dirección
  impar** detiene la placa en `HardFault_Handler`, aquí igual que en el chip: copia
  primero los bytes con `memcpy`.
- En la **Olimex STM32-H405** el botón comparte `PA0` con el TX de `Serial`: un
  sketch que imprime no puede leerlo. `LED_BUILTIN` no existe en la Olimex
  ni en las Netduino: usa el nombre del pin.

## Lo que el simulador no tiene

- **USB**: `Serial` por USB CDC, `Keyboard` y `Mouse`. `Serial` va por un
  UART, como en la tabla anterior.
- El chip como **esclavo I2C o SPI** de otra placa: enlaza dos placas por UART.
- El acelerómetro, el DAC de audio y el micrófono propios de la Discovery.
- Los modos multi-ADC y las entradas de tamper y time-stamp del RTC.

## Arte de las placas y pinouts

El arte en el lienzo y el mapa de pines completo de cada placa, generados desde el simulador:

[Blue Pill F103C8](/docs/es/boards/reference/stm32-bluepill/) ·
[Blue Pill F103CB](/docs/es/boards/reference/stm32-bluepill-f103cb/) ·
[Black Pill F411CE](/docs/es/boards/reference/stm32-blackpill/) ·
[Black Pill F401CE](/docs/es/boards/reference/stm32-blackpill-f401/) ·
[F4 Discovery](/docs/es/boards/reference/stm32-f4-discovery/) ·
[Olimex H405](/docs/es/boards/reference/stm32-olimex-h405/) ·
[Netduino Plus 2](/docs/es/boards/reference/stm32-netduino-plus2/) ·
[Netduino 2](/docs/es/boards/reference/stm32-netduino2/)
