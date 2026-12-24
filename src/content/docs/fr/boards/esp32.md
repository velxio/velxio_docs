---
title: ESP32 (classique)
description: "ESP32 DevKit V1, DevKit-C V4, ESP32-CAM et Wemos Lolin32 Lite."
sidebar:
  order: 3
---

L'ESP32 Xtensa d'origine à double cœur — le cheval de bataille du catalogue, avec
**WiFi et Bluetooth** disponibles dans le simulateur.

| Carte                  | Points forts                                             |
| ---------------------- | -------------------------------------------------------- |
| **ESP32 DevKit V1**    | Le devkit standard à 30 broches ; LED intégrée sur GPIO2 |
| **ESP32 DevKit-C V4**  | Devkit officiel Espressif, 38 GPIO                       |
| **ESP32-CAM**          | ESP32 + module caméra 2 MP + emplacement microSD         |
| **Wemos Lolin32 Lite** | Compact, empreinte chargeur LiPo                         |

**Langages :** Arduino C++, MicroPython, ESP-IDF — changez avec le
[sélecteur de langage](/docs/fr/programming/languages/) de la barre d'outils.

## Ce qui fonctionne

- **WiFi** : rejoignez `Velxio-GUEST` et accédez à l'internet réel — voir
  [ESP32 WiFi](/docs/fr/wifi-iot/esp32-wifi/).
- **Périphériques** : GPIO, PWM (LEDC), ADC, I2C, SPI, UART, et la
  machinerie de temporisation/interruptions — votre firmware démarre avec le journal ROM réel.
- **Sorties analogiques** : GPIO25 et GPIO26 sont le DAC de la puce.
  `dacWrite(25, v)` y met une tension continue, de 0 V à 3,3 V pour des valeurs de 0
  à 255, alors que `analogWrite()` produit un PWM. Une entrée analogique reliée à la
  broche, de cette carte ou d'une autre, la lit, tout comme une puce personnalisée
  et l'[oscilloscope](/docs/fr/instruments/oscilloscope/). Espressif n'indique pas
  quelle charge le DAC supporte : ici, il garde donc sa tension avec n'importe
  laquelle ; sur une vraie carte, mettez un transistor ou un amplificateur entre la
  broche et une LED ou un haut-parleur. Le générateur de cosinus de la puce et sa
  sortie par DMA n'atteignent pas la broche ici : écrivez l'onde avec `dacWrite()`.
  L'ESP32-CAM n'a aucune de ces deux broches sur un pad.
- **ESP32-CAM** expose sa caméra et sa microSD dans les
  panneaux de composants du simulateur.
- **Flash Web** : envoyez le même binaire vers un ESP32 physique via USB —
  [comment](/docs/fr/wifi-iot/web-flash/).

## Remarques

- La première compilation ESP-IDF/Arduino d'une session est la plus lente ; les
  compilations suivantes sont mises en cache.
- L'exemple de clignotement intégré
  ([votre premier projet](/docs/fr/getting-started/first-project/)) cible
  le DevKit V1.
