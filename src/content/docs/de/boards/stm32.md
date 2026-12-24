---
title: STM32
description: "Blue Pill, Black Pill, Nucleo, F4 Discovery und Verwandte: ARM-Cortex-M-Boards, die in Ihrem Browser laufen."
sidebar:
  badge: PRO
  order: 6
---

Die klassischen STM32-Boards, Chip und Board emuliert, in Ihrem Browser:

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

Das Board läuft in Ihrem Browser-Tab, auf Velxios eigener STM32-Engine, mit der
Geschwindigkeit des Chips selbst: Die Firmware ist die, die ein echtes Board
annimmt, gebaut mit dem echten `stm32`-Arduino-Core (STM32duino 3.1.0), sodass
Code auf Registerebene (`HAL_`-Aufrufe, direkter Peripheriezugriff) genauso
baut und sich genauso verhält wie auf Ihrem Schreibtisch. GPIO, Interrupts,
Timer und PWM, `Servo`, `tone()`, der ADC, der DAC, jeder UART (mit RTS und CTS,
LIN-Breaks und dem synchronen Takt), I2C mit SMBus, SPI, I2S, CAN, der
USB-Anschluss, die RTC, `EEPROM`, die Watchdogs, die Schlafmodi, die
Speicherschutzeinheit und FreeRTOS funktionieren, und eine
[3D World](/docs/de/worlds/overview/) ebenfalls. STM32-Boards sind eine
kostenpflichtige Familie mit drei Testsitzungen für ein kostenloses Konto:
siehe [Tarife](/docs/de/getting-started/plans/).

Ein STM32 spricht auch mit anderen Boards jeder Art über UART, I2C und SPI, und
er kann der Slave sein: `Wire.begin(8)`, oder `SPI.setSSEL(PA4)` und
`SPI.begin(SPI_PERIPHERAL)`. Siehe
[Boards, die miteinander sprechen](/docs/de/circuit-editor/boards-together/).

Wählen Sie genau die Variante, die Sie besitzen: Flash-Größe, Pinout und
Taktunterschiede zwischen dem F103C8 und F103CB, dem F401 und F411 oder dem
F407VE und F407VG sind modelliert. Die Nucleos sind so gezeichnet, wie sie das
Werk verlassen, Lötbrücken inklusive, und der Nucleo-F103RB läuft mit den
64 MHz, die der Core dafür einrichtet, nicht mit 72.

## Board für Board

| Board                         | LED auf dem Board                                    | Taste                                                                                                               | `Serial`                                  | `Wire` SDA / SCL          |
| ----------------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- | ------------------------- |
| Blue Pill (F103C8, F103CB)    | `PC13`, leuchtet bei LOW                             | nur Reset                                                                                                           | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Black Pill (F411, F401)       | `PC13`, leuchtet bei LOW                             | KEY auf `PA0`, LOW bei Druck (`INPUT_PULLUP`)                                                                       | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| STM32F4 Discovery             | `PD12` bis `PD15`, leuchten bei HIGH                 | B1 auf `PA0`, HIGH bei Druck                                                                                        | `PA2` TX, `PA3` RX                        | `PB7` / `PB8`             |
| Olimex STM32-H405             | `PC12`, leuchtet bei LOW                             | BUT auf `PA0`, LOW bei Druck                                                                                        | `PA0` TX, `PA1` RX                        | `PB7` / `PB6`             |
| Netduino 2 / Plus 2           | `PA10`, leuchtet bei HIGH                            | SW1 auf `PB11`, HIGH bei Druck                                                                                      | `PA0` TX, `PA1` RX                        | `PB7` / `PB6`             |
| Nucleo-F103RB, F401RE, F411RE | LD2 `PA5` (D13), leuchtet bei HIGH                   | B1 auf `PC13`, LOW bei Druck (Pull-up auf dem Board)                                                                | `PA2` TX, `PA3` RX, zum ST-LINK           | `PB9` / `PB8` (D14 / D15) |
| Black F407VE / F407VG         | `LED_D2` `PA6` und `LED_D3` `PA7`, leuchten bei LOW  | K0 auf `PE4` und K1 auf `PE3`, LOW bei Druck (`INPUT_PULLUP`); K_UP auf `PA0`, HIGH bei Druck (`INPUT_PULLDOWN`)   | `PA9` TX, `PA10` RX                       | `PB9` / `PB8`             |
| Maple Mini                    | `PB1` (Pin 33), leuchtet bei HIGH                    | BUT auf `PB8` (Pin 32), HIGH bei Druck                                                                              | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Black Pill F103C8             | `PB12`, leuchtet bei LOW                             | nur Reset                                                                                                           | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Feather STM32F405             | rot `PC1` (13), leuchtet bei HIGH; NeoPixel auf `PC0` (8) | nur Reset                                                                                                       | `PB10` TX, `PB11` RX (die TX- und RX-Pads) | `PB7` / `PB6`             |

SPI liegt auf `PA5` (SCK), `PA6` (MISO) und `PA7` (MOSI), außer beim schwarzen
F407 (`PB3`, `PB4`, `PB5`, die des NRF24L01-Sockels) und beim Feather (SPI2 auf
`PB13`, `PB14`, `PB15`, seinen SCK-, MI- und MO-Pads). Auf einem Nucleo sind
diese drei D13 bis D11, und SCK lässt LD2 flackern. Die Logik ist 3,3 V, und
3,0 V beim Discovery, wo eine Diode dem Regler folgt: seine HIGH-Pins, seine
`3V3`-Pads und der Vollausschlag seines `analogRead()`. `analogRead()` liefert
0 bis 1023, bis `analogReadResolution(12)` aufgerufen wird. Die analogen Pads
sind `PA0` bis `PA7`, `PB0` und `PB1` bei den Pills; dieselben und `PC0` bis
`PC5` bei den Nucleos, dem Discovery, dem schwarzen F407, dem Olimex und den
Netduinos; `PA0` bis `PA7` und `PB0` beim Maple Mini (`PB1` ist seine LED); und
beim Feather nur A0 bis A5 (`PA4` bis `PA7`, `PC4`, `PC5`), die einzigen Pads,
die sein Core dem ADC zuordnet. A0 bis A5 sind `PA0`, `PA1`, `PA4`, `PB0`,
`PC1`, `PC0` auf einem Nucleo.

## Analoge Ausgänge

Die Boards mit einem F405, F407 oder F205 haben einen DAC auf `PA4` und `PA5`
(A0 und A1 des Feather). `analogWrite()` legt dort eine gleichbleibende Spannung
auf den Pin, kein PWM: 0 bis 255 sind 0 V bis 3,3 V (3,0 V beim Discovery),
ebenso 0 bis 4095 nach `analogWriteResolution(12)`. Ein analoger Eingang an der
Leitung, von diesem oder einem anderen Board, liest diese Spannung, ebenso ein
benutzerdefinierter Chip und das
[Oszilloskop](/docs/de/instruments/oscilloscope/).

Der Ausgang ist für eine Last von 5 kOhm oder mehr gemacht: Nehmen Sie für eine
LED einen anderen Pin, oder setzen Sie einen Transistor oder einen
Operationsverstärker hinter den DAC. Direkt am DAC bleibt eine rote LED unter
etwa 1,7 V dunkel und leuchtet darüber nur schwach, hier wie am Labortisch.

## Was das Board selbst auf seine Pins legt

- **Das Reset-Pad** (`NRST`, `RST` oder `R` auf dem Siebdruck) funktioniert: Der
  Chip bleibt im Reset, solange die Schaltung es LOW hält, mit keinem seiner
  Pins getrieben, und der Sketch startet neu, wenn es losgelassen wird. Es hat
  seinen eigenen Pull-up, sodass eine Reset-Taste zwischen ihm und `GND` keinen
  Widerstand braucht.
- **Die auf dem Board verlöteten Widerstände** sind Teil der Schaltung: 10 kOhm
  von `PA12` nach 3,3 V bei den Blue Pills, 4,7 kOhm auf `PB6` und `PB9` des
  Discovery, 10 kOhm auf `PB6` und `PB7` des Feather, dessen I2C nicht mehr
  braucht.
- **Der Beschleunigungssensor des Discovery**, ein LIS3DSH, antwortet auf `SPI`
  (`PA5`, `PA6`, `PA7`) mit CS auf `PE3`, INT1 auf `PE0` und INT2 auf `PE1`.
  Drücken Sie **Sensors** unter dem Board und ziehen Sie das Tilt-Pad, um es zu
  neigen. X zeigt zur linken Kante des Boards und Y zur unteren; flach liegend
  liest Z 1 g. Ein neuer Messwert wird auf INT1 signalisiert. Sein FIFO und
  seine Zustandsmaschinen fehlen, daher bewegt sich INT2 nie. Halten Sie `PE3`
  HIGH, während ein anderes Bauteil `SPI` nutzt.
- **Der microSD-Steckplatz** des schwarzen F407 und des Feather hat eine Karte, am
  SDIO des Chips: Takt auf `PC12`, Kommando auf `PD2`, Daten auf `PC8` bis `PC11`.
  Es gibt nichts zu platzieren und nichts zu verdrahten. Installieren Sie die
  Bibliothek **STM32duino STM32SD**, die FatFs mitbringt, und rufen Sie
  `SD.begin()` ohne Pin auf; die Bibliothek `SD` ist für ein microSD-Modul auf
  `SPI`. Auf der Karte liegen die Datendateien des Projekts. Die Schaltfläche
  **Dateien auf der SD-Karte** unter dem Board fügt eigene hinzu und listet auf,
  was der Sketch geschrieben hat. Beispiel:
  [Ein Protokoll auf der microSD-Karte](https://velxio.dev/example/stm32-black-f407ve-microsd).

## Der USB-Anschluss

Bei jedem Board hier außer den Nucleos ist die USB-Buchse die des Chips selbst, und
Velxio hat einen Computer am anderen Ende des Kabels. Er öffnet den seriellen Port
des Boards, und er hört das Board als Tastatur und Maus. Was ein Sketch dort hat,
bestimmt das Menü **USB support** der Arduino IDE. In Velxio klicken Sie mit der
rechten Maustaste auf das Board und öffnen die **Board-Einstellungen**:

| Board-Einstellungen           | USB support in der Arduino IDE           | Was der Sketch hat                                                                         |
| ----------------------------- | ---------------------------------------- | ------------------------------------------------------------------------------------------ |
| Was der Sketch verwendet      |                                          | `Keyboard.h` und `Mouse.h`, oder `SerialUSB`, wenn er sie verwendet. `Serial` ist der UART |
| Keiner                        | None                                     | Nichts auf dem USB. `Serial` ist der UART                                                  |
| Serieller Port, als Serial    | CDC (generic 'Serial' supersede U(S)ART) | `Serial` über den USB                                                                      |
| Serieller Port, als SerialUSB | CDC (no generic 'Serial')                | `SerialUSB` über den USB. `Serial` ist der UART                                            |
| Tastatur und Maus             | HID (keyboard and mouse)                 | `Keyboard.h` und `Mouse.h`. `Serial` ist der UART                                          |

Ein Board startet mit dem ersten, und das Build-Log sagt, was es genommen hat.

- **Der Serielle Monitor** ist das Terminal des USB-Anschlusses ab dem ersten Text,
  den der Sketch dort ausgibt, in beide Richtungen.
- **Was der Sketch zuerst ausgibt, geht verloren**, wie auf dem echten Board. Der
  Computer braucht etwa 0,15 s vom Start von `setup()` bis zum Öffnen des Ports,
  und ein echter braucht oft länger. `while (!Serial);` wartet darauf, oder
  `while (!SerialUSB);`.
- **Eine Tastatur oder eine Maus** hat hier kein Fenster zum Tippen. Der Serielle
  Monitor sagt, was das Board tut: `USB keyboard: Hello`, `USB mouse: moved by 20, 10`.
- **`Keyboard.println()`** tippt mit diesem Core den Text, aber kein Enter: Verwenden Sie `Keyboard.write(KEY_RETURN)` nach `Keyboard.print()`.
- **`Mouse`** braucht 10 ms zwischen zwei Aufrufen. Der Computer nimmt eine
  Bewegung alle 8 ms, und der Core verwirft eine, die kommt, während eine andere
  wartet.

Bei einem **Nucleo** ist die Buchse die des ST-LINK, der `Serial` weiterreicht. Der
eigene USB des Chips hat dort keinen Anschluss.

## Ton über I2S

Die F2- und F4-Boards schicken Ton über I2S2 oder I2S3 an einen **MAX98357A** oder einen
**PCM5102A** (der F411 hat fünf I2S). Der Arduino-Core hat dafür keine Bibliothek, die
HAL von ST ist aber schon einkompiliert: Rufen Sie `HAL_I2S_Init()` und
`HAL_I2S_Transmit_DMA()` auf. Beispiel:
[Eine Melodie mit einem Black Pill und einem Verstärker](https://velxio.dev/example/stm32-blackpill-i2s-amplifier).

Das **Discovery** hat hinter der Audiobuchse einen eigenen DAC, einen CS43L22. Der Ton
kommt von I2S3 (MCK `PC7`, CK `PC10`, WS `PA4`, SD `PC12`), eingestellt wird er vom Sketch
über I2C unter der Adresse 0x4A (SCL `PB6`, SDA `PB9`). `PD4` ist sein Reset: LOW, bis
der Sketch ihn auf HIGH setzt. Was an der Buchse spielt, hören Sie über Ihren Computer.
Ein DAC, der im Reset gehalten wird, keinen Mastertakt hat, abgeschaltet ist oder dessen
Kopfhörerausgänge aus sind, bleibt stumm, und der serielle Monitor sagt, was davon
zutrifft. Boards bis MB997-E01 haben den CS43L22, das neuere MB997-G01 hat einen WM8904
unter 0x1A, den dieses Beispiel nicht einrichtet. Beispiel:
[Eine Melodie über die Audiobuchse](https://velxio.dev/example/stm32-f4-discovery-audio).

## Was hier einen Sketch bricht, und auf dem echten Board ebenso

- **Adafruit-TFT-Bibliotheken** (ILI9341, ST7735, ST7789): Legen Sie CS und RST
  auf einen Pin, den der Core als digitalen Pin nummeriert, etwa `PB12` und
  `PB10` (11 und 12, `PC3` und `PC2`, beim Feather), niemals auf einen, den er
  als analogen Pin nummeriert. Die Bibliothek speichert CS und RST in einer
  8-Bit-Ganzzahl mit Vorzeichen, die bis 127 reicht, der Core nummeriert seine
  analogen Pins ab 192, und die Bibliothek hält sie für "kein Pin": CS bewegt
  sich nie und der Bildschirm bleibt schwarz. D/C kann überall hin. Die als
  analog nummerierten Pins sind `PA0` bis `PA7`, `PB0` und `PB1` bei den Pills,
  `PA0` bis `PA7` und `PB0` beim Maple Mini, A0 bis A5 (`PA4` bis `PA7`, `PC4`,
  `PC5`) beim Feather und `PA0` bis `PA7`, `PB0`, `PB1` und `PC0` bis `PC5` bei
  den anderen Boards (der Nucleo-F103RB nummeriert `PA2` und `PA3` als digitale
  Pins 1 und 0).
- **`Keypad.h`** verpasst oder wiederholt Tasten mit dem Core 3.x: Seine Zeilen
  bekommen keinen Pull-up. Fügen Sie dem Projekt eine Datei `hal_conf_extra.h`
  mit `#define INPUT_PULLUP INPUT_PULLUP` hinzu.
- **`pulseIn()`** liefert 0 auf den Pins 8 bis 15 eines Ports (`PB8`...`PB15`)
  mit dem Core 3.x. Verwenden Sie einen Pin 0 bis 7 eines Ports, etwa `PB1`
  oder `PA0`, für das ECHO eines HC-SR04.
- **`printf`** hat keine Fließkommazahlen: Geben Sie sie mit
  `Serial.print(x, 2)` aus.
- **FastLED** funktioniert auf diesen Boards nicht: Verwenden Sie **Adafruit
  NeoPixel**.
- **Eine I2C-Leitung auf `GND`** hält den Bus beschäftigt, und
  `Wire.endTransmission()` liefert 4, bis sie losgelassen wird. Suchen Sie nach
  einem Draht am falschen Pin.
- **`Wire` und ein SPI auf `PB3`, `PB4`, `PB5`** funktionieren auf einem
  STM32F103 nicht zusammen (die Blue Pills, die Black Pill F103C8, die Maple
  Mini und der Nucleo-F103RB). Solange I2C1 an ist, hat sein Alertsignal `PB5`:
  Das SPI sendet nichts als Einsen, und ein PWM auf `PB5` bleibt HIGH. ST sagt
  das im Errata-Blatt des Chips (ES096, 2.3.7), und der serielle Monitor in
  einer Zeile, die mit `[Velxio]` beginnt. Lassen Sie das SPI auf `PA5`, `PA6`,
  `PA7`, oder legen Sie `Wire` auf I2C2 mit `Wire.setSDA(PB11)` und
  `Wire.setSCL(PB10)` vor `Wire.begin()`.
- **Eine Variable, die nie gesetzt wird**, hat irgendeinen Wert. Der Speicher
  eines gerade eingeschalteten Chips enthält Rauschen, hier ebenso, und bei
  jedem Run ein anderes Rauschen: Eine lokale Variable oder ein `malloc()`, das
  der Sketch liest, bevor er es schreibt, liefert jedes Mal etwas anderes.
  Globale Variablen beginnen bei 0.
- **Ein Schreibvorgang auf den microSD-Steckplatz** des schwarzen F407 oder des
  Feather kann hin und wieder fehlschlagen, ein Block von 512 Byte unter
  Tausenden. STM32SD übergibt dem Chip jeden Block Wort für Wort, und wenn der
  1-ms-Interrupt des Cores auf die ersten Wörter fällt, hat der Chip nicht
  rechtzeitig etwas zu senden und verwirft den Block. `print()` und `write()`
  geben dann weniger zurück, als sie bekommen haben, und von da an 0, bis die
  Datei neu geöffnet wird: Prüfen Sie, was sie zurückgeben, wie es das Beispiel
  oben tut.
- **Ein Byte-Puffer, der als `uint64_t`, `double` oder Struct an einer
  ungeraden Adresse gelesen wird**, stoppt das Board in `HardFault_Handler`,
  hier wie auf dem Chip: Kopieren Sie die Bytes zuerst mit `memcpy` heraus.
- Beim **Olimex STM32-H405** teilt sich die Taste `PA0` mit dem TX von
  `Serial`: Ein Sketch, der ausgibt, kann sie nicht lesen. `LED_BUILTIN` gibt es
  beim Olimex und den Netduinos nicht: Verwenden Sie den Pin-Namen.
- Bei einem **Nucleo** sind die Arduino-Pins D0 und D1 nicht verbunden, wie das
  Board ausgeliefert wird (Lötbrücken SB62 und SB63 offen): `Serial` geht zum
  ST-LINK, und ein Draht auf `D0` oder `D1` erreicht nichts. Seine A4 und A5
  sind `PC1` und `PC0`, kein I2C. Beim **Nucleo-F103RB** schaltet `analogWrite()`
  auf LD2 sie nur: `PA5` hat dort keinen Timer; der F401RE und F411RE dimmen
  sie.
- Beim **schwarzen F407** sind `D2` und `D3` die Namen des Cores für die
  Arduino-Pins 2 und 3, daher kompiliert `const int D2 = PA6;` nicht: Die LEDs
  sind `LED_D2` und `LED_D3`, und sie leuchten bei LOW.
- Bei der **Black Pill F103C8** ist die LED `PB12`, nicht `PC13`: Ein
  Blue-Pill-Sketch, der `PC13` blinken lässt, lässt sie dunkel, wie auf dem
  echten Board.
- Beim **Feather STM32F405** gibt `Serial` auf den TX- und RX-Pads aus. Für den
  USB-C-Anschluss wählen Sie ihn in den **Board-Einstellungen**.
- Die **Maple Mini** hat keinen 32,768-kHz-Quarz: Eine RTC, die auf den LSE
  eingestellt ist, startet nie.

## Was der Simulator nicht hat

- **Ein USB-Gerät anderer Art** als ein serieller Port, eine Tastatur oder eine
  Maus. Der Computer richtet es ein wie jedes andere, und dann spricht nichts
  mit ihm.
- **Ethernet, FSMC und die Kamera-Schnittstelle**.
- Das Mikrofon des Discovery, die SPI-Flash-Chips des schwarzen F407 und des Feather
  und der microSD-Steckplatz des Netduino Plus 2. Ein microSD-Modul auf `SPI`
  funktioniert auf jedem Board.
- Die Smartcard- und IrDA-Modi der UARTs.
- Eine Versorgung oder einen Quarz, der ausfällt: Der Spannungsdetektor (PVD)
  liest die Versorgung des Boards, die sich nie bewegt, und das
  Clock-Security-System hat nichts zu melden.

## Board-Grafik und Pinouts

Die Zeichenflächen-Grafik und die vollständige Pin-Belegung jedes Boards,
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
