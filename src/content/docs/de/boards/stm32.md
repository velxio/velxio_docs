---
title: STM32
description: "Blue Pill, Black Pill, Nucleo, F4 Discovery und Verwandte: ARM-Cortex-M-Boards, die in deinem Browser laufen."
sidebar:
  badge: PRO
  order: 6
---

Die klassischen STM32-Boards, Chip und Board emuliert, in deinem Browser:

| Board                            | MCU                              | Kern           |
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

**Sprache:** Arduino C++ (der STM32duino-Core).

![STM32 Blue Pill auf der Velxio-Zeichenfläche](../../../../assets/docs/boards/stm32-bluepill.png)

## Wo es läuft

Das Board läuft in deinem Browser-Tab, auf Velxios eigener STM32-Engine, mit
der Geschwindigkeit des Chips selbst: Die Firmware ist die, die ein echtes
Board annimmt, gebaut mit dem echten `stm32`-Arduino-Core (STM32duino 3.1.0),
sodass registerbasierter Code (`HAL_`-Aufrufe, direkter Peripheriezugriff)
genauso baut und sich genauso verhält wie auf deinem Schreibtisch. GPIO,
Interrupts, Timer und PWM, `Servo`, `tone()`, der ADC, jeder UART, I2C,
SPI, die RTC, `EEPROM`, die Watchdogs, die Schlafmodi und FreeRTOS
funktionieren, und eine [3D World](/docs/de/worlds/overview/) ebenso. STM32-Boards
sind eine kostenpflichtige Familie mit drei Testsitzungen für ein kostenloses
Konto: siehe [Tarife](/docs/de/getting-started/plans/).

Wähle genau die Variante, die du besitzt: Flash-Größe, Pinout und
Taktunterschiede zwischen dem F103C8 und F103CB, dem F401 und F411 oder dem
F407VE und F407VG sind modelliert. Die Nucleos sind so gezeichnet, wie sie aus
dem Werk kommen, Lötbrücken eingeschlossen, und das Nucleo-F103RB läuft mit den
64 MHz, die der Core dafür einrichtet, nicht mit 72.

## Board für Board

| Board                         | LED auf dem Board                                           | Taste                                                                                                            | `Serial`                                  | `Wire` SDA / SCL          |
| ----------------------------- | ----------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- | ----------------------------------------- | ------------------------- |
| Blue Pill (F103C8, F103CB)    | `PC13`, leuchtet bei Low                                    | nur Reset                                                                                                        | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Black Pill (F411, F401)       | `PC13`, leuchtet bei Low                                    | KEY auf `PA0`, Low bei Druck (`INPUT_PULLUP`)                                                                    | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| STM32F4 Discovery             | `PD12` bis `PD15`, leuchtet bei High                        | B1 auf `PA0`, High bei Druck                                                                                     | `PA2` TX, `PA3` RX                        | `PB7` / `PB8`             |
| Olimex STM32-H405             | `PC12`, leuchtet bei Low                                    | BUT auf `PA0`, Low bei Druck                                                                                     | `PA0` TX, `PA1` RX                        | `PB7` / `PB6`             |
| Netduino 2 / Plus 2           | `PA10`, leuchtet bei High                                   | SW1 auf `PB11`, High bei Druck                                                                                   | `PA0` TX, `PA1` RX                        | `PB7` / `PB6`             |
| Nucleo-F103RB, F401RE, F411RE | LD2 `PA5` (D13), leuchtet bei High                          | B1 auf `PC13`, Low bei Druck (Pull-up auf dem Board)                                                             | `PA2` TX, `PA3` RX, zum ST-LINK           | `PB9` / `PB8` (D14 / D15) |
| Black F407VE / F407VG         | `LED_D2` `PA6` und `LED_D3` `PA7`, leuchten bei Low         | K0 auf `PE4` und K1 auf `PE3`, Low bei Druck (`INPUT_PULLUP`); K_UP auf `PA0`, High bei Druck (`INPUT_PULLDOWN`) | `PA9` TX, `PA10` RX                       | `PB9` / `PB8`             |
| Maple Mini                    | `PB1` (Pin 33), leuchtet bei High                           | BUT auf `PB8` (Pin 32), High bei Druck                                                                           | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Black Pill F103C8             | `PB12`, leuchtet bei Low                                    | nur Reset                                                                                                        | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Feather STM32F405             | rot an `PC1` (13), leuchtet bei High; NeoPixel an `PC0` (8) | nur Reset                                                                                                        | `PB10` TX, `PB11` RX (die Pads TX und RX) | `PB7` / `PB6`             |

SPI liegt auf `PA5` (SCK), `PA6` (MISO) und `PA7` (MOSI), außer beim schwarzen
F407 (`PB3`, `PB4`, `PB5`, die des NRF24L01-Sockels) und beim Feather (SPI2 auf
`PB13`, `PB14`, `PB15`, seinen Pads SCK, MI und MO). Auf einem Nucleo sind diese
drei D13 bis D11, und SCK lässt LD2 flackern. Die Logik ist 3,3 V.
`analogRead()` liefert 0 bis 1023, bis du `analogReadResolution(12)` aufrufst. Die
analogen Pads sind `PA0` bis `PA7`, `PB0` und `PB1` auf den Pills; dieselben und
`PC0` bis `PC5` auf den Nucleos, dem Discovery, dem schwarzen F407, dem Olimex und
den Netduinos; `PA0` bis `PA7` und `PB0` auf dem Maple Mini (`PB1` ist seine LED);
und auf dem Feather nur A0 bis A5 (`PA4` bis `PA7`, `PC4`, `PC5`), die einzigen
Pads, die sein Core mit dem ADC verbindet. A0 bis A5 sind `PA0`, `PA1`, `PA4`,
`PB0`, `PC1`, `PC0` auf einem Nucleo.

## Was einen Sketch hier und auch auf dem echten Board scheitern lässt

- **Adafruit-TFT-Bibliotheken** (ILI9341, ST7735, ST7789): Lege CS und RST auf
  einen Pin, den der Core als digitalen Pin nummeriert, wie `PB12` und `PB10` (11
  und 12, `PC3` und `PC2`, beim Feather), niemals auf einen, den er als analogen
  Pin nummeriert. Die Bibliothek speichert CS und RST in einer 8-Bit-Ganzzahl mit
  Vorzeichen, die bis 127 reicht, der Core nummeriert seine analogen Pins ab 192,
  und die Bibliothek hält sie für "kein Pin": CS bewegt sich nie und der
  Bildschirm bleibt schwarz. D/C kann überall hin. Als analog nummeriert sind
  `PA0` bis `PA7`, `PB0` und `PB1` auf den Pills, `PA0` bis `PA7` und `PB0` auf
  dem Maple Mini, A0 bis A5 (`PA4` bis `PA7`, `PC4`, `PC5`) auf dem Feather und
  `PA0` bis `PA7`, `PB0`, `PB1` und `PC0` bis `PC5` auf den anderen Boards (das
  Nucleo-F103RB nummeriert `PA2` und `PA3` als digitale Pins 1 und 0).
- **`Keypad.h`** verpasst oder wiederholt Tasten mit dem Core 3.x: Seine
  Zeilen bekommen keinen Pull-up. Füge dem Projekt eine Datei
  `hal_conf_extra.h` mit `#define INPUT_PULLUP INPUT_PULLUP` hinzu.
- **`pulseIn()`** liefert 0 auf den Pins 8 bis 15 eines Ports (`PB8`...`PB15`)
  mit dem Core 3.x. Verwende für das ECHO eines HC-SR04 einen Pin 0 bis 7 eines
  Ports, etwa `PB1` oder `PA0`.
- **`printf`** kennt keine Fließkommazahlen: Gib sie mit `Serial.print(x, 2)`
  aus.
- **FastLED** funktioniert auf diesen Boards nicht: Verwende **Adafruit
  NeoPixel**.
- **Ein Byte-Puffer, der als `uint64_t`, `double` oder Struct an einer
  ungeraden Adresse gelesen wird**, stoppt das Board in `HardFault_Handler`,
  hier wie auf dem Chip: Kopiere die Bytes zuerst mit `memcpy` heraus.
- Beim **Olimex STM32-H405** teilt sich die Taste `PA0` mit dem TX von
  `Serial`: Ein Sketch, der ausgibt, kann sie nicht lesen. `LED_BUILTIN`
  existiert beim Olimex und bei den Netduinos nicht: Verwende den Pin-Namen.
- Auf einem **Nucleo** im Auslieferungszustand sind die Arduino-Pins D0 und D1
  nicht verbunden (Lötbrücken SB62 und SB63 offen): `Serial` geht zum ST-LINK,
  und ein Kabel an `D0` oder `D1` erreicht nichts. Seine A4 und A5 sind `PC1`
  und `PC0`, nicht I2C. Auf dem **Nucleo-F103RB** schaltet `analogWrite()` an
  LD2 die LED nur ein und aus: `PA5` hat dort keinen Timer; das F401RE und das
  F411RE dimmen sie.
- Auf dem **schwarzen F407** sind `D2` und `D3` die Namen des Cores für die
  Arduino-Pins 2 und 3, deshalb kompiliert `const int D2 = PA6;` nicht: Die
  LEDs heißen `LED_D2` und `LED_D3` und leuchten bei LOW.
- Auf dem **Black Pill F103C8** ist die LED `PB12`, nicht `PC13`: Ein
  Blue-Pill-Sketch, der `PC13` blinken lässt, lässt sie dunkel, wie auf dem
  echten Board.
- Auf dem **Feather STM32F405** gibt `Serial` auf den Pads TX und RX aus, nicht
  über den USB-C-Port.
- Das **Maple Mini** hat keinen 32,768-kHz-Quarz: Eine RTC, die mit dem LSE
  laufen soll, startet nie.

## Was der Simulator nicht hat

- **USB**: `Serial` über USB-CDC, `Keyboard` und `Mouse`. `Serial` liegt auf
  einem UART, wie in der Tabelle oben.
- Den Chip als **I2C- oder SPI-Slave** eines anderen Boards: Verbinde zwei
  Boards per UART.
- Den eigenen Beschleunigungssensor, Audio-DAC und das Mikrofon des Discovery
  sowie die microSD-Slots und SPI-Flash-Chips des schwarzen F407 und des
  Feather.
- Die Multi-ADC-Modi sowie die Tamper- und Zeitstempel-Eingänge der RTC.

## Board-Grafik und Pinouts

Die Grafik jedes Boards auf der Zeichenfläche und die vollständige Pin-Belegung,
generiert aus dem Simulator:

[Blue Pill F103C8](/docs/de/boards/reference/stm32-bluepill/) ·
[Blue Pill F103CB](/docs/de/boards/reference/stm32-bluepill-f103cb/) ·
[Black Pill F411CE](/docs/de/boards/reference/stm32-blackpill/) ·
[Black Pill F401CE](/docs/de/boards/reference/stm32-blackpill-f401/) ·
[F4 Discovery](/docs/de/boards/reference/stm32-f4-discovery/) ·
[Olimex H405](/docs/de/boards/reference/stm32-olimex-h405/) ·
[Netduino Plus 2](/docs/de/boards/reference/stm32-netduino-plus2/) ·
[Netduino 2](/docs/de/boards/reference/stm32-netduino2/) ·
[Nucleo-F103RB](/docs/de/boards/reference/stm32-nucleo-f103rb/) ·
[Nucleo-F401RE](/docs/de/boards/reference/stm32-nucleo-f401re/) ·
[Nucleo-F411RE](/docs/de/boards/reference/stm32-nucleo-f411re/) ·
[Black F407VE](/docs/de/boards/reference/stm32-black-f407ve/) ·
[Black F407VG](/docs/de/boards/reference/stm32-black-f407vg/) ·
[Maple Mini](/docs/de/boards/reference/stm32-maple-mini/) ·
[Black Pill F103C8](/docs/de/boards/reference/stm32-blackpill-f103c8/) ·
[Feather STM32F405](/docs/de/boards/reference/stm32-feather-f405/)
