---
title: 支持的开发板
description: Velxio 中可仿真的所有开发板，按系列分类。
sidebar:
  order: 1
---

Velxio 可仿真八个系列的开发板。部分开发板完全在浏览器中运行；较大的开发板运行在 Velxio 的云端仿真器上。你无需做任何额外操作，按下 Play 即可正常工作。

| 系列                 | 开发板                                                                                                                                                                                              | 语言                                                          |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| Arduino / AVR        | UNO、Nano、Mega、ATtiny85                                                                                                                                                                           | Arduino C++                                                   |
| ESP32 经典款         | ESP32 DevKit、DevKit-C v4、ESP32-CAM、Lolin32 Lite                                                                                                                                                  | Arduino C++、MicroPython、ESP-IDF                             |
| ESP32-S3             | ESP32-S3、XIAO ESP32-S3、Arduino Nano ESP32                                                                                                                                                         | Arduino C++、MicroPython、ESP-IDF                             |
| ESP32-C3             | ESP32-C3、XIAO ESP32-C3、C3 SuperMini、C3 0.42 英寸 OLED（Arduino C++、MicroPython）                                                                                                                | Arduino C++、MicroPython、ESP-IDF                             |
| RP2040 / RP2350      | Raspberry Pi Pico、Pico W、Badger 2350（Pro）                                                                                                                                                       | Arduino C++、MicroPython                                      |
| Seeed XIAO           | ESP32S3 Sense、ESP32C6、RP2040、RP2350、nRF52840 Sense、SAMD21、RA4M1、MG24 Sense、nRF54L15 Sense，以及 IPS Display 系列开发板                                                                     | Arduino C++（ESP32 和 RP2040/RP2350 型号还支持 MicroPython）  |
| BBC micro:bit        | micro:bit V2，可单独使用，也可安装在七款 DFRobot 扩展板上：Maqueen Lite 和 Lite V5、micro:Driver、micro:IO-BOX、IO Extender、micro:Mate、Robotics & Power IO Extender（[页面](/docs/zh-cn/boards/microbit/)） | MicroPython                                                   |
| STM32                | Blue Pill、Black Pill、F4 Discovery、Olimex H405、Netduino                                                                                                                                          | Arduino C++                                                   |
| Raspberry Pi (Linux) | Zero、1、2、3、4、5                                                                                                                                                                                 | 完整 Linux 终端上的 Python                                    |

**STM32** 和 **Raspberry Pi (Linux)** 系列需要付费方案；免费账户每个系列可获得三次 15 分钟的试用会话，它们在元件选择器中带有 PRO 标记。STM32 开发板在浏览器中运行；Raspberry Pi 开发板既可在浏览器中运行（即时引擎），也可作为完整 Linux 运行在 Velxio 的服务器上。其他所有开发板，包括 M5Stack Cardputer 和 Badger 2350 等品牌开发板，均可在免费方案中使用：详见[方案](/docs/zh-cn/getting-started/plans/)。

本节中每款开发板都有独立页面，介绍其引脚定义、支持的语言和特殊注意事项。
