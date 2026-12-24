---
title: ESP32 (clásico)
description: ESP32 DevKit V1, DevKit-C V4, ESP32-CAM y Wemos Lolin32 Lite.
sidebar:
  order: 3
---

El ESP32 Xtensa original de doble núcleo — el caballo de batalla del catálogo, con
**WiFi y Bluetooth** disponibles en el simulador.

| Placa                  | Características destacadas                             |
| ---------------------- | ------------------------------------------------------ |
| **ESP32 DevKit V1**    | El devkit estándar de 30 pines; LED integrado en GPIO2 |
| **ESP32 DevKit-C V4**  | Devkit oficial de Espressif, 38 GPIO                   |
| **ESP32-CAM**          | ESP32 + módulo de cámara de 2 MP + ranura microSD      |
| **Wemos Lolin32 Lite** | Compacto, con huella de cargador LiPo                  |

**Lenguajes:** Arduino C++, MicroPython, ESP-IDF — cambia con el
[selector de lenguaje](/docs/es/programming/languages/) de la barra de herramientas.

## Qué funciona

- **WiFi**: únete a `Velxio-GUEST` y accede a internet real — consulta
  [ESP32 WiFi](/docs/es/wifi-iot/esp32-wifi/).
- **Periféricos**: GPIO, PWM (LEDC), ADC, I2C, SPI, UART y el
  mecanismo de temporizadores/interrupciones — tu firmware arranca con el registro ROM real.
- **Salidas analógicas**: GPIO25 y GPIO26 son el DAC del chip. `dacWrite(25, v)`
  pone ahí un voltaje fijo, de 0 V a 3.3 V para valores de 0 a 255, mientras que
  `analogWrite()` genera un PWM. Una entrada analógica conectada al cable, de esta
  placa o de otra, lo lee, y también un chip personalizado y el
  [osciloscopio](/docs/es/instruments/oscilloscope/). Espressif no indica qué carga
  admite, así que aquí la salida mantiene el voltaje con cualquiera; en una placa
  real pon un transistor o un amplificador entre el pin y un LED o un altavoz. El
  generador de coseno del chip y su salida por DMA no llegan al pin aquí: escribe la
  onda con `dacWrite()`. La ESP32-CAM no tiene ninguno de los dos pines en un pad.
- **ESP32-CAM** expone su cámara y microSD en los
  paneles de componentes del simulador.
- **Flash web**: envía el mismo binario a un ESP32 físico por USB —
  [cómo](/docs/es/wifi-iot/web-flash/).

## Notas

- La primera compilación de ESP-IDF/Arduino de una sesión es la lenta; las
  compilaciones posteriores se almacenan en caché.
- El ejemplo de parpadeo integrado
  ([tu primer proyecto](/docs/es/getting-started/first-project/)) está dirigido
  al DevKit V1.
