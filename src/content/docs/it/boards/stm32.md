---
title: STM32
description: "Blue Pill, Black Pill, Nucleo, F4 Discovery e simili: schede ARM Cortex-M che girano nel tuo browser."
sidebar:
  badge: PRO
  order: 6
---

Le classiche schede STM32, con chip e scheda emulati, nel tuo browser:

| Scheda                           | MCU                              | Core           |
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
tra F103C8 e F103CB, tra F401 e F411, o tra F407VE e F407VG, sono modellati. Le Nucleo
sono disegnate come escono dalla fabbrica, ponticelli a saldare compresi, e la
Nucleo-F103RB gira ai 64 MHz che il core imposta per lei, non a 72.

## Scheda per scheda

| Scheda                        | LED sulla scheda                                               | Pulsante                                                                                                                | `Serial`                             | `Wire` SDA / SCL          |
| ----------------------------- | -------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- | ------------------------------------ | ------------------------- |
| Blue Pill (F103C8, F103CB)    | `PC13`, acceso quando basso                                    | solo reset                                                                                                              | `PA9` TX, `PA10` RX                  | `PB7` / `PB6`             |
| Black Pill (F411, F401)       | `PC13`, acceso quando basso                                    | KEY su `PA0`, basso quando premuto (`INPUT_PULLUP`)                                                                     | `PA9` TX, `PA10` RX                  | `PB7` / `PB6`             |
| STM32F4 Discovery             | `PD12` a `PD15`, acceso quando alto                            | B1 su `PA0`, alto quando premuto                                                                                        | `PA2` TX, `PA3` RX                   | `PB7` / `PB8`             |
| Olimex STM32-H405             | `PC12`, acceso quando basso                                    | BUT su `PA0`, basso quando premuto                                                                                      | `PA0` TX, `PA1` RX                   | `PB7` / `PB6`             |
| Netduino 2 / Plus 2           | `PA10`, acceso quando alto                                     | SW1 su `PB11`, alto quando premuto                                                                                      | `PA0` TX, `PA1` RX                   | `PB7` / `PB6`             |
| Nucleo-F103RB, F401RE, F411RE | LD2 `PA5` (D13), acceso quando alto                            | B1 su `PC13`, basso quando premuto (pull-up sulla scheda)                                                               | `PA2` TX, `PA3` RX, verso l'ST-LINK  | `PB9` / `PB8` (D14 / D15) |
| Black F407VE / F407VG         | `LED_D2` `PA6` e `LED_D3` `PA7`, accesi quando bassi           | K0 su `PE4` e K1 su `PE3`, bassi quando premuti (`INPUT_PULLUP`); K_UP su `PA0`, alto quando premuto (`INPUT_PULLDOWN`) | `PA9` TX, `PA10` RX                  | `PB9` / `PB8`             |
| Maple Mini                    | `PB1` (pin 33), acceso quando alto                             | BUT su `PB8` (pin 32), alto quando premuto                                                                              | `PA9` TX, `PA10` RX                  | `PB7` / `PB6`             |
| Black Pill F103C8             | `PB12`, acceso quando basso                                    | solo reset                                                                                                              | `PA9` TX, `PA10` RX                  | `PB7` / `PB6`             |
| Feather STM32F405             | rosso su `PC1` (13), acceso quando alto; NeoPixel su `PC0` (8) | solo reset                                                                                                              | `PB10` TX, `PB11` RX (i pad TX e RX) | `PB7` / `PB6`             |

Lo SPI è su `PA5` (SCK), `PA6` (MISO) e `PA7` (MOSI), tranne sulla F407 nera (`PB3`,
`PB4`, `PB5`, quelli dello zoccolo dell'NRF24L01) e sulla Feather (SPI2 su `PB13`,
`PB14`, `PB15`, i suoi pad SCK, MI e MO). Su una Nucleo quei tre sono D13, D12 e D11,
e SCK fa tremolare LD2. La logica è 3.3 V. `analogRead()` restituisce da 0 a 1023
finché non si usa `analogReadResolution(12)`. I pad analogici sono `PA0` a `PA7`,
`PB0` e `PB1` sulle schede in formato pill; gli stessi più `PC0` a `PC5` sulle
Nucleo, sulla Discovery, sulla F407 nera, sulla Olimex e sulle Netduino; `PA0` a
`PA7` e `PB0` sulla Maple Mini (`PB1` è il suo LED); e sulla Feather solo A0 ad A5
(`PA4` a `PA7`, `PC4`, `PC5`), gli unici pad che il suo core collega all'ADC. I
pin da A0 ad A5 sono `PA0`, `PA1`, `PA4`, `PB0`, `PC1`, `PC0` su una Nucleo.

## Cosa rompe uno sketch qui, e anche sulla scheda reale

- **Le librerie Adafruit TFT** (ILI9341, ST7735, ST7789): metti CS e RST su un pin
  che il core numera come digitale, come `PB12` e `PB10` (11 e 12, `PC3` e `PC2`,
  sulla Feather), mai su uno che numera come analogico. La libreria tiene CS e RST
  in un numero con segno a 8 bit, che arriva a 127, il core numera i suoi pin
  analogici da 192 in su, e la libreria li interpreta come "nessun pin": CS non si
  muove mai e lo schermo resta nero. D/C può andare ovunque. I pin numerati come
  analogici sono `PA0` a `PA7`, `PB0` e `PB1` sulle schede in formato pill, `PA0`
  a `PA7` e `PB0` sulla Maple Mini, A0 ad A5 (`PA4` a `PA7`, `PC4`, `PC5`) sulla
  Feather, e `PA0` a `PA7`, `PB0`, `PB1` e `PC0` a `PC5` sulle altre schede (la
  Nucleo-F103RB numera `PA2` e `PA3` come pin digitali 1 e 0).
- **`Keypad.h`** salta o ripete tasti con il core 3.x: le sue righe non hanno
  pull-up. Aggiungi un file `hal_conf_extra.h` al progetto con
  `#define INPUT_PULLUP INPUT_PULLUP`.
- **`pulseIn()`** restituisce 0 sui pin da 8 a 15 di una porta (`PB8`...`PB15`) con il
  core 3.x. Per l'ECHO di un HC-SR04 usa un pin da 0 a 7 di una porta, come `PB1` o
  `PA0`.
- **`printf`** non gestisce i float: stampali con `Serial.print(x, 2)`.
- **FastLED** non funziona su queste schede: usa **Adafruit NeoPixel**.
- **Un buffer di byte letto come `uint64_t`, `double` o struct a un indirizzo
  dispari** blocca la scheda in `HardFault_Handler`, qui come sul chip: copia
  prima i byte con `memcpy`.
- Sull'**Olimex STM32-H405** il pulsante condivide `PA0` con il TX di `Serial`: uno
  sketch che stampa non può leggerlo. `LED_BUILTIN` non esiste sull'Olimex
  né sui Netduino: usa il nome del pin.
- Su una **Nucleo** così come esce dalla fabbrica, i pin D0 e D1 di Arduino non sono
  collegati (ponticelli a saldare SB62 e SB63 aperti): `Serial` va all'ST-LINK,
  e un filo su `D0` o `D1` non arriva da nessuna parte. I suoi A4 e A5 sono `PC1` e
  `PC0`, non I2C. Sulla **Nucleo-F103RB** `analogWrite()` su LD2 lo accende e lo
  spegne soltanto: lì `PA5` non ha un timer; la F401RE e la F411RE ne regolano la
  luminosità.
- Sulla **F407 nera**, `D2` e `D3` sono i nomi che il core dà ai pin 2 e 3 di
  Arduino, quindi `const int D2 = PA6;` non compila: i LED sono `LED_D2` e `LED_D3`,
  e si accendono con LOW.
- Sulla **Black Pill F103C8** il LED è `PB12`, non `PC13`: uno sketch per Blue Pill
  che fa lampeggiare `PC13` lo lascia spento, come sulla scheda reale.
- Sulla **Feather STM32F405**, `Serial` stampa sui pad TX e RX, non sulla porta
  USB-C.
- La **Maple Mini** non ha un quarzo a 32,768 kHz: un RTC impostato per funzionare
  con l'LSE non parte mai.

## Cosa non ha il simulatore

- **USB**: `Serial` su USB CDC, `Keyboard` e `Mouse`. `Serial` è su una
  UART, come nella tabella sopra.
- Il chip come **slave I2C o SPI** di un'altra scheda: collega due schede via UART.
- L'accelerometro, il DAC audio e il microfono della Discovery, e gli slot microSD
  e i chip di flash SPI della F407 nera e della Feather.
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
[Netduino 2](/docs/it/boards/reference/stm32-netduino2/) ·
[Nucleo-F103RB](/docs/it/boards/reference/stm32-nucleo-f103rb/) ·
[Nucleo-F401RE](/docs/it/boards/reference/stm32-nucleo-f401re/) ·
[Nucleo-F411RE](/docs/it/boards/reference/stm32-nucleo-f411re/) ·
[Black F407VE](/docs/it/boards/reference/stm32-black-f407ve/) ·
[Black F407VG](/docs/it/boards/reference/stm32-black-f407vg/) ·
[Maple Mini](/docs/it/boards/reference/stm32-maple-mini/) ·
[Black Pill F103C8](/docs/it/boards/reference/stm32-blackpill-f103c8/) ·
[Feather STM32F405](/docs/it/boards/reference/stm32-feather-f405/)
