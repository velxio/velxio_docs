---
title: STM32
description: Blue Pill, Black Pill, F4 Discovery und Verwandte — ARM-Cortex-M-Boards, die in deinem Browser laufen.
sidebar:
  badge: PRO
  order: 6
---

Die klassischen STM32-Boards für Hobbyisten, Chip und Board emuliert, in deinem Browser:

| Board                            | MCU                  | Kern           |
| -------------------------------- | -------------------- | -------------- |
| **Blue Pill**                    | STM32F103C8 (64 KB)  | Cortex-M3      |
| **Blue Pill F103CB**             | STM32F103CB (128 KB) | Cortex-M3      |
| **Black Pill**                   | STM32F411CE          | Cortex-M4      |
| **Black Pill F401**              | STM32F401CE          | Cortex-M4      |
| **STM32F4 Discovery**            | STM32F407VG          | Cortex-M4      |
| **Olimex STM32-H405**            | STM32F405RG          | Cortex-M4      |
| **Netduino Plus 2 / Netduino 2** | STM32F405 / F205     | Cortex-M4 / M3 |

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
Taktunterschiede zwischen dem F103C8 und F103CB oder dem F401 und F411 sind
modelliert.

## Board für Board

| Board                      | LED auf dem Board               | Taste                                           | `Serial`            | `Wire` SDA / SCL |
| -------------------------- | ------------------------------- | ----------------------------------------------- | ------------------- | ---------------- |
| Blue Pill (F103C8, F103CB) | `PC13`, leuchtet bei Low        | nur Reset                                       | `PA9` TX, `PA10` RX | `PB7` / `PB6`    |
| Black Pill (F411, F401)    | `PC13`, leuchtet bei Low        | KEY auf `PA0`, Low bei Druck (`INPUT_PULLUP`)   | `PA9` TX, `PA10` RX | `PB7` / `PB6`    |
| STM32F4 Discovery          | `PD12` bis `PD15`, leuchtet bei High | B1 auf `PA0`, High bei Druck               | `PA2` TX, `PA3` RX  | `PB7` / `PB8`    |
| Olimex STM32-H405          | `PC12`, leuchtet bei Low        | BUT auf `PA0`, Low bei Druck                    | `PA0` TX, `PA1` RX  | `PB7` / `PB6`    |
| Netduino 2 / Plus 2        | `PA10`, leuchtet bei High       | SW1 auf `PB11`, High bei Druck                  | `PA0` TX, `PA1` RX  | `PB7` / `PB6`    |

SPI liegt auf jedem Board auf `PA5` (SCK), `PA6` (MISO) und `PA7` (MOSI). Die
Logik ist 3,3 V. `analogRead()` liefert 0 bis 1023, bis du
`analogReadResolution(12)` aufrufst; die analogen Pads sind `PA0` bis `PA7`,
`PB0` und `PB1`, plus `PC0` bis `PC5` beim Discovery, beim Olimex und bei den
Netduinos.

## Was einen Sketch hier und auch auf dem echten Board scheitern lässt

- **Adafruit-TFT-Bibliotheken** (ILI9341, ST7735, ST7789): Lege CS und RST auf
  ein normales digitales Pad wie `PB12` und `PB10`, niemals auf `PA0` bis
  `PA7`, `PB0` oder `PB1`. Die Bibliothek speichert diese Pins in einer
  8-Bit-Ganzzahl mit Vorzeichen, der Core nummeriert die analogen Pads über
  127, und die Bibliothek hält sie für "kein Pin": CS bewegt sich nie und der
  Bildschirm bleibt schwarz. D/C kann überall hin.
- **`Keypad.h`** verpasst oder wiederholt Tasten mit dem Core 3.x: Seine
  Zeilen bekommen keinen Pull-up. Füge dem Projekt eine Datei
  `hal_conf_extra.h` mit `#define INPUT_PULLUP INPUT_PULLUP` hinzu.
- **`pulseIn()`** liefert 0 auf den Pins 8 bis 15 eines Ports (`PB8`...`PB15`)
  mit dem Core 3.x. Verwende `PB1` oder `PA0` für das ECHO eines HC-SR04.
- **`printf`** kennt keine Fließkommazahlen: Gib sie mit `Serial.print(x, 2)`
  aus.
- **FastLED** funktioniert auf diesen Boards nicht: Verwende **Adafruit
  NeoPixel**.
- **Ein Byte-Puffer, der als `uint64_t`, `double` oder Struct an einer
  ungeraden Adresse gelesen wird**, stoppt das Board in `Fault_Handler`, hier
  wie auf dem Chip: Kopiere die Bytes zuerst mit `memcpy` heraus.
- Beim **Olimex STM32-H405** teilt sich die Taste `PA0` mit dem TX von
  `Serial`: Ein Sketch, der ausgibt, kann sie nicht lesen. `LED_BUILTIN`
  existiert beim Olimex und bei den Netduinos nicht: Verwende den Pin-Namen.

## Was der Simulator nicht hat

- **USB**: `Serial` über USB-CDC, `Keyboard` und `Mouse`. `Serial` liegt auf
  einem UART, wie in der Tabelle oben.
- Den Chip als **I2C- oder SPI-Slave** eines anderen Boards: Verbinde zwei
  Boards per UART.
- Den eigenen Beschleunigungssensor, Audio-DAC und das Mikrofon des Discovery.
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
[Netduino 2](/docs/de/boards/reference/stm32-netduino2/)
