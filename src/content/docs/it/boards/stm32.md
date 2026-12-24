---
title: STM32
description: "Blue Pill, Black Pill, Nucleo, F4 Discovery e affini: schede ARM Cortex-M che girano nel tuo browser."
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

La scheda gira nella scheda del tuo browser, sul motore STM32 di Velxio, alla
velocità del chip stesso: il firmware è quello che accetta una scheda reale,
compilato con il vero core Arduino `stm32` (STM32duino 3.1.0), quindi il codice
a livello di registro (chiamate `HAL_`, accesso diretto ai periferici) si compila
e si comporta come sulla tua scrivania. GPIO, interrupt, timer e PWM, `Servo`,
`tone()`, l'ADC, il DAC, ogni UART (con RTS e CTS, LIN break e clock sincrono), I2C con
SMBus, SPI, I2S, CAN, la porta USB, l'RTC, `EEPROM`, i watchdog, le modalità di
sleep, la memory protection unit e FreeRTOS funzionano, e funziona anche un
[3D World](/docs/it/worlds/overview/). Le schede STM32 sono una famiglia a
pagamento con tre sessioni di prova su un account gratuito: vedi
[piani](/docs/it/getting-started/plans/).

Un STM32 parla anche con altre schede, di qualsiasi tipo, via UART, I2C e SPI, e
può essere lo slave: `Wire.begin(8)`, oppure `SPI.setSSEL(PA4)` e
`SPI.begin(SPI_PERIPHERAL)`. Vedi
[Schede che parlano tra loro](/docs/it/circuit-editor/boards-together/).

Scegli la variante esatta che possiedi: dimensione della flash, pinout e
differenze di clock tra F103C8 e F103CB, tra F401 e F411, o tra F407VE e F407VG,
sono modellati. Le Nucleo sono disegnate come escono dalla fabbrica, ponticelli
di saldatura inclusi, e la Nucleo-F103RB gira ai 64 MHz che il core imposta per
lei, non a 72.

## Scheda per scheda

| Scheda                        | LED sulla scheda                                     | Pulsante                                                                                                            | `Serial`                                  | `Wire` SDA / SCL          |
| ----------------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- | ------------------------- |
| Blue Pill (F103C8, F103CB)    | `PC13`, acceso quando è basso                        | solo reset                                                                                                          | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Black Pill (F411, F401)       | `PC13`, acceso quando è basso                        | KEY su `PA0`, basso quando premuto (`INPUT_PULLUP`)                                                                 | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| STM32F4 Discovery             | `PD12` a `PD15`, accesi quando sono alti             | B1 su `PA0`, alto quando premuto                                                                                    | `PA2` TX, `PA3` RX                        | `PB7` / `PB8`             |
| Olimex STM32-H405             | `PC12`, acceso quando è basso                        | BUT su `PA0`, basso quando premuto                                                                                  | `PA0` TX, `PA1` RX                        | `PB7` / `PB6`             |
| Netduino 2 / Plus 2           | `PA10`, acceso quando è alto                         | SW1 su `PB11`, alto quando premuto                                                                                  | `PA0` TX, `PA1` RX                        | `PB7` / `PB6`             |
| Nucleo-F103RB, F401RE, F411RE | LD2 `PA5` (D13), acceso quando è alto                | B1 su `PC13`, basso quando premuto (pull-up sulla scheda)                                                           | `PA2` TX, `PA3` RX, verso l'ST-LINK       | `PB9` / `PB8` (D14 / D15) |
| Black F407VE / F407VG         | `LED_D2` `PA6` e `LED_D3` `PA7`, accesi quando bassi | K0 su `PE4` e K1 su `PE3`, bassi quando premuti (`INPUT_PULLUP`); K_UP su `PA0`, alto quando premuto (`INPUT_PULLDOWN`) | `PA9` TX, `PA10` RX                       | `PB9` / `PB8`             |
| Maple Mini                    | `PB1` (pin 33), acceso quando è alto                 | BUT su `PB8` (pin 32), alto quando premuto                                                                          | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Black Pill F103C8             | `PB12`, acceso quando è basso                        | solo reset                                                                                                          | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Feather STM32F405             | rosso `PC1` (13), acceso quando è alto; NeoPixel su `PC0` (8) | solo reset                                                                                                          | `PB10` TX, `PB11` RX (i pad TX e RX)      | `PB7` / `PB6`             |

Lo SPI è su `PA5` (SCK), `PA6` (MISO) e `PA7` (MOSI), tranne sulla black F407
(`PB3`, `PB4`, `PB5`, quelli dello zoccolo NRF24L01) e sulla Feather (SPI2 su
`PB13`, `PB14`, `PB15`, i suoi pad SCK, MI e MO). Su una Nucleo quei tre sono
da D13 a D11, e SCK fa lampeggiare LD2. La logica è a 3.3 V, e a 3.0 V sulla
Discovery, dove un diodo segue il regolatore: i suoi pin HIGH, i suoi pad `3V3`
e la scala piena del suo `analogRead()`. `analogRead()` restituisce da 0 a 1023
finché non si chiama `analogReadResolution(12)`. I pad analogici sono `PA0` a
`PA7`, `PB0` e `PB1` sulle pill; gli stessi più `PC0` a `PC5` sulle Nucleo, sulla
Discovery, sulla black F407, sull'Olimex e sulle Netduino; `PA0` a `PA7` e `PB0`
sulla Maple Mini (`PB1` è il suo LED); e sulla Feather solo da A0 ad A5 (`PA4` a
`PA7`, `PC4`, `PC5`), gli unici pad che il suo core mappa all'ADC. A0 ad A5 sono
`PA0`, `PA1`, `PA4`, `PB0`, `PC1`, `PC0` su una Nucleo.

## Uscite analogiche

Le schede con un F405, un F407 o un F205 hanno un DAC su `PA4` e `PA5` (A0 e A1
della Feather). Lì `analogWrite()` mette sul pin una tensione costante, non un
PWM: da 0 a 255 sono da 0 V a 3.3 V (3.0 V sulla Discovery), e lo stesso da 0 a
4095 dopo `analogWriteResolution(12)`. Un ingresso analogico sul filo, di questa
scheda o di un'altra, legge quella tensione, e la leggono anche un chip
personalizzato e l'[oscilloscopio](/docs/it/instruments/oscilloscope/).

L'uscita è fatta per un carico di 5 kohm o più: per un LED usa un altro pin,
oppure metti un transistor o un amplificatore operazionale dopo il DAC.
Collegato direttamente al DAC, un LED rosso resta spento sotto circa 1.7 V e
sopra è fioco, qui come sul banco.

## Cosa la scheda stessa mette sui suoi pin

- **Il pad di reset** (`NRST`, `RST` o `R` sulla serigrafia) funziona: il chip
  resta in reset finché il circuito lo tiene LOW, senza nessuno dei suoi pin
  pilotato, e lo sketch riparte quando viene rilasciato. Ha il proprio pull-up,
  quindi un pulsante di reset tra esso e `GND` non richiede resistenze.
- **Le resistenze saldate sulla scheda** fanno parte del circuito: 10 kohm da
  `PA12` a 3.3 V sulle Blue Pill, 4.7 kohm su `PB6` e `PB9` della Discovery,
  10 kohm su `PB6` e `PB7` della Feather, il cui I2C non ne richiede altre.
- **L'accelerometro della Discovery**, un LIS3DSH, risponde su `SPI` (`PA5`,
  `PA6`, `PA7`) con CS su `PE3`, INT1 su `PE0` e INT2 su `PE1`. Premi **Sensors**
  sotto la scheda e trascina il pad Tilt per inclinarla. X punta al bordo
  sinistro della scheda e Y a quello inferiore; da piatta, Z legge 1 g. Un nuovo
  campione viene segnalato su INT1. La sua FIFO e le sue state machine non ci
  sono, quindi INT2 non si muove mai. Tieni `PE3` HIGH mentre un altro
  componente usa `SPI`.
- **Lo slot microSD** della black F407 e della Feather ha una microSD inserita,
  sull'SDIO del chip: clock su `PC12`, comando su `PD2`, dati da `PC8` a `PC11`.
  Non c'è niente da posizionare né da cablare. Installa la libreria **STM32duino
  STM32SD**, che porta con sé FatFs, e chiama `SD.begin()` senza pin; la libreria
  `SD` è per un modulo microSD su `SPI`. Sulla microSD ci sono i file di dati del
  progetto. Il pulsante **File della scheda SD** sotto la scheda aggiunge i tuoi
  ed elenca ciò che lo sketch ha scritto. Esempio:
  [Un registro sulla scheda microSD](https://velxio.dev/example/stm32-black-f407ve-microsd).

## La porta USB

Su tutte le schede qui tranne le Nucleo, la presa USB è quella del chip, e Velxio
ha un computer all'altro capo del cavo. Apre la porta seriale della scheda, e
sente la scheda come tastiera e mouse. Quello che uno sketch ha lì si sceglie nel menu
**USB support** dell'Arduino IDE. In Velxio, fai clic destro sulla scheda e apri
**Opzioni scheda**:

| Opzioni scheda                | USB support nell'Arduino IDE             | Cosa ha lo sketch                                                      |
| ----------------------------- | ---------------------------------------- | ---------------------------------------------------------------------- |
| Cosa usa lo sketch            |                                          | `Keyboard.h` e `Mouse.h`, o `SerialUSB`, se li usa. `Serial` è la UART |
| Nessuno                       | None                                     | Niente sulla USB. `Serial` è la UART                                   |
| Porta seriale, come Serial    | CDC (generic 'Serial' supersede U(S)ART) | `Serial` sulla USB                                                     |
| Porta seriale, come SerialUSB | CDC (no generic 'Serial')                | `SerialUSB` sulla USB. `Serial` è la UART                              |
| Tastiera e mouse              | HID (keyboard and mouse)                 | `Keyboard.h` e `Mouse.h`. `Serial` è la UART                           |

Una scheda parte con la prima, e il log di compilazione dice cosa ha preso.

- **Il Monitor seriale** è il terminale della porta USB dal primo testo che lo
  sketch stampa lì, in entrambe le direzioni.
- **Quello che lo sketch stampa per primo va perso**, come sulla scheda reale. Il
  computer impiega circa 0,15 s dall'inizio di `setup()` per aprire la porta, e
  uno reale spesso ci mette di più. `while (!Serial);` lo aspetta, oppure
  `while (!SerialUSB);`.
- **Una tastiera o un mouse** qui non ha una finestra in cui scrivere. Il Monitor
  seriale dice cosa fa la scheda: `USB keyboard: Hello`, `USB mouse: moved by 20, 10`.
- **`Keyboard.println()`** scrive il testo ma non l'Invio con questo core: usa
  `Keyboard.write(KEY_RETURN)` dopo `Keyboard.print()`.
- **`Mouse`** ha bisogno di 10 ms tra due chiamate. Il computer prende un
  movimento ogni 8 ms, e il core ne scarta uno che arriva mentre un altro aspetta.

Su una **Nucleo** la presa è quella dello ST-LINK, che passa `Serial`. La USB del
chip non ha un connettore lì.

## Audio via I2S

Le schede F2 e F4 mandano l'audio a un **MAX98357A** o a un **PCM5102A** su I2S2 o
I2S3 (la F411 ha cinque I2S). Il core Arduino non ha una libreria per farlo, ma la HAL
di ST è già compilata: chiama `HAL_I2S_Init()` e `HAL_I2S_Transmit_DMA()`. Esempio:
[Una melodia con una Black Pill e un amplificatore](https://velxio.dev/example/stm32-blackpill-i2s-amplifier).

La **Discovery** ha un DAC tutto suo dietro il jack audio, un CS43L22. L'audio gli
arriva da I2S3 (MCK `PC7`, CK `PC10`, WS `PA4`, SD `PC12`) e lo sketch lo configura via
I2C all'indirizzo 0x4A (SCL `PB6`, SDA `PB9`). `PD4` è il suo reset: resta LOW finché lo
sketch non lo porta HIGH. Quello che esce dal jack lo senti dal tuo computer. Un DAC
tenuto in reset, senza clock master, spento o con le uscite cuffie disattivate resta
muto, e il monitor seriale dice quale di queste è la causa. Le schede fino alla
MB997-E01 hanno il CS43L22; la più recente, la MB997-G01, ha un WM8904 a 0x1A, che
questo esempio non configura. Esempio:
[Una melodia dal jack audio](https://velxio.dev/example/stm32-f4-discovery-audio).

## Cosa rompe uno sketch qui, e anche sulla scheda reale

- **Le librerie Adafruit TFT** (ILI9341, ST7735, ST7789): metti CS e RST su un
  pin che il core numera come pin digitale, come `PB12` e `PB10` (11 e 12, `PC3`
  e `PC2`, sulla Feather), mai su uno che numera come pin analogico. La libreria
  tiene CS e RST in un numero con segno a 8 bit, che arriva fino a 127, il core
  numera i suoi pin analogici da 192 in su, e la libreria li prende per "nessun
  pin": CS non si muove mai e lo schermo resta nero. D/C può andare ovunque. I
  pin numerati come analogici sono `PA0` a `PA7`, `PB0` e `PB1` sulle pill,
  `PA0` a `PA7` e `PB0` sulla Maple Mini, A0 ad A5 (`PA4` a `PA7`, `PC4`, `PC5`)
  sulla Feather, e `PA0` a `PA7`, `PB0`, `PB1` e `PC0` a `PC5` sulle altre schede
  (la Nucleo-F103RB numera `PA2` e `PA3` come pin digitali 1 e 0).
- **`Keypad.h`** salta o ripete tasti con il core 3.x: le sue righe non hanno
  pull-up. Aggiungi al progetto un file `hal_conf_extra.h` con
  `#define INPUT_PULLUP INPUT_PULLUP`.
- **`pulseIn()`** restituisce 0 sui pin da 8 a 15 di una porta (`PB8`...`PB15`)
  con il core 3.x. Usa un pin da 0 a 7 di una porta, come `PB1` o `PA0`, per
  l'ECHO di un HC-SR04.
- **`printf`** non gestisce i float: stampali con `Serial.print(x, 2)`.
- **FastLED** non funziona su queste schede: usa **Adafruit NeoPixel**.
- **Una linea I2C su `GND`** tiene occupato il bus, e `Wire.endTransmission()`
  restituisce 4 finché non viene rilasciata. Cerca un filo sul pin sbagliato.
- **`Wire` e uno SPI su `PB3`, `PB4`, `PB5`** non funzionano insieme su un
  STM32F103 (le Blue Pill, la Black Pill F103C8, la Maple Mini e la
  Nucleo-F103RB). Mentre I2C1 è attivo, il suo segnale di alert occupa `PB5`:
  lo SPI non invia altro che uno, e un PWM su `PB5` resta HIGH. ST lo dice
  nell'errata sheet del chip (ES096, 2.3.7), e il monitor seriale in una riga
  che inizia con `[Velxio]`. Lascia lo SPI su `PA5`, `PA6`, `PA7`, oppure metti
  `Wire` su I2C2 con `Wire.setSDA(PB11)` e `Wire.setSCL(PB10)` prima di
  `Wire.begin()`.
- **Una variabile mai impostata** ha un valore qualsiasi. La memoria di un chip
  appena acceso contiene rumore, anche qui, e un altro rumore a ogni Run: una
  variabile locale o una `malloc()` che lo sketch legge prima di scriverla dà
  qualcosa di diverso ogni volta. Le variabili globali partono da 0.
- **Una scrittura nello slot microSD** della black F407 o della Feather può
  fallire ogni tanto, un blocco da 512 byte su migliaia. STM32SD passa ogni blocco
  al chip parola per parola e, quando l'interrupt da 1 ms del core cade sulle
  prime, il chip non ha in tempo nulla da inviare e scarta il blocco. `print()` e
  `write()` restituiscono allora meno di quanto hanno ricevuto, e 0 da lì in poi,
  finché il file non viene riaperto: guarda cosa restituiscono, come fa l'esempio
  qui sopra.
- **Un buffer di byte letto come `uint64_t`, `double` o struct a un indirizzo
  dispari** ferma la scheda in `HardFault_Handler`, qui come sul chip: copia
  prima i byte con `memcpy`.
- Sull'**Olimex STM32-H405** il pulsante condivide `PA0` con il TX di `Serial`:
  uno sketch che stampa non può leggerlo. `LED_BUILTIN` non esiste sull'Olimex
  né sulle Netduino: usa il nome del pin.
- Su una **Nucleo** i pin Arduino D0 e D1 non sono collegati come esce la scheda
  (ponticelli di saldatura SB62 e SB63 aperti): `Serial` va all'ST-LINK, e un
  filo su `D0` o `D1` non raggiunge nulla. I suoi A4 e A5 sono `PC1` e `PC0`,
  non I2C. Sulla **Nucleo-F103RB** `analogWrite()` su LD2 lo accende e basta:
  `PA5` non ha un timer lì; la F401RE e la F411RE lo regolano in intensità.
- Sulla **black F407**, `D2` e `D3` sono i nomi del core per i pin Arduino 2
  e 3, quindi `const int D2 = PA6;` non compila: i LED sono `LED_D2` e
  `LED_D3`, e si accendono su LOW.
- Sulla **Black Pill F103C8** il LED è `PB12`, non `PC13`: uno sketch da Blue
  Pill che fa lampeggiare `PC13` lo lascia spento, come sulla scheda reale.
- Sulla **Feather STM32F405**, `Serial` stampa sui pad TX e RX. Per la porta
  USB-C, sceglila in **Opzioni scheda**.
- La **Maple Mini** non ha un cristallo da 32.768 kHz: un RTC impostato per
  funzionare dall'LSE non parte mai.

## Cosa il simulatore non ha

- **Un dispositivo USB di un altro tipo** rispetto a una porta seriale, una
  tastiera o un mouse. Il computer lo configura come qualsiasi altro, e poi
  nessuno ci parla.
- **Ethernet, FSMC e l'interfaccia fotocamera**.
- Il microfono della Discovery, i chip di flash SPI della black F407 e della Feather,
  e lo slot microSD della Netduino Plus 2. Un modulo microSD su `SPI` funziona su
  tutte le schede.
- Le modalità smartcard e IrDA delle UART.
- Un'alimentazione o un cristallo che falliscono: il voltage detector (PVD)
  legge l'alimentazione della scheda, che non si muove mai, e il clock security
  system non ha nulla da segnalare.

## Grafica delle schede e pinout

La grafica sulla tela e la mappa completa dei pin di ogni scheda, generate dal
simulatore:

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
