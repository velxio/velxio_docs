---
title: STM32
description: Blue Pill, Black Pill, F4 Discovery e simili — schede ARM Cortex-M che girano nel tuo browser.
sidebar:
  badge: PRO
  order: 6
---

Le classiche schede STM32 per hobbisti, con chip e scheda emulati, nel tuo browser:

| Scheda                           | MCU                  | Core           |
| -------------------------------- | -------------------- | -------------- |
| **Blue Pill**                    | STM32F103C8 (64 KB)  | Cortex-M3      |
| **Blue Pill F103CB**             | STM32F103CB (128 KB) | Cortex-M3      |
| **Black Pill**                   | STM32F411CE          | Cortex-M4      |
| **Black Pill F401**              | STM32F401CE          | Cortex-M4      |
| **STM32F4 Discovery**            | STM32F407VG          | Cortex-M4      |
| **Olimex STM32-H405**            | STM32F405RG          | Cortex-M4      |
| **Netduino Plus 2 / Netduino 2** | STM32F405 / F205     | Cortex-M4 / M3 |

**Linguaggio:** Arduino C++ (il core STM32duino).

![STM32 Blue Pill sulla tela di Velxio](../../../../assets/docs/boards/stm32-bluepill.png)

## Dove gira

La scheda gira nella scheda del tuo browser, sul motore STM32 proprietario di Velxio, alla
velocità del chip stesso: il firmware è quello che accetta una scheda reale, compilato con il
vero core Arduino `stm32` (STM32duino 3.1.0), quindi il codice a livello di registro (chiamate
`HAL_`, accesso diretto ai periferici) viene compilato e si comporta come sulla tua scrivania. GPIO,
interrupt, timer e PWM, `Servo`, `tone()`, l'ADC, ogni UART, I2C,
SPI, l'RTC, `EEPROM`, i watchdog, le modalità di sleep e FreeRTOS funzionano, e
così anche un [3D World](/docs/it/worlds/overview/). Le schede STM32 sono una famiglia a pagamento
con tre sessioni di prova su un account gratuito: vedi
[i piani](/docs/it/getting-started/plans/).

Scegli la variante esatta che possiedi: dimensione della flash, pinout e differenze di clock
tra F103C8 e F103CB, o tra F401 e F411, sono modellati.

## Scheda per scheda

| Scheda                     | LED sulla scheda                | Pulsante                                        | `Serial`            | `Wire` SDA / SCL |
| -------------------------- | ------------------------------- | ----------------------------------------------- | ------------------- | ---------------- |
| Blue Pill (F103C8, F103CB) | `PC13`, acceso quando basso     | solo reset                                      | `PA9` TX, `PA10` RX | `PB7` / `PB6`    |
| Black Pill (F411, F401)    | `PC13`, acceso quando basso     | KEY su `PA0`, basso quando premuto (`INPUT_PULLUP`) | `PA9` TX, `PA10` RX | `PB7` / `PB6`    |
| STM32F4 Discovery          | `PD12` a `PD15`, acceso quando alto | B1 su `PA0`, alto quando premuto                  | `PA2` TX, `PA3` RX  | `PB7` / `PB8`    |
| Olimex STM32-H405          | `PC12`, acceso quando basso     | BUT su `PA0`, basso quando premuto              | `PA0` TX, `PA1` RX  | `PB7` / `PB6`    |
| Netduino 2 / Plus 2        | `PA10`, acceso quando alto      | SW1 su `PB11`, alto quando premuto                | `PA0` TX, `PA1` RX  | `PB7` / `PB6`    |

Lo SPI è su `PA5` (SCK), `PA6` (MISO) e `PA7` (MOSI) su ogni scheda. La logica è
3.3 V. `analogRead()` restituisce da 0 a 1023 finché non si usa `analogReadResolution(12)`; i
pad analogici sono `PA0` a `PA7`, `PB0` e `PB1`, più `PC0` a `PC5` sulla
Discovery, sull'Olimex e sui Netduino.

## Cosa rompe uno sketch qui, e anche sulla scheda reale

- **Le librerie Adafruit TFT** (ILI9341, ST7735, ST7789): metti CS e RST su un
  pad digitale semplice come `PB12` e `PB10`, mai su `PA0` a `PA7`, `PB0`
  o `PB1`. La libreria tiene quei pin in un numero con segno a 8 bit, il core
  numera i pad analogici oltre 127, e la libreria li interpreta come "nessun pin":
  CS non si muove mai e lo schermo resta nero. D/C può andare ovunque.
- **`Keypad.h`** salta o ripete tasti con il core 3.x: le sue righe non hanno
  pull-up. Aggiungi un file `hal_conf_extra.h` al progetto con
  `#define INPUT_PULLUP INPUT_PULLUP`.
- **`pulseIn()`** restituisce 0 sui pin da 8 a 15 di una porta (`PB8`...`PB15`) con il
  core 3.x. Usa `PB1` o `PA0` per l'ECHO di un HC-SR04.
- **`printf`** non gestisce i float: stampali con `Serial.print(x, 2)`.
- **FastLED** non funziona su queste schede: usa **Adafruit NeoPixel**.
- **Un buffer di byte letto come `uint64_t`, `double` o struct a un indirizzo
  dispari** blocca la scheda in `HardFault_Handler`, qui come sul chip: copia
  prima i byte con `memcpy`.
- Sull'**Olimex STM32-H405** il pulsante condivide `PA0` con il TX di `Serial`: uno
  sketch che stampa non può leggerlo. `LED_BUILTIN` non esiste sull'Olimex
  né sui Netduino: usa il nome del pin.

## Cosa non ha il simulatore

- **USB**: `Serial` su USB CDC, `Keyboard` e `Mouse`. `Serial` è su una
  UART, come nella tabella sopra.
- Il chip come **slave I2C o SPI** di un'altra scheda: collega due schede via UART.
- L'accelerometro, il DAC audio e il microfono della Discovery.
- Le modalità multi-ADC e gli ingressi tamper e time-stamp dell'RTC.

## Grafica delle schede e pinout

La grafica sulla tela e la mappa completa dei pin di ogni scheda, generate dal simulatore:

[Blue Pill F103C8](/docs/it/boards/reference/stm32-bluepill/) ·
[Blue Pill F103CB](/docs/it/boards/reference/stm32-bluepill-f103cb/) ·
[Black Pill F411CE](/docs/it/boards/reference/stm32-blackpill/) ·
[Black Pill F401CE](/docs/it/boards/reference/stm32-blackpill-f401/) ·
[F4 Discovery](/docs/it/boards/reference/stm32-f4-discovery/) ·
[Olimex H405](/docs/it/boards/reference/stm32-olimex-h405/) ·
[Netduino Plus 2](/docs/it/boards/reference/stm32-netduino-plus2/) ·
[Netduino 2](/docs/it/boards/reference/stm32-netduino2/)
