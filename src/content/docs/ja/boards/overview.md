---
title: 対応ボード
description: Velxio でシミュレーションできるすべてのボードをファミリー別に紹介します。
sidebar:
  order: 1
---

Velxio は 8 つのファミリーのボードをシミュレーションします。一部は完全に
ブラウザ内で動作し、より大きなものは Velxio のクラウドエミュレーター上で動作します。
特別な操作は必要なく、Play を押すだけで動作します。

| ファミリー           | ボード                                                                                                                                                                                              | 言語                                                          |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| Arduino / AVR        | UNO、Nano、Mega、ATtiny85                                                                                                                                                                           | Arduino C++                                                   |
| ESP32 classic        | ESP32 DevKit、DevKit-C v4、ESP32-CAM、Lolin32 Lite                                                                                                                                                  | Arduino C++、MicroPython、ESP-IDF                             |
| ESP32-S3             | ESP32-S3、XIAO ESP32-S3、Arduino Nano ESP32                                                                                                                                                         | Arduino C++、MicroPython、ESP-IDF                             |
| ESP32-C3             | ESP32-C3、XIAO ESP32-C3、C3 SuperMini、C3 0.42-inch OLED (Arduino C++、MicroPython)                                                                                                                 | Arduino C++、MicroPython、ESP-IDF                             |
| RP2040 / RP2350      | Raspberry Pi Pico、Pico W、Badger 2350 (Pro)                                                                                                                                                        | Arduino C++、MicroPython                                      |
| Seeed XIAO           | ESP32S3 Sense、ESP32C6、RP2040、RP2350、nRF52840 Sense、SAMD21、RA4M1、MG24 Sense、nRF54L15 Sense、IPS Display ボード                                                                           | Arduino C++ (ESP32 および RP2040/RP2350 のものは MicroPython) |
| BBC micro:bit        | micro:bit V2 (単体、または 7 種類の DFRobot ボードに装着: Maqueen Lite と Lite V5、micro:Driver、micro:IO-BOX、IO Extender、micro:Mate、Robotics & Power IO Extender) ([ページ](/docs/ja/boards/microbit/)) | MicroPython                                                   |
| STM32                | Blue Pill、Black Pill、F4 Discovery、Olimex H405、Netduino                                                                                                                                          | Arduino C++                                                   |
| Raspberry Pi (Linux) | Zero、1、2、3、4、5                                                                                                                                                                                 | フル Linux ターミナル上の Python                               |

**STM32** と **Raspberry Pi (Linux)** ファミリーには有料プランが必要です。
無料アカウントではそれぞれ 15 分のトライアルセッションを 3 回利用でき、
コンポーネントピッカーでは PRO バッジが表示されます。STM32 ボードは
ブラウザ内で動作し、Raspberry Pi ボードはブラウザ内 (インスタントエンジン) または
Velxio のサーバー上のフル Linux として動作します。M5Stack Cardputer や
Badger 2350 などのブランドボードを含むその他のすべてのボードは無料プランで
動作します。詳しくは[プラン](/docs/ja/getting-started/plans/)をご覧ください。

このセクションでは、各ボードのピン配置、対応言語、注意点をまとめた
専用ページを用意しています。
