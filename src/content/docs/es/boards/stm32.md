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

**Lenguaje:** Arduino C++ (el núcleo STM32duino).

![STM32 Blue Pill en el lienzo de Velxio](../../../../assets/docs/boards/stm32-bluepill.png)

## Dónde se ejecuta

La placa se ejecuta en la pestaña de tu navegador, sobre el propio motor STM32 de Velxio, a la
velocidad del propio chip: el firmware es el mismo que acepta una placa real, compilado con el
núcleo `stm32` real de Arduino (STM32duino 3.1.0), así que el código a nivel de registro (llamadas
`HAL_`, acceso directo a periféricos) compila y se comporta como en tu escritorio. GPIO,
interrupciones, temporizadores y PWM, `Servo`, `tone()`, el ADC, el DAC, todos los UART (con RTS y
CTS, LIN breaks y el reloj síncrono), I2C con SMBus, SPI, I2S, CAN, el puerto USB, el RTC,
`EEPROM`, los watchdogs, los modos de suspensión, la unidad de protección de memoria y FreeRTOS
funcionan, y también un [3D World](/docs/es/worlds/overview/). Las placas STM32 son una familia de pago
con tres sesiones de prueba en una cuenta gratuita: consulta
[planes](/docs/es/getting-started/plans/).

Un STM32 también se comunica con otras placas, de cualquier tipo, por UART, I2C y SPI, y
puede ser el esclavo: `Wire.begin(8)`, o `SPI.setSSEL(PA4)` y
`SPI.begin(SPI_PERIPHERAL)`. Consulta
[Placas que se comunican entre sí](/docs/es/circuit-editor/boards-together/).

Elige la variante exacta que tienes: el tamaño de flash, el pinout y las diferencias de reloj
entre la F103C8 y la F103CB, la F401 y la F411, o la F407VE y la F407VG,
están modelados. Las Nucleo se dibujan tal como salen de fábrica, puentes de soldadura
incluidos, y la Nucleo-F103RB funciona a los 64 MHz que el núcleo configura para ella,
no a 72.

## Placa por placa

| Placa                         | LED en la placa                                      | Botón                                                                                                               | `Serial`                                  | `Wire` SDA / SCL          |
| ----------------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- | ------------------------- |
| Blue Pill (F103C8, F103CB)    | `PC13`, encendido en nivel bajo                      | solo reset                                                                                                          | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Black Pill (F411, F401)       | `PC13`, encendido en nivel bajo                      | KEY en `PA0`, bajo al pulsar (`INPUT_PULLUP`)                                                                       | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| STM32F4 Discovery             | `PD12` a `PD15`, encendidos en nivel alto            | B1 en `PA0`, alto al pulsar                                                                                         | `PA2` TX, `PA3` RX                        | `PB7` / `PB8`             |
| Olimex STM32-H405             | `PC12`, encendido en nivel bajo                      | BUT en `PA0`, bajo al pulsar                                                                                        | `PA0` TX, `PA1` RX                        | `PB7` / `PB6`             |
| Netduino 2 / Plus 2           | `PA10`, encendido en nivel alto                      | SW1 en `PB11`, alto al pulsar                                                                                       | `PA0` TX, `PA1` RX                        | `PB7` / `PB6`             |
| Nucleo-F103RB, F401RE, F411RE | LD2 `PA5` (D13), encendido en nivel alto             | B1 en `PC13`, bajo al pulsar (pull-up en la placa)                                                                  | `PA2` TX, `PA3` RX, hacia el ST-LINK      | `PB9` / `PB8` (D14 / D15) |
| Black F407VE / F407VG         | `LED_D2` `PA6` y `LED_D3` `PA7`, encendidos en nivel bajo | K0 en `PE4` y K1 en `PE3`, bajos al pulsar (`INPUT_PULLUP`); K_UP en `PA0`, alto al pulsar (`INPUT_PULLDOWN`) | `PA9` TX, `PA10` RX                       | `PB9` / `PB8`             |
| Maple Mini                    | `PB1` (pin 33), encendido en nivel alto              | BUT en `PB8` (pin 32), alto al pulsar                                                                               | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Black Pill F103C8             | `PB12`, encendido en nivel bajo                      | solo reset                                                                                                          | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Feather STM32F405             | rojo `PC1` (13), encendido en nivel alto; NeoPixel en `PC0` (8) | solo reset                                                                                                          | `PB10` TX, `PB11` RX (los pads TX y RX)   | `PB7` / `PB6`             |

SPI está en `PA5` (SCK), `PA6` (MISO) y `PA7` (MOSI), excepto en la black
F407 (`PB3`, `PB4`, `PB5`, los del zócalo NRF24L01) y en la Feather (SPI2 en
`PB13`, `PB14`, `PB15`, sus pads SCK, MI y MO). En una Nucleo esos tres son
D13 a D11, y SCK hace parpadear LD2. La lógica es de 3.3 V, y de 3.0 V en la Discovery,
donde un diodo sigue al regulador: sus pines HIGH, sus pads `3V3` y la escala completa de su `analogRead()`. `analogRead()` da de 0 a 1023
hasta `analogReadResolution(12)`. Los pads analógicos son `PA0` a `PA7`, `PB0` y
`PB1` en las pills; los mismos y `PC0` a `PC5` en las Nucleo, la Discovery, la
black F407, la Olimex y las Netduino; `PA0` a `PA7` y `PB0` en la Maple
Mini (`PB1` es su LED); y en la Feather solo A0 a A5 (`PA4` a `PA7`, `PC4`,
`PC5`), los únicos pads que su núcleo asigna al ADC. A0 a A5 son `PA0`, `PA1`, `PA4`,
`PB0`, `PC1`, `PC0` en una Nucleo.

## Salidas analógicas

Las placas con un F405, un F407 o un F205 tienen un DAC en `PA4` y `PA5` (A0 y A1 de la
Feather). Ahí `analogWrite()` pone en el pin un voltaje fijo, no un PWM: de 0 a 255 son
de 0 V a 3.3 V (3.0 V en la Discovery), y lo mismo de 0 a 4095 tras
`analogWriteResolution(12)`. Una entrada analógica conectada al cable, de esta placa o
de otra, lee ese voltaje, y también lo leen un chip personalizado y el
[osciloscopio](/docs/es/instruments/oscilloscope/).

La salida está pensada para una carga de 5 kohm o más: para un LED usa otro pin, o pon
un transistor o un amplificador operacional detrás del DAC. Conectado directamente al
DAC, un LED rojo sigue apagado por debajo de unos 1.7 V y brilla poco por encima, aquí
igual que en el banco de trabajo.

## Lo que la propia placa pone en sus pines

- **El pad de reset** (`NRST`, `RST` o `R` en el serigrafiado) funciona: el chip
  permanece en reset mientras el circuito lo mantiene en LOW, sin ninguno de sus pines activado,
  y el sketch se reinicia cuando se suelta. Tiene su propio pull-up, así que un
  botón de reset entre él y `GND` no necesita resistencia.
- **Las resistencias soldadas en la placa** forman parte del circuito: 10 kohm de
  `PA12` a 3.3 V en las Blue Pill, 4.7 kohm en `PB6` y `PB9` de la Discovery,
  10 kohm en `PB6` y `PB7` de la Feather, cuyo I2C no necesita más.
- **El acelerómetro de la Discovery**, un LIS3DSH, responde en `SPI` (`PA5`, `PA6`,
  `PA7`) con CS en `PE3`, INT1 en `PE0` e INT2 en `PE1`. Pulsa **Sensors** (sensores)
  bajo la placa y arrastra el pad Tilt para inclinarla. X apunta al borde izquierdo
  de la placa e Y al borde inferior; tumbada, Z lee 1 g. Una nueva
  muestra se señala en INT1. Su FIFO y sus máquinas de estado no están, así que
  INT2 nunca se mueve. Mantén `PE3` en HIGH mientras otra pieza use `SPI`.
- **La ranura microSD** de la black F407 y la Feather tiene una tarjeta puesta, en
  el SDIO del chip: reloj en `PC12`, comando en `PD2`, datos en `PC8` a `PC11`. No
  hay nada que colocar ni que cablear. Instala la biblioteca **STM32duino STM32SD**,
  que trae FatFs, y llama a `SD.begin()` sin ningún pin; la biblioteca `SD` es para
  un módulo microSD en `SPI`. La tarjeta tiene los archivos de datos del proyecto.
  El botón **Archivos de la tarjeta SD** bajo la placa añade los tuyos y lista lo
  que escribió el sketch. Ejemplo:
  [Un registro en la tarjeta microSD](https://velxio.dev/example/stm32-black-f407ve-microsd).

## El puerto USB

En todas las placas de aquí menos en las Nucleo, el conector USB es el del propio
chip, y Velxio tiene una computadora al otro extremo del cable, que abre el puerto
serie de la placa y la reconoce como teclado y mouse. Lo que un sketch tiene ahí se
elige en el menú **USB support** del Arduino IDE. En Velxio, haz clic derecho en la
placa y abre **Opciones de placa**:

| Opciones de placa            | USB support en el Arduino IDE            | Lo que tiene el sketch                                                   |
| ---------------------------- | ---------------------------------------- | ------------------------------------------------------------------------ |
| Lo que usa el sketch         |                                          | `Keyboard.h` y `Mouse.h`, o `SerialUSB`, si los usa. `Serial` es el UART |
| Ninguno                      | None                                     | Nada en el USB. `Serial` es el UART                                      |
| Puerto serie, como Serial    | CDC (generic 'Serial' supersede U(S)ART) | `Serial` por el USB                                                      |
| Puerto serie, como SerialUSB | CDC (no generic 'Serial')                | `SerialUSB` por el USB. `Serial` es el UART                              |
| Teclado y mouse              | HID (keyboard and mouse)                 | `Keyboard.h` y `Mouse.h`. `Serial` es el UART                            |

Una placa empieza con la primera opción, y el registro de compilación dice cuál tomó.

- **El Monitor serie** es la terminal del puerto USB desde el primer texto que el
  sketch imprime ahí, en ambos sentidos.
- **Lo que el sketch imprime primero se pierde**, como en la placa real. La computadora tarda
  unos 0.15 s desde el inicio de `setup()` en abrir el puerto, y una real suele
  tardar más. `while (!Serial);` lo espera, o `while (!SerialUSB);`.
- **Un teclado o un mouse** no tiene ventana donde escribir aquí. El Monitor serie dice
  lo que hace la placa: `USB keyboard: Hello`, `USB mouse: moved by 20, 10`.
- **`Keyboard.println()`** escribe el texto pero no el Enter con este núcleo: usa
  `Keyboard.write(KEY_RETURN)` después de `Keyboard.print()`.
- **`Mouse`** necesita 10 ms entre dos llamadas. La computadora toma un movimiento cada 8 ms,
  y el núcleo descarta uno que llega mientras otro espera.

En una **Nucleo** el conector es el del ST-LINK, que pasa `Serial`. El
USB del propio chip no tiene conector ahí.

## Sonido por I2S

Las placas F2 y F4 mandan sonido a un **MAX98357A** o a un **PCM5102A** por I2S2 o
I2S3 (la F411 tiene cinco I2S). El core de Arduino no trae ninguna biblioteca para
ello, pero la HAL de ST ya está compilada: llama a `HAL_I2S_Init()` y a
`HAL_I2S_Transmit_DMA()`. Ejemplo:
[Una melodía con una Black Pill y un amplificador](https://velxio.dev/example/stm32-blackpill-i2s-amplifier).

La **Discovery** tiene un DAC propio tras el conector de audio, un CS43L22. El sonido
le llega por I2S3 (MCK `PC7`, CK `PC10`, WS `PA4`, SD `PC12`) y el sketch lo configura
por I2C en la dirección 0x4A (SCL `PB6`, SDA `PB9`). `PD4` es su reset: está en LOW
hasta que el sketch lo pone en HIGH. Lo que suena en el conector sale por el sonido
de tu ordenador. Un DAC retenido en reset, sin reloj maestro, apagado o con las
salidas de auriculares desactivadas no suena, y el monitor serie dice cuál de esas
cosas es. Las placas hasta la MB997-E01 llevan el CS43L22; la más nueva, la MB997-G01,
lleva un WM8904 en 0x1A, que este ejemplo no configura. Ejemplo:
[Una melodía por el conector de audio](https://velxio.dev/example/stm32-f4-discovery-audio).

## Lo que rompe un sketch aquí, y también en la placa real

- **Las librerías TFT de Adafruit** (ILI9341, ST7735, ST7789): pon CS y RST en un pin
  que el núcleo numera como pin digital, como `PB12` y `PB10` (11 y 12, `PC3`
  y `PC2`, en la Feather), nunca en uno que numera como pin analógico. La
  librería guarda CS y RST en un número con signo de 8 bits, que admite hasta 127, el
  núcleo numera sus pines analógicos desde 192 en adelante, y la librería los toma por "sin
  pin": CS nunca se mueve y la pantalla se queda negra. D/C puede ir en cualquier sitio. Los pines
  numerados como analógicos son `PA0` a `PA7`, `PB0` y `PB1` en las pills, `PA0` a
  `PA7` y `PB0` en la Maple Mini, A0 a A5 (`PA4` a `PA7`, `PC4`, `PC5`) en
  la Feather, y `PA0` a `PA7`, `PB0`, `PB1` y `PC0` a `PC5` en las demás
  placas (la Nucleo-F103RB numera `PA2` y `PA3` como pines digitales 1 y 0).
- **`Keypad.h`** pierde o repite teclas con el núcleo 3.x: sus filas no reciben
  pull-up. Añade un archivo `hal_conf_extra.h` al proyecto con
  `#define INPUT_PULLUP INPUT_PULLUP`.
- **`pulseIn()`** devuelve 0 en los pines 8 a 15 de un puerto (`PB8`...`PB15`) con el
  núcleo 3.x. Usa un pin 0 a 7 de un puerto, como `PB1` o `PA0`, para el ECHO de un
  HC-SR04.
- **`printf`** no admite flotantes: imprímelos con `Serial.print(x, 2)`.
- **FastLED** no funciona en estas placas: usa **Adafruit NeoPixel**.
- **Una línea I2C en `GND`** mantiene el bus ocupado, y `Wire.endTransmission()`
  devuelve 4 hasta que se suelta. Busca un cable en el pin equivocado.
- **`Wire` y un SPI en `PB3`, `PB4`, `PB5`** no funcionan juntos en un
  STM32F103 (las Blue Pill, la Black Pill F103C8, la Maple Mini y la
  Nucleo-F103RB). Mientras I2C1 está activo, su señal de alerta ocupa `PB5`: el SPI no
  envía más que unos, y un PWM en `PB5` se queda en HIGH. ST lo dice en la hoja de errata
  del chip (ES096, 2.3.7), y el monitor serie en una línea que empieza por
  `[Velxio]`. Deja el SPI en `PA5`, `PA6`, `PA7`, o pon `Wire` en I2C2 con
  `Wire.setSDA(PB11)` y `Wire.setSCL(PB10)` antes de `Wire.begin()`.
- **Una variable que nunca se asigna** tiene cualquier valor. La memoria de un chip que acaba
  de encenderse contiene ruido, aquí también, y otro ruido en cada Run: una
  variable local o un `malloc()` que el sketch lee antes de escribir da
  algo distinto cada vez. Las variables globales empiezan en 0.
- **Una escritura en la ranura microSD** de la black F407 o la Feather puede fallar
  de vez en cuando, un bloque de 512 bytes entre miles. STM32SD entrega cada bloque
  al chip palabra por palabra, y cuando la interrupción de 1 ms del core cae en las
  primeras, el chip no tiene a tiempo nada que enviar y descarta el bloque.
  `print()` y `write()` devuelven entonces menos de lo que se les dio, y 0 desde ahí,
  hasta que el archivo se vuelve a abrir: mira lo que devuelven, como hace el ejemplo
  de arriba.
- **Un búfer de bytes leído como `uint64_t`, `double` o struct en una dirección
  impar** detiene la placa en `HardFault_Handler`, aquí como en el chip: copia
  los bytes primero con `memcpy`.
- En la **Olimex STM32-H405** el botón comparte `PA0` con el TX de `Serial`: un
  sketch que imprime no puede leerlo. `LED_BUILTIN` no existe en la Olimex
  ni en las Netduino: usa el nombre del pin.
- En una **Nucleo** los pines D0 y D1 de Arduino no están conectados tal como sale la placa
  (puentes de soldadura SB62 y SB63 abiertos): `Serial` va al ST-LINK, y
  un cable en `D0` o `D1` no llega a nada. Sus A4 y A5 son `PC1` y `PC0`,
  no I2C. En la **Nucleo-F103RB** `analogWrite()` en LD2 solo lo enciende y apaga:
  `PA5` no tiene temporizador ahí; la F401RE y la F411RE lo atenúan.
- En la **black F407**, `D2` y `D3` son los nombres del núcleo para los pines 2
  y 3 de Arduino, así que `const int D2 = PA6;` no compila: los LEDs son `LED_D2` y
  `LED_D3`, y se encienden en LOW.
- En la **Black Pill F103C8** el LED es `PB12`, no `PC13`: un sketch de Blue Pill
  que hace parpadear `PC13` lo deja apagado, como en la placa real.
- En la **Feather STM32F405**, `Serial` imprime en los pads TX y RX. Para el
  puerto USB-C, elígelo en **Opciones de placa**.
- La **Maple Mini** no tiene cristal de 32.768 kHz: un RTC configurado para funcionar con el
  LSE nunca arranca.

## Lo que el simulador no tiene

- **Un dispositivo USB de otro tipo** que un puerto serie, un teclado o un mouse. La
  computadora lo configura como a cualquier otro, y después nada se comunica con él.
- **Ethernet, FSMC y la interfaz de cámara**.
- El micrófono de la Discovery, los chips de flash SPI de la black F407 y la Feather,
  y la ranura microSD de la Netduino Plus 2. Un módulo microSD en `SPI` funciona en
  todas las placas.
- Los modos smartcard e IrDA de los UART.
- Una alimentación o un cristal que fallen: el detector de tensión (PVD) lee la alimentación de la placa,
  que nunca cambia, y el sistema de seguridad de reloj no tiene nada que informar.

## Arte de las placas y pinouts

El arte en el lienzo y el mapa completo de pines de cada placa, generados desde el simulador:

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
