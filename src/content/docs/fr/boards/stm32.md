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

**Langage :** Arduino C++ (le cœur STM32duino).

![STM32 Blue Pill sur le canevas Velxio](../../../../assets/docs/boards/stm32-bluepill.png)

## Où elle tourne

La carte tourne dans l'onglet de votre navigateur, sur le moteur STM32 propre à Velxio, à la
vitesse de la puce elle-même : le firmware est celui qu'accepte une vraie carte, compilé avec le
vrai cœur Arduino `stm32` (STM32duino 3.1.0), si bien que le code au niveau des registres (appels
`HAL_`, accès direct aux périphériques) se compile et se comporte comme sur votre bureau. GPIO,
interruptions, timers et PWM, `Servo`, `tone()`, l'ADC, tous les UART, I2C,
SPI, la RTC, `EEPROM`, les watchdogs, les modes de veille et FreeRTOS fonctionnent, et
un [3D World](/docs/fr/worlds/overview/) aussi. Les cartes STM32 forment une famille payante
avec trois sessions d'essai sur un compte gratuit : voir
[les formules](/docs/fr/getting-started/plans/).

Choisissez la variante exacte que vous possédez : la taille de la flash, le brochage et les
différences d'horloge entre la F103C8 et la F103CB, entre la F401 et la F411, ou entre la
F407VE et la F407VG, sont modélisés. Les Nucleo sont dessinées telles qu'elles sortent
d'usine, ponts de soudure compris, et la Nucleo-F103RB tourne aux 64 MHz que le cœur
configure pour elle, pas à 72.

## Carte par carte

| Carte                         | LED sur la carte                                                     | Bouton                                                                                                                  | `Serial`                                      | `Wire` SDA / SCL          |
| ----------------------------- | -------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- | --------------------------------------------- | ------------------------- |
| Blue Pill (F103C8, F103CB)    | `PC13`, allumée à l'état bas                                         | réinitialisation uniquement                                                                                             | `PA9` TX, `PA10` RX                           | `PB7` / `PB6`             |
| Black Pill (F411, F401)       | `PC13`, allumée à l'état bas                                         | KEY sur `PA0`, bas quand appuyé (`INPUT_PULLUP`)                                                                        | `PA9` TX, `PA10` RX                           | `PB7` / `PB6`             |
| STM32F4 Discovery             | `PD12` à `PD15`, allumées à l'état haut                              | B1 sur `PA0`, haut quand appuyé                                                                                         | `PA2` TX, `PA3` RX                            | `PB7` / `PB8`             |
| Olimex STM32-H405             | `PC12`, allumée à l'état bas                                         | BUT sur `PA0`, bas quand appuyé                                                                                         | `PA0` TX, `PA1` RX                            | `PB7` / `PB6`             |
| Netduino 2 / Plus 2           | `PA10`, allumée à l'état haut                                        | SW1 sur `PB11`, haut quand appuyé                                                                                       | `PA0` TX, `PA1` RX                            | `PB7` / `PB6`             |
| Nucleo-F103RB, F401RE, F411RE | LD2 `PA5` (D13), allumée à l'état haut                               | B1 sur `PC13`, bas quand appuyé (pull-up sur la carte)                                                                  | `PA2` TX, `PA3` RX, vers le ST-LINK           | `PB9` / `PB8` (D14 / D15) |
| Black F407VE / F407VG         | `LED_D2` `PA6` et `LED_D3` `PA7`, allumées à l'état bas              | K0 sur `PE4` et K1 sur `PE3`, bas quand appuyés (`INPUT_PULLUP`) ; K_UP sur `PA0`, haut quand appuyé (`INPUT_PULLDOWN`) | `PA9` TX, `PA10` RX                           | `PB9` / `PB8`             |
| Maple Mini                    | `PB1` (broche 33), allumée à l'état haut                             | BUT sur `PB8` (broche 32), haut quand appuyé                                                                            | `PA9` TX, `PA10` RX                           | `PB7` / `PB6`             |
| Black Pill F103C8             | `PB12`, allumée à l'état bas                                         | réinitialisation uniquement                                                                                             | `PA9` TX, `PA10` RX                           | `PB7` / `PB6`             |
| Feather STM32F405             | rouge sur `PC1` (13), allumée à l'état haut ; NeoPixel sur `PC0` (8) | réinitialisation uniquement                                                                                             | `PB10` TX, `PB11` RX (les pastilles TX et RX) | `PB7` / `PB6`             |

Le SPI est sur `PA5` (SCK), `PA6` (MISO) et `PA7` (MOSI), sauf sur la F407 noire (`PB3`,
`PB4`, `PB5`, ceux du support du NRF24L01) et sur la Feather (SPI2 sur `PB13`, `PB14`,
`PB15`, ses pastilles SCK, MI et MO). Sur une Nucleo, ces trois broches sont D13 à D11,
et SCK fait scintiller LD2. La logique est en 3,3 V. `analogRead()` renvoie de 0 à
1023 jusqu'à `analogReadResolution(12)`. Les broches analogiques sont `PA0` à
`PA7`, `PB0` et `PB1` sur les cartes au format pilule ; les mêmes plus `PC0` à
`PC5` sur les Nucleo, la Discovery, la F407 noire, l'Olimex et les Netduino ;
`PA0` à `PA7` et `PB0` sur la Maple Mini (`PB1` est sa LED) ; et sur la Feather
seulement A0 à A5 (`PA4` à `PA7`, `PC4`, `PC5`), les seules pastilles que son cœur
relie à l'ADC. A0 à A5 sont `PA0`, `PA1`, `PA4`, `PB0`, `PC1`, `PC0` sur une
Nucleo.

## Ce qui casse un sketch ici, et sur la vraie carte aussi

- **Les bibliothèques TFT Adafruit** (ILI9341, ST7735, ST7789) : placez CS et RST
  sur une broche que le cœur numérote comme numérique, comme `PB12` et `PB10` (11
  et 12, `PC3` et `PC2`, sur la Feather), jamais sur une broche qu'il numérote
  comme analogique. La bibliothèque stocke CS et RST dans un nombre signé de 8
  bits, qui va jusqu'à 127, le cœur numérote ses broches analogiques à partir de
  192, et la bibliothèque les prend pour « pas de broche » : CS ne bouge jamais et
  l'écran reste noir. D/C peut aller n'importe où. Les broches numérotées comme
  analogiques sont `PA0` à `PA7`, `PB0` et `PB1` sur les cartes au format pilule,
  `PA0` à `PA7` et `PB0` sur la Maple Mini, A0 à A5 (`PA4` à `PA7`, `PC4`, `PC5`)
  sur la Feather, et `PA0` à `PA7`, `PB0`, `PB1` et `PC0` à `PC5` sur les autres
  cartes (la Nucleo-F103RB numérote `PA2` et `PA3` comme broches numériques 1 et
  0).
- **`Keypad.h`** rate ou répète des touches avec le cœur 3.x : ses lignes n'ont pas de
  pull-up. Ajoutez un fichier `hal_conf_extra.h` au projet avec
  `#define INPUT_PULLUP INPUT_PULLUP`.
- **`pulseIn()`** renvoie 0 sur les broches 8 à 15 d'un port (`PB8`...`PB15`) avec le
  cœur 3.x. Pour l'ECHO d'un HC-SR04, utilisez une broche de 0 à 7 d'un port, comme `PB1`
  ou `PA0`.
- **`printf`** ne gère pas les flottants : affichez-les avec `Serial.print(x, 2)`.
- **FastLED** ne fonctionne pas sur ces cartes : utilisez **Adafruit NeoPixel**.
- **Un tampon d'octets lu comme un `uint64_t`, un `double` ou une structure à une adresse
  impaire** bloque la carte dans `HardFault_Handler`, ici comme sur la puce : copiez
  d'abord les octets avec `memcpy`.
- Sur l'**Olimex STM32-H405**, le bouton partage `PA0` avec le TX de `Serial` : un
  sketch qui affiche quelque chose ne peut pas le lire. `LED_BUILTIN` n'existe pas sur l'Olimex
  ni sur les Netduinos : utilisez le nom de la broche.
- Sur une **Nucleo** telle qu'elle sort d'usine, les broches Arduino D0 et D1 ne sont
  pas reliées (ponts de soudure SB62 et SB63 ouverts) : `Serial` va au ST-LINK, et un
  fil sur `D0` ou `D1` n'atteint rien. Ses A4 et A5 sont `PC1` et `PC0`, pas l'I2C. Sur
  la **Nucleo-F103RB**, `analogWrite()` sur LD2 ne fait que l'allumer ou l'éteindre :
  sur cette puce, `PA5` n'a pas de timer ; les F401RE et F411RE en font varier la luminosité.
- Sur la **F407 noire**, `D2` et `D3` sont les noms que le cœur donne aux broches
  Arduino 2 et 3, donc `const int D2 = PA6;` ne compile pas : les LED sont `LED_D2` et
  `LED_D3`, et elles s'allument à LOW.
- Sur la **Black Pill F103C8**, la LED est `PB12`, pas `PC13` : un sketch de Blue Pill
  qui fait clignoter `PC13` la laisse éteinte, comme sur la vraie carte.
- Sur la **Feather STM32F405**, `Serial` écrit sur les pastilles TX et RX, pas sur le
  port USB-C.
- La **Maple Mini** n'a pas de quartz de 32,768 kHz : une RTC réglée pour tourner sur le
  LSE ne démarre jamais.

## Ce que le simulateur n'a pas

- **USB** : `Serial` sur USB CDC, `Keyboard` et `Mouse`. `Serial` passe par un
  UART, comme dans le tableau ci-dessus.
- La puce comme **esclave I2C ou SPI** d'une autre carte : reliez deux cartes par UART.
- L'accéléromètre, le DAC audio et le microphone propres à la Discovery, ainsi que les
  lecteurs microSD et les puces de flash SPI de la F407 noire et de la Feather.
- Les modes multi-ADC, ainsi que les entrées tamper et time-stamp de la RTC.

## Illustrations des cartes et brochages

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
