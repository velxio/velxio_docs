---
title: Placas suportadas
description: Todas as placas que você pode simular no Velxio, por família.
sidebar:
  order: 1
---

O Velxio simula placas de oito famílias. Algumas rodam inteiramente no seu
navegador; as maiores rodam nos emuladores em nuvem do Velxio. Você não
precisa fazer nada diferente: basta pressionar Play e funciona.

| Família              | Placas                                                                                                                                                                                              | Linguagens                                                    |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| Arduino / AVR        | UNO, Nano, Mega, ATtiny85                                                                                                                                                                           | Arduino C++                                                   |
| ESP32 clássico       | ESP32 DevKit, DevKit-C v4, ESP32-CAM, Lolin32 Lite                                                                                                                                                  | Arduino C++, MicroPython, ESP-IDF                             |
| ESP32-S3             | ESP32-S3, XIAO ESP32-S3, Arduino Nano ESP32                                                                                                                                                         | Arduino C++, MicroPython, ESP-IDF                             |
| ESP32-C3             | ESP32-C3, XIAO ESP32-C3, C3 SuperMini, C3 OLED de 0,42 polegada (Arduino C++, MicroPython)                                                                                                          | Arduino C++, MicroPython, ESP-IDF                             |
| RP2040 / RP2350      | Raspberry Pi Pico, Pico W, Badger 2350 (Pro)                                                                                                                                                        | Arduino C++, MicroPython                                      |
| Seeed XIAO           | ESP32S3 Sense, ESP32C6, RP2040, RP2350, nRF52840 Sense, SAMD21, RA4M1, MG24 Sense, nRF54L15 Sense, as placas IPS Display                                                                             | Arduino C++ (MicroPython nas de ESP32 e RP2040/RP2350)        |
| BBC micro:bit        | micro:bit V2, sozinho ou encaixado em sete placas DFRobot: Maqueen Lite e Lite V5, micro:Driver, micro:IO-BOX, IO Extender, micro:Mate, Robotics & Power IO Extender ([página](/docs/pt-br/boards/microbit/)) | MicroPython                                                   |
| STM32                | Blue Pill, Black Pill (F411, F401, F103C8), Nucleo-F103RB, F401RE e F411RE, F4 Discovery, F407VE/VG preta, Maple Mini, Adafruit Feather STM32F405, Olimex H405, Netduino                            | Arduino C++                                                   |
| Raspberry Pi (Linux) | Zero, 1, 2, 3, 4, 5                                                                                                                                                                                 | Python em um terminal Linux completo                          |

As famílias **STM32** e **Raspberry Pi (Linux)** exigem um plano pago; uma
conta gratuita recebe três sessões de teste de 15 minutos de cada uma, e
elas exibem um selo PRO no seletor de componentes. As placas STM32 rodam no
seu navegador; as placas Raspberry Pi rodam no seu navegador (motor
instantâneo) ou como um Linux completo nos servidores do Velxio. Todas as
outras placas, incluindo as de marca como o M5Stack Cardputer e o Badger
2350, rodam no plano gratuito: veja
[planos](/docs/pt-br/getting-started/plans/).

Cada placa tem sua própria página nesta seção, com o pinout, as linguagens
suportadas e particularidades.
