---
title: STM32
description: "Blue Pill, Black Pill, Nucleo, F4 Discovery y compañía: placas ARM Cortex-M que funcionan en tu navegador."
sidebar:
  badge: PRO
  order: 6
---

Las placas STM32 clásicas, con chip y placa emulados, en tu navegador:

| Placa                            | MCU                              | Núcleo         |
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
entre la F103C8 y la F103CB, entre la F401 y la F411, o entre la F407VE y la F407VG,
están modeladas. Las Nucleo están dibujadas tal como salen de fábrica, puentes de
soldadura incluidos, y la Nucleo-F103RB funciona a los 64 MHz que le configura el core,
no a 72.

## Placa por placa

| Placa                         | LED en la placa                                              | Botón                                                                                                        | `Serial`                                | `Wire` SDA / SCL          |
| ----------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------ | --------------------------------------- | ------------------------- |
| Blue Pill (F103C8, F103CB)    | `PC13`, encendido en bajo                                    | solo reset                                                                                                   | `PA9` TX, `PA10` RX                     | `PB7` / `PB6`             |
| Black Pill (F411, F401)       | `PC13`, encendido en bajo                                    | KEY en `PA0`, bajo al pulsar (`INPUT_PULLUP`)                                                                | `PA9` TX, `PA10` RX                     | `PB7` / `PB6`             |
| STM32F4 Discovery             | `PD12` a `PD15`, encendido en alto                           | B1 en `PA0`, alto al pulsar                                                                                  | `PA2` TX, `PA3` RX                      | `PB7` / `PB8`             |
| Olimex STM32-H405             | `PC12`, encendido en bajo                                    | BUT en `PA0`, bajo al pulsar                                                                                 | `PA0` TX, `PA1` RX                      | `PB7` / `PB6`             |
| Netduino 2 / Plus 2           | `PA10`, encendido en alto                                    | SW1 en `PB11`, alto al pulsar                                                                                | `PA0` TX, `PA1` RX                      | `PB7` / `PB6`             |
| Nucleo-F103RB, F401RE, F411RE | LD2 `PA5` (D13), encendido en alto                           | B1 en `PC13`, bajo al pulsar (pull-up en la placa)                                                           | `PA2` TX, `PA3` RX, hacia el ST-LINK    | `PB9` / `PB8` (D14 / D15) |
| Black F407VE / F407VG         | `LED_D2` `PA6` y `LED_D3` `PA7`, encendidos en bajo          | K0 en `PE4` y K1 en `PE3`, bajo al pulsar (`INPUT_PULLUP`); K_UP en `PA0`, alto al pulsar (`INPUT_PULLDOWN`) | `PA9` TX, `PA10` RX                     | `PB9` / `PB8`             |
| Maple Mini                    | `PB1` (pin 33), encendido en alto                            | BUT en `PB8` (pin 32), alto al pulsar                                                                        | `PA9` TX, `PA10` RX                     | `PB7` / `PB6`             |
| Black Pill F103C8             | `PB12`, encendido en bajo                                    | solo reset                                                                                                   | `PA9` TX, `PA10` RX                     | `PB7` / `PB6`             |
| Feather STM32F405             | rojo en `PC1` (13), encendido en alto; NeoPixel en `PC0` (8) | solo reset                                                                                                   | `PB10` TX, `PB11` RX (los pads TX y RX) | `PB7` / `PB6`             |

SPI está en `PA5` (SCK), `PA6` (MISO) y `PA7` (MOSI), salvo en la F407 negra (`PB3`,
`PB4`, `PB5`, los del zócalo del NRF24L01) y en la Feather (SPI2 en `PB13`, `PB14`,
`PB15`, sus pads SCK, MI y MO). En una Nucleo esos tres son D13 a D11, y SCK hace
parpadear LD2. La lógica es de 3.3 V. `analogRead()` devuelve de 0 a 1023 hasta
`analogReadResolution(12)`. Los pads analógicos son `PA0` a `PA7`, `PB0` y `PB1`
en las placas de tipo pill; esos mismos y `PC0` a `PC5` en las Nucleo, la
Discovery, la F407 negra, la Olimex y las Netduino; `PA0` a `PA7` y `PB0` en la
Maple Mini (`PB1` es su LED); y en la Feather solo A0 a A5 (`PA4` a `PA7`, `PC4`,
`PC5`), los únicos pads que su core lleva al ADC. A0 a A5 son `PA0`, `PA1`, `PA4`,
`PB0`, `PC1`, `PC0` en una Nucleo.

## Qué rompe un sketch aquí, y también en la placa real

- **Las librerías TFT de Adafruit** (ILI9341, ST7735, ST7789): pon CS y RST en un
  pin que el core numera como digital, como `PB12` y `PB10` (11 y 12, `PC3` y
  `PC2`, en la Feather), nunca en uno que numera como analógico. La librería
  guarda CS y RST en un número con signo de 8 bits, que llega hasta 127, el core
  numera sus pines analógicos desde 192, y la librería los toma por "sin pin": CS
  nunca se mueve y la pantalla se queda en negro. D/C puede ir en cualquier sitio.
  Los pines numerados como analógicos son `PA0` a `PA7`, `PB0` y `PB1` en las
  placas de tipo pill, `PA0` a `PA7` y `PB0` en la Maple Mini, A0 a A5 (`PA4` a
  `PA7`, `PC4`, `PC5`) en la Feather, y `PA0` a `PA7`, `PB0`, `PB1` y `PC0` a
  `PC5` en las demás placas (la Nucleo-F103RB numera `PA2` y `PA3` como pines
  digitales 1 y 0).
- **`Keypad.h`** pierde o repite teclas con el core 3.x: sus filas no reciben
  pull-up. Añade al proyecto un archivo `hal_conf_extra.h` con
  `#define INPUT_PULLUP INPUT_PULLUP`.
- **`pulseIn()`** devuelve 0 en los pines 8 a 15 de un puerto (`PB8`...`PB15`) con el
  core 3.x. Para el ECHO de un HC-SR04 usa un pin del 0 al 7 de un puerto, como `PB1` o
  `PA0`.
- **`printf`** no admite flotantes: imprímelos con `Serial.print(x, 2)`.
- **FastLED** no funciona en estas placas: usa **Adafruit NeoPixel**.
- **Un búfer de bytes leído como `uint64_t`, `double` o struct en una dirección
  impar** detiene la placa en `HardFault_Handler`, aquí igual que en el chip: copia
  primero los bytes con `memcpy`.
- En la **Olimex STM32-H405** el botón comparte `PA0` con el TX de `Serial`: un
  sketch que imprime no puede leerlo. `LED_BUILTIN` no existe en la Olimex
  ni en las Netduino: usa el nombre del pin.
- En una **Nucleo** tal como sale de fábrica, los pines D0 y D1 de Arduino no están
  conectados (puentes de soldadura SB62 y SB63 abiertos): `Serial` va al
  ST-LINK, y un cable en `D0` o `D1` no llega a ningún lado. Sus A4 y A5 son `PC1` y
  `PC0`, no I2C. En la **Nucleo-F103RB**, `analogWrite()` en LD2 solo lo enciende y
  apaga: `PA5` no tiene temporizador ahí; la F401RE y la F411RE sí lo atenúan.
- En la **F407 negra**, `D2` y `D3` son los nombres que da el core a los pines 2 y 3
  de Arduino, así que `const int D2 = PA6;` no compila: los LEDs son `LED_D2` y
  `LED_D3`, y se encienden con LOW.
- En la **Black Pill F103C8** el LED es `PB12`, no `PC13`: un sketch de Blue Pill que
  hace parpadear `PC13` lo deja apagado, igual que en la placa real.
- En la **Feather STM32F405**, `Serial` imprime en los pads TX y RX, no en el puerto
  USB-C.
- La **Maple Mini** no tiene cristal de 32.768 kHz: un RTC configurado para funcionar
  con el LSE nunca arranca.

## Lo que el simulador no tiene

- **USB**: `Serial` por USB CDC, `Keyboard` y `Mouse`. `Serial` va por un
  UART, como en la tabla anterior.
- El chip como **esclavo I2C o SPI** de otra placa: enlaza dos placas por UART.
- El acelerómetro, el DAC de audio y el micrófono propios de la Discovery, y las
  ranuras microSD y los chips de flash SPI de la F407 negra y de la Feather.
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
[Netduino 2](/docs/es/boards/reference/stm32-netduino2/) ·
[Nucleo-F103RB](/docs/es/boards/reference/stm32-nucleo-f103rb/) ·
[Nucleo-F401RE](/docs/es/boards/reference/stm32-nucleo-f401re/) ·
[Nucleo-F411RE](/docs/es/boards/reference/stm32-nucleo-f411re/) ·
[Black F407VE](/docs/es/boards/reference/stm32-black-f407ve/) ·
[Black F407VG](/docs/es/boards/reference/stm32-black-f407vg/) ·
[Maple Mini](/docs/es/boards/reference/stm32-maple-mini/) ·
[Black Pill F103C8](/docs/es/boards/reference/stm32-blackpill-f103c8/) ·
[Feather STM32F405](/docs/es/boards/reference/stm32-feather-f405/)
