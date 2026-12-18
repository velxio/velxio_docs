---
title: STM32
description: "Blue Pill, Black Pill, F4 Discovery et compagnie : des cartes ARM Cortex-M qui tournent dans votre navigateur."
sidebar:
  badge: PRO
  order: 6
---

Les cartes STM32 classiques pour amateurs, puce et carte émulées, dans votre navigateur :

| Carte                            | MCU                  | Cœur           |
| -------------------------------- | -------------------- | -------------- |
| **Blue Pill**                    | STM32F103C8 (64 KB)  | Cortex-M3      |
| **Blue Pill F103CB**             | STM32F103CB (128 KB) | Cortex-M3      |
| **Black Pill**                   | STM32F411CE          | Cortex-M4      |
| **Black Pill F401**              | STM32F401CE          | Cortex-M4      |
| **STM32F4 Discovery**            | STM32F407VG          | Cortex-M4      |
| **Olimex STM32-H405**            | STM32F405RG          | Cortex-M4      |
| **Netduino Plus 2 / Netduino 2** | STM32F405 / F205     | Cortex-M4 / M3 |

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

Choisissez la variante exacte que vous possédez : la taille de la flash, le brochage et les différences d'horloge
entre la F103C8 et la F103CB, ou entre la F401 et la F411, sont modélisés.

## Carte par carte

| Carte                      | LED sur la carte                | Bouton                                          | `Serial`            | `Wire` SDA / SCL |
| -------------------------- | ------------------------------- | ----------------------------------------------- | ------------------- | ---------------- |
| Blue Pill (F103C8, F103CB) | `PC13`, allumée à l'état bas    | réinitialisation uniquement                     | `PA9` TX, `PA10` RX | `PB7` / `PB6`    |
| Black Pill (F411, F401)    | `PC13`, allumée à l'état bas    | KEY sur `PA0`, bas quand appuyé (`INPUT_PULLUP`) | `PA9` TX, `PA10` RX | `PB7` / `PB6`    |
| STM32F4 Discovery          | `PD12` à `PD15`, allumées à l'état haut | B1 sur `PA0`, haut quand appuyé                  | `PA2` TX, `PA3` RX  | `PB7` / `PB8`    |
| Olimex STM32-H405          | `PC12`, allumée à l'état bas    | BUT sur `PA0`, bas quand appuyé                  | `PA0` TX, `PA1` RX  | `PB7` / `PB6`    |
| Netduino 2 / Plus 2        | `PA10`, allumée à l'état haut   | SW1 sur `PB11`, haut quand appuyé                | `PA0` TX, `PA1` RX  | `PB7` / `PB6`    |

Le SPI est sur `PA5` (SCK), `PA6` (MISO) et `PA7` (MOSI) sur toutes les cartes. La logique est
en 3,3 V. `analogRead()` renvoie de 0 à 1023 jusqu'à `analogReadResolution(12)` ; les
broches analogiques sont `PA0` à `PA7`, `PB0` et `PB1`, plus `PC0` à `PC5` sur la
Discovery, l'Olimex et les Netduinos.

## Ce qui casse un sketch ici, et sur la vraie carte aussi

- **Les bibliothèques TFT Adafruit** (ILI9341, ST7735, ST7789) : placez CS et RST sur une
  broche numérique ordinaire comme `PB12` et `PB10`, jamais sur `PA0` à `PA7`, `PB0`
  ou `PB1`. La bibliothèque stocke ces broches dans un nombre signé de 8 bits, le cœur
  numérote les broches analogiques au-delà de 127, et la bibliothèque les prend pour « pas de broche » :
  CS ne bouge jamais et l'écran reste noir. D/C peut aller n'importe où.
- **`Keypad.h`** rate ou répète des touches avec le cœur 3.x : ses lignes n'ont pas de
  pull-up. Ajoutez un fichier `hal_conf_extra.h` au projet avec
  `#define INPUT_PULLUP INPUT_PULLUP`.
- **`pulseIn()`** renvoie 0 sur les broches 8 à 15 d'un port (`PB8`...`PB15`) avec le
  cœur 3.x. Utilisez `PB1` ou `PA0` pour l'ECHO d'un HC-SR04.
- **`printf`** ne gère pas les flottants : affichez-les avec `Serial.print(x, 2)`.
- **FastLED** ne fonctionne pas sur ces cartes : utilisez **Adafruit NeoPixel**.
- **Un tampon d'octets lu comme un `uint64_t`, un `double` ou une structure à une adresse
  impaire** bloque la carte dans `HardFault_Handler`, ici comme sur la puce : copiez
  d'abord les octets avec `memcpy`.
- Sur l'**Olimex STM32-H405**, le bouton partage `PA0` avec le TX de `Serial` : un
  sketch qui affiche quelque chose ne peut pas le lire. `LED_BUILTIN` n'existe pas sur l'Olimex
  ni sur les Netduinos : utilisez le nom de la broche.

## Ce que le simulateur n'a pas

- **USB** : `Serial` sur USB CDC, `Keyboard` et `Mouse`. `Serial` passe par un
  UART, comme dans le tableau ci-dessus.
- La puce comme **esclave I2C ou SPI** d'une autre carte : reliez deux cartes par UART.
- L'accéléromètre, le DAC audio et le microphone propres à la Discovery.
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
[Netduino 2](/docs/fr/boards/reference/stm32-netduino2/)
