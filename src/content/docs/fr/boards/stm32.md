---
title: STM32
description: "Blue Pill, Black Pill, Nucleo, F4 Discovery et compagnie : des cartes ARM Cortex-M qui tournent dans votre navigateur."
sidebar:
  badge: PRO
  order: 6
---

Les cartes STM32 classiques, puce et carte émulées, dans votre navigateur :

| Carte                            | MCU                              | Cœur           |
| -------------------------------- | -------------------------------- | -------------- |
| **Blue Pill**                    | STM32F103C8 (64 Ko)              | Cortex-M3      |
| **Blue Pill F103CB**             | STM32F103CB (128 Ko)             | Cortex-M3      |
| **Black Pill**                   | STM32F411CE                      | Cortex-M4      |
| **Black Pill F401**              | STM32F401CE                      | Cortex-M4      |
| **STM32F4 Discovery**            | STM32F407VG                      | Cortex-M4      |
| **Olimex STM32-H405**            | STM32F405RG                      | Cortex-M4      |
| **Netduino Plus 2 / Netduino 2** | STM32F405 / F205                 | Cortex-M4 / M3 |
| **Nucleo-F103RB**                | STM32F103RB (128 Ko)             | Cortex-M3      |
| **Nucleo-F401RE**                | STM32F401RE                      | Cortex-M4      |
| **Nucleo-F411RE**                | STM32F411RE                      | Cortex-M4      |
| **Black F407VE / F407VG**        | STM32F407VE (512 Ko) / VG (1 Mo) | Cortex-M4      |
| **Maple Mini**                   | STM32F103CB (128 Ko)             | Cortex-M3      |
| **Black Pill F103C8**            | STM32F103C8 (64 Ko)              | Cortex-M3      |
| **Adafruit Feather STM32F405**   | STM32F405RG                      | Cortex-M4      |

**Langage :** Arduino C++ (le cœur STM32duino).

![STM32 Blue Pill sur le canevas Velxio](../../../../assets/docs/boards/stm32-bluepill.png)

## Où elle tourne

La carte tourne dans l'onglet de votre navigateur, sur le moteur STM32 propre à
Velxio, à la vitesse de la puce elle-même : le firmware est celui qu'accepte une
carte réelle, compilé avec le vrai cœur Arduino `stm32` (STM32duino 3.1.0), si
bien que le code au niveau des registres (appels `HAL_`, accès direct aux
périphériques) se compile et se comporte comme sur votre bureau. GPIO, interruptions,
timers et PWM, `Servo`, `tone()`, l'ADC, le DAC, chaque UART (avec RTS et CTS, les breaks
LIN et l'horloge synchrone), I2C avec SMBus, SPI, I2S, CAN, le port USB, la RTC,
`EEPROM`, les chiens de garde, les modes de veille, l'unité de protection mémoire
et FreeRTOS fonctionnent, et un [3D World](/docs/fr/worlds/overview/) aussi. Les
cartes STM32 forment une famille payante avec trois sessions d'essai sur un compte
gratuit : voir [les formules](/docs/fr/getting-started/plans/).

Une STM32 parle aussi à d'autres cartes, de toute sorte, par UART, I2C et SPI, et
elle peut être l'esclave : `Wire.begin(8)`, ou `SPI.setSSEL(PA4)` et
`SPI.begin(SPI_PERIPHERAL)`. Voir
[Des cartes qui se parlent](/docs/fr/circuit-editor/boards-together/).

Choisissez la variante exacte que vous possédez : la taille de la flash, le
brochage et les différences d'horloge entre la F103C8 et la F103CB, la F401 et la
F411, ou la F407VE et la F407VG, sont modélisés. Les Nucleo sont dessinées telles
qu'elles sortent d'usine, ponts de soudure compris, et la Nucleo-F103RB tourne à
64 MHz, la fréquence que le cœur lui configure, pas à 72.

## Carte par carte

| Carte                         | LED sur la carte                                     | Bouton                                                                                                              | `Serial`                                  | `Wire` SDA / SCL          |
| ----------------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- | ------------------------- |
| Blue Pill (F103C8, F103CB)    | `PC13`, allumée à l'état bas                         | réinitialisation uniquement                                                                                         | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Black Pill (F411, F401)       | `PC13`, allumée à l'état bas                         | KEY sur `PA0`, bas quand appuyé (`INPUT_PULLUP`)                                                                    | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| STM32F4 Discovery             | `PD12` à `PD15`, allumées à l'état haut              | B1 sur `PA0`, haut quand appuyé                                                                                     | `PA2` TX, `PA3` RX                        | `PB7` / `PB8`             |
| Olimex STM32-H405             | `PC12`, allumée à l'état bas                         | BUT sur `PA0`, bas quand appuyé                                                                                     | `PA0` TX, `PA1` RX                        | `PB7` / `PB6`             |
| Netduino 2 / Plus 2           | `PA10`, allumée à l'état haut                        | SW1 sur `PB11`, haut quand appuyé                                                                                   | `PA0` TX, `PA1` RX                        | `PB7` / `PB6`             |
| Nucleo-F103RB, F401RE, F411RE | LD2 `PA5` (D13), allumée à l'état haut               | B1 sur `PC13`, bas quand appuyé (pull-up sur la carte)                                                              | `PA2` TX, `PA3` RX, vers le ST-LINK       | `PB9` / `PB8` (D14 / D15) |
| Black F407VE / F407VG         | `LED_D2` `PA6` et `LED_D3` `PA7`, allumées à l'état bas | K0 sur `PE4` et K1 sur `PE3`, bas quand appuyé (`INPUT_PULLUP`) ; K_UP sur `PA0`, haut quand appuyé (`INPUT_PULLDOWN`) | `PA9` TX, `PA10` RX                       | `PB9` / `PB8`             |
| Maple Mini                    | `PB1` (broche 33), allumée à l'état haut             | BUT sur `PB8` (broche 32), haut quand appuyé                                                                        | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Black Pill F103C8             | `PB12`, allumée à l'état bas                         | réinitialisation uniquement                                                                                         | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`             |
| Feather STM32F405             | rouge `PC1` (13), allumée à l'état haut ; NeoPixel sur `PC0` (8) | réinitialisation uniquement                                                                                         | `PB10` TX, `PB11` RX (les pads TX et RX)  | `PB7` / `PB6`             |

Le SPI est sur `PA5` (SCK), `PA6` (MISO) et `PA7` (MOSI), sauf sur la black
F407 (`PB3`, `PB4`, `PB5`, ceux du support NRF24L01) et sur la Feather (SPI2 sur
`PB13`, `PB14`, `PB15`, ses pads SCK, MI et MO). Sur une Nucleo, ces trois-là sont
D13 à D11, et SCK fait clignoter LD2. La logique est en 3,3 V, et en 3,0 V sur la
Discovery, où une diode suit le régulateur : ses broches HIGH, ses pads `3V3` et
la pleine échelle de son `analogRead()`. `analogRead()` renvoie 0 à 1023
jusqu'à `analogReadResolution(12)`. Les pads analogiques sont `PA0` à `PA7`, `PB0` et
`PB1` sur les pills ; les mêmes plus `PC0` à `PC5` sur les Nucleo, la Discovery, la
black F407, l'Olimex et les Netduino ; `PA0` à `PA7` et `PB0` sur la Maple
Mini (`PB1` est sa LED) ; et sur la Feather seulement A0 à A5 (`PA4` à `PA7`, `PC4`,
`PC5`), les seuls pads que son cœur associe à l'ADC. A0 à A5 sont `PA0`, `PA1`, `PA4`,
`PB0`, `PC1`, `PC0` sur une Nucleo.

## Sorties analogiques

Les cartes à F405, F407 ou F205 ont un DAC sur `PA4` et `PA5` (A0 et A1 de la
Feather). `analogWrite()` y met sur la broche une tension continue, pas un PWM : 0 à
255 donnent 0 V à 3,3 V (3,0 V sur la Discovery), et 0 à 4095 de même après
`analogWriteResolution(12)`. Une entrée analogique reliée à la broche, de cette
carte ou d'une autre, lit cette tension, tout comme une puce personnalisée et
l'[oscilloscope](/docs/fr/instruments/oscilloscope/).

La sortie est faite pour une charge de 5 kohm ou plus : pour une LED, prenez une
autre broche, ou mettez un transistor ou un amplificateur opérationnel derrière le
DAC. Branchée directement sur le DAC, une LED rouge reste éteinte en dessous
d'environ 1,7 V et éclaire faiblement au-dessus, ici comme sur le banc.

## Ce que la carte elle-même met sur ses broches

- **Le pad de réinitialisation** (`NRST`, `RST` ou `R` sur la sérigraphie) fonctionne :
  la puce reste en réinitialisation tant que le circuit le maintient à l'état BAS,
  sans aucune de ses broches pilotée, et le sketch redémarre quand on le relâche.
  Il a son propre pull-up, donc un bouton de réinitialisation entre lui et `GND` n'a
  besoin d'aucune résistance.
- **Les résistances soudées sur la carte** font partie du circuit : 10 kohm de
  `PA12` à 3,3 V sur les Blue Pill, 4,7 kohm sur `PB6` et `PB9` de la Discovery,
  10 kohm sur `PB6` et `PB7` de la Feather, dont l'I2C n'en demande pas plus.
- **L'accéléromètre de la Discovery**, un LIS3DSH, répond sur `SPI` (`PA5`, `PA6`,
  `PA7`) avec CS sur `PE3`, INT1 sur `PE0` et INT2 sur `PE1`. Appuyez sur **Sensors**
  sous la carte et faites glisser le pad Tilt pour l'incliner. X pointe vers le bord
  gauche de la carte et Y vers le bord inférieur ; à plat, Z lit 1 g. Un nouvel
  échantillon est signalé sur INT1. Sa FIFO et ses machines à états ne sont pas là,
  donc INT2 ne bouge jamais. Gardez `PE3` HIGH pendant qu'un autre composant utilise `SPI`.
- **L'emplacement microSD** de la black F407 et de la Feather contient une carte, sur
  le SDIO de la puce : horloge sur `PC12`, commande sur `PD2`, données sur `PC8` à
  `PC11`. Il n'y a rien à placer ni à câbler. Installez la bibliothèque **STM32duino
  STM32SD**, qui apporte FatFs, et appelez `SD.begin()` sans broche ; la bibliothèque
  `SD` est pour un module microSD sur `SPI`. La carte contient les fichiers de données
  du projet. Le bouton **Fichiers de la carte SD** sous la carte ajoute les vôtres et
  liste ce que le sketch a écrit. Exemple :
  [Un journal sur la carte microSD](https://velxio.dev/example/stm32-black-f407ve-microsd).

## Le port USB

Sur toutes les cartes ici sauf les Nucleo, la prise USB est celle de la puce, et
Velxio a un ordinateur à l'autre bout du câble. Il ouvre le port série de la carte,
et il entend la carte comme un clavier et une souris. Ce qu'un sketch y trouve se
choisit dans le menu **USB support** de l'IDE Arduino. Dans Velxio, faites un clic
droit sur la carte et ouvrez **Options de la carte** :

| Options de la carte               | USB support dans l'IDE Arduino           | Ce dont le sketch dispose                                                        |
| --------------------------------- | ---------------------------------------- | -------------------------------------------------------------------------------- |
| Ce que le sketch utilise          |                                          | `Keyboard.h` et `Mouse.h`, ou `SerialUSB`, s'il les utilise. `Serial` est l'UART |
| Aucun                             | None                                     | Rien sur l'USB. `Serial` est l'UART                                              |
| Port série, en tant que Serial    | CDC (generic 'Serial' supersede U(S)ART) | `Serial` sur l'USB                                                               |
| Port série, en tant que SerialUSB | CDC (no generic 'Serial')                | `SerialUSB` sur l'USB. `Serial` est l'UART                                       |
| Clavier et souris                 | HID (keyboard and mouse)                 | `Keyboard.h` et `Mouse.h`. `Serial` est l'UART                                   |

Une carte démarre avec la première, et le journal de compilation dit ce qu'elle a pris.

- **Le Moniteur série** est le terminal du port USB dès le premier texte que le
  sketch y imprime, dans les deux sens.
- **Ce que le sketch imprime en premier est perdu**, comme sur la carte réelle.
  L'ordinateur met environ 0,15 s depuis le début de `setup()` pour ouvrir le port,
  et un vrai met souvent plus longtemps. `while (!Serial);` l'attend, ou
  `while (!SerialUSB);`.
- **Un clavier ou une souris** n'a pas de fenêtre où taper ici. Le Moniteur série dit
  ce que fait la carte : `USB keyboard: Hello`, `USB mouse: moved by 20, 10`.
- **`Keyboard.println()`** tape le texte mais pas Entrée avec ce cœur : utilisez
  `Keyboard.write(KEY_RETURN)` après `Keyboard.print()`.
- **`Mouse`** a besoin de 10 ms entre deux appels. L'ordinateur prend un mouvement
  toutes les 8 ms, et le cœur en abandonne un qui arrive pendant qu'un autre attend.

Sur un **Nucleo**, la prise est celle du ST-LINK, qui transmet `Serial`. L'USB de la
puce n'a pas de connecteur là.

## Le son par I2S

Les cartes F2 et F4 envoient du son à un **MAX98357A** ou à un **PCM5102A** par I2S2 ou
I2S3 (la F411 a cinq I2S). Le core Arduino n'a pas de bibliothèque pour cela, mais la
HAL de ST est déjà compilée : appelez `HAL_I2S_Init()` et `HAL_I2S_Transmit_DMA()`.
Exemple : [Une mélodie avec une Black Pill et un amplificateur](https://velxio.dev/example/stm32-blackpill-i2s-amplifier).

La **Discovery** a son propre DAC derrière la prise audio, un CS43L22. Le son lui arrive
par I2S3 (MCK `PC7`, CK `PC10`, WS `PA4`, SD `PC12`) et le sketch le configure par I2C à
l'adresse 0x4A (SCL `PB6`, SDA `PB9`). `PD4` est son reset : LOW tant que le sketch ne le
met pas à HIGH. Ce que joue la prise sort par le son de votre ordinateur. Un DAC maintenu
en reset, sans horloge maîtresse, éteint ou dont les sorties casque sont coupées reste
muet, et le moniteur série dit lequel de ces cas s'applique. Les cartes jusqu'à la
MB997-E01 ont le CS43L22 ; la plus récente, la MB997-G01, a un WM8904 à l'adresse 0x1A,
que cet exemple ne configure pas. Exemple :
[Une mélodie par la prise audio](https://velxio.dev/example/stm32-f4-discovery-audio).

## Ce qui casse un sketch ici, et sur la vraie carte aussi

- **Les bibliothèques TFT Adafruit** (ILI9341, ST7735, ST7789) : mettez CS et RST sur une
  broche que le cœur numérote comme broche numérique, comme `PB12` et `PB10` (11 et 12, `PC3`
  et `PC2`, sur la Feather), jamais sur une broche qu'il numérote comme broche analogique. La
  bibliothèque garde CS et RST dans un nombre signé de 8 bits, qui va jusqu'à 127, le
  cœur numérote ses broches analogiques à partir de 192, et la bibliothèque les prend pour « aucune
  broche » : CS ne bouge jamais et l'écran reste noir. D/C peut aller n'importe où. Les broches
  numérotées comme analogiques sont `PA0` à `PA7`, `PB0` et `PB1` sur les pills, `PA0` à
  `PA7` et `PB0` sur la Maple Mini, A0 à A5 (`PA4` à `PA7`, `PC4`, `PC5`) sur
  la Feather, et `PA0` à `PA7`, `PB0`, `PB1` et `PC0` à `PC5` sur les autres
  cartes (la Nucleo-F103RB numérote `PA2` et `PA3` comme broches numériques 1 et 0).
- **`Keypad.h`** rate ou répète des touches avec le cœur 3.x : ses lignes n'ont pas de
  pull-up. Ajoutez un fichier `hal_conf_extra.h` au projet avec
  `#define INPUT_PULLUP INPUT_PULLUP`.
- **`pulseIn()`** renvoie 0 sur les broches 8 à 15 d'un port (`PB8`...`PB15`) avec le
  cœur 3.x. Utilisez une broche 0 à 7 d'un port, comme `PB1` ou `PA0`, pour l'ECHO
  d'un HC-SR04.
- **`printf`** n'a pas de flottants : imprimez-les avec `Serial.print(x, 2)`.
- **FastLED** ne fonctionne pas sur ces cartes : utilisez **Adafruit NeoPixel**.
- **Une ligne I2C sur `GND`** garde le bus occupé, et `Wire.endTransmission()`
  renvoie 4 jusqu'à ce qu'on la relâche. Cherchez un fil sur la mauvaise broche.
- **`Wire` et un SPI sur `PB3`, `PB4`, `PB5`** ne fonctionnent pas ensemble sur une
  STM32F103 (les Blue Pill, la Black Pill F103C8, la Maple Mini et la
  Nucleo-F103RB). Tant qu'I2C1 est actif, son signal d'alerte occupe `PB5` : le SPI n'envoie
  que des uns, et un PWM sur `PB5` reste HIGH. ST le dit dans l'errata de la puce
  (ES096, 2.3.7), et le moniteur série dans une ligne qui commence par
  `[Velxio]`. Laissez le SPI sur `PA5`, `PA6`, `PA7`, ou mettez `Wire` sur I2C2 avec
  `Wire.setSDA(PB11)` et `Wire.setSCL(PB10)` avant `Wire.begin()`.
- **Une variable jamais initialisée** a n'importe quelle valeur. La mémoire d'une puce qui vient
  d'être allumée contient du bruit, ici aussi, et un autre bruit à chaque Run : une
  variable locale ou un `malloc()` que le sketch lit avant de l'écrire donne
  autre chose à chaque fois. Les variables globales commencent à 0.
- **Une écriture dans l'emplacement microSD** de la black F407 ou de la Feather peut
  échouer de temps en temps, un bloc de 512 octets sur des milliers. STM32SD donne
  chaque bloc à la puce mot par mot et, quand l'interruption de 1 ms du core tombe sur
  les premiers, la puce n'a rien à envoyer à temps et abandonne le bloc. `print()` et
  `write()` renvoient alors moins que ce qu'ils ont reçu, puis 0, jusqu'à ce que le
  fichier soit rouvert : regardez ce qu'ils renvoient, comme le fait l'exemple
  ci-dessus.
- **Un tampon d'octets lu comme un `uint64_t`, un `double` ou une structure à une adresse
  impaire** arrête la carte dans `HardFault_Handler`, ici comme sur la puce : copiez
  d'abord les octets avec `memcpy`.
- Sur l'**Olimex STM32-H405**, le bouton partage `PA0` avec le TX de `Serial` : un
  sketch qui imprime ne peut pas le lire. `LED_BUILTIN` n'existe pas sur l'Olimex
  ni sur les Netduino : utilisez le nom de la broche.
- Sur une **Nucleo**, les broches Arduino D0 et D1 ne sont pas connectées telles que la carte
  sort d'usine (ponts de soudure SB62 et SB63 ouverts) : `Serial` va vers le ST-LINK, et
  un fil sur `D0` ou `D1` n'atteint rien. Ses A4 et A5 sont `PC1` et `PC0`,
  pas de l'I2C. Sur la **Nucleo-F103RB**, `analogWrite()` sur LD2 ne fait que l'allumer ou
  l'éteindre : `PA5` n'a pas de timer là ; la F401RE et la F411RE la gradue.
- Sur la **black F407**, `D2` et `D3` sont les noms du cœur pour les broches Arduino 2
  et 3, donc `const int D2 = PA6;` ne compile pas : les LED sont `LED_D2` et
  `LED_D3`, et elles s'allument à l'état BAS.
- Sur la **Black Pill F103C8**, la LED est `PB12`, pas `PC13` : un sketch de Blue Pill
  qui fait clignoter `PC13` la laisse éteinte, comme sur la vraie carte.
- Sur la **Feather STM32F405**, `Serial` imprime sur les pads TX et RX. Pour le
  port USB-C, choisissez-le dans **Options de la carte**.
- La **Maple Mini** n'a pas de quartz 32,768 kHz : une RTC réglée pour tourner sur le
  LSE ne démarre jamais.

## Ce que le simulateur n'a pas

- **Un périphérique USB d'un autre type** qu'un port série, un clavier ou une
  souris. L'ordinateur l'installe comme n'importe quel autre, puis rien ne lui
  parle.
- **Ethernet, FSMC et l'interface caméra**.
- Le microphone de la Discovery, les puces de flash SPI de la black F407 et de la
  Feather, et l'emplacement microSD de la Netduino Plus 2. Un module microSD sur `SPI`
  fonctionne sur toutes les cartes.
- Les modes smartcard et IrDA des UART.
- Une alimentation ou un quartz qui tombe en panne : le détecteur de tension (PVD) lit l'alimentation
  de la carte, qui ne bouge jamais, et le système de sécurité d'horloge n'a rien à signaler.

## Illustration des cartes et brochages

L'illustration de chaque carte sur le canevas et sa carte complète des broches, générées depuis le simulateur :

[Blue Pill F103C8](/docs/fr/boards/reference/stm32-bluepill/) ·
[Blue Pill F103CB](/docs/fr/boards/reference/stm32-bluepill-f103cb/) ·
[Black Pill F411CE](/docs/fr/boards/reference/stm32-blackpill/) ·
[Black Pill F401CE](/docs/fr/boards/reference/stm32-blackpill-f401/) ·
[F4 Discovery](/docs/fr/boards/reference/stm32-f4-discovery/) ·
[Olimex H405](/docs/fr/boards/reference/stm32-olimex-h405/) ·
[Netduino Plus 2](/docs/fr/boards/reference/stm32-netduino-plus2/) ·
[Netduino 2](/docs/fr/boards/reference/stm32-netduino2/) ·
[Nucleo-F103RB](/docs/fr/boards/reference/stm32-nucleo-f103rb/) ·
[Nucleo-F401RE](/docs/fr/boards/reference/stm32-nucleo-f401re/) ·
[Nucleo-F411RE](/docs/fr/boards/reference/stm32-nucleo-f411re/) ·
[Black F407VE](/docs/fr/boards/reference/stm32-black-f407ve/) ·
[Black F407VG](/docs/fr/boards/reference/stm32-black-f407vg/) ·
[Maple Mini](/docs/fr/boards/reference/stm32-maple-mini/) ·
[Black Pill F103C8](/docs/fr/boards/reference/stm32-blackpill-f103c8/) ·
[Feather STM32F405](/docs/fr/boards/reference/stm32-feather-f405/)
