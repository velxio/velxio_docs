---
title: STM32
description: Blue Pill、Black Pill、Nucleo、F4 Discovery 等开发板：在浏览器中运行的 ARM Cortex-M 开发板。
sidebar:
  badge: PRO
  order: 6
---

经典的 STM32 开发板，芯片与开发板均在浏览器中仿真：

| 开发板                           | MCU                              | 内核           |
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

**语言：** Arduino C++（STM32duino 核心）。

![Velxio 画布上的 STM32 Blue Pill](../../../../assets/docs/boards/stm32-bluepill.png)

## 运行方式

开发板在浏览器标签页中运行，使用 Velxio 自有的 STM32 引擎，以芯片自身的速度运行：固件与真实开发板所接受的固件相同，使用真正的 `stm32` Arduino 核心（STM32duino 3.1.0）构建，因此寄存器级代码（`HAL_` 调用、直接访问外设）能够编译，并且行为与你在桌面上使用时一致。GPIO、中断、定时器和 PWM、`Servo`、`tone()`、ADC、所有 UART、I2C、SPI、RTC、`EEPROM`、看门狗、睡眠模式以及 FreeRTOS 均可工作，[3D World](/docs/zh-cn/worlds/overview/) 同样可用。STM32 开发板属于付费系列，免费账户可试用三次会话：参见[套餐](/docs/zh-cn/getting-started/plans/)。

请选择你所拥有的确切型号：F103C8 与 F103CB、F401 与 F411、F407VE 与 F407VG 之间的闪存容量、引脚排列和时钟差异均已建模。Nucleo 按出厂状态绘制，包括焊桥在内；Nucleo-F103RB 运行在核心为它设定的 64 MHz，而不是 72 MHz。

## 各开发板详情

| 开发板                        | 板载 LED                                               | 按钮                                                                                                                  | `Serial`                              | `Wire` SDA / SCL           |
| ----------------------------- | ------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------- | ------------------------------------- | -------------------------- |
| Blue Pill (F103C8, F103CB)    | `PC13`，低电平时点亮                                   | 仅复位                                                                                                                | `PA9` TX, `PA10` RX                   | `PB7` / `PB6`              |
| Black Pill (F411, F401)       | `PC13`，低电平时点亮                                   | `PA0` 上的 KEY，按下时为低电平（`INPUT_PULLUP`）                                                                      | `PA9` TX, `PA10` RX                   | `PB7` / `PB6`              |
| STM32F4 Discovery             | `PD12` 至 `PD15`，高电平时点亮                         | `PA0` 上的 B1，按下时为高电平                                                                                         | `PA2` TX, `PA3` RX                    | `PB7` / `PB8`              |
| Olimex STM32-H405             | `PC12`，低电平时点亮                                   | `PA0` 上的 BUT，按下时为低电平                                                                                        | `PA0` TX, `PA1` RX                    | `PB7` / `PB6`              |
| Netduino 2 / Plus 2           | `PA10`，高电平时点亮                                   | `PB11` 上的 SW1，按下时为高电平                                                                                       | `PA0` TX, `PA1` RX                    | `PB7` / `PB6`              |
| Nucleo-F103RB, F401RE, F411RE | LD2 `PA5`（D13），高电平时点亮                         | `PC13` 上的 B1，按下时为低电平（板上有上拉）                                                                          | `PA2` TX, `PA3` RX，通往 ST-LINK      | `PB9` / `PB8`（D14 / D15） |
| Black F407VE / F407VG         | `LED_D2` `PA6` 和 `LED_D3` `PA7`，低电平时点亮         | `PE4` 上的 K0 和 `PE3` 上的 K1，按下时为低电平（`INPUT_PULLUP`）；`PA0` 上的 K_UP，按下时为高电平（`INPUT_PULLDOWN`） | `PA9` TX, `PA10` RX                   | `PB9` / `PB8`              |
| Maple Mini                    | `PB1`（引脚 33），高电平时点亮                         | `PB8`（引脚 32）上的 BUT，按下时为高电平                                                                              | `PA9` TX, `PA10` RX                   | `PB7` / `PB6`              |
| Black Pill F103C8             | `PB12`，低电平时点亮                                   | 仅复位                                                                                                                | `PA9` TX, `PA10` RX                   | `PB7` / `PB6`              |
| Feather STM32F405             | 红色 `PC1`（13），高电平时点亮；NeoPixel 在 `PC0`（8） | 仅复位                                                                                                                | `PB10` TX, `PB11` RX（TX 和 RX 焊盘） | `PB7` / `PB6`              |

SPI 位于 `PA5`（SCK）、`PA6`（MISO）和 `PA7`（MOSI），黑色 F407 和 Feather 除外：黑色 F407 用 NRF24L01 插座的 `PB3`、`PB4`、`PB5`，Feather 用 SPI2，位于 `PB13`、`PB14`、`PB15`，即它的 SCK、MI 和 MO 焊盘。在 Nucleo 上这三个引脚是 D13 到 D11，SCK 会让 LD2 闪烁。逻辑电平为 3.3 V。在调用 `analogReadResolution(12)` 之前，`analogRead()` 返回 0 到 1023。模拟引脚：药丸形开发板为 `PA0` 至 `PA7`、`PB0` 和 `PB1`；Nucleo、Discovery、黑色 F407、Olimex 和 Netduino 在此之外还有 `PC0` 至 `PC5`；Maple Mini 为 `PA0` 至 `PA7` 和 `PB0`（`PB1` 是它的 LED）；Feather 只有 A0 到 A5（`PA4` 至 `PA7`、`PC4`、`PC5`），这是它的核心接到 ADC 的仅有焊盘。A0 到 A5 在 Nucleo 上是 `PA0`、`PA1`、`PA4`、`PB0`、`PC1`、`PC0`。

## 在此处（以及真实开发板上）会导致草图失败的情况

- **Adafruit TFT 库**（ILI9341、ST7735、ST7789）：将 CS 和 RST 放在核心按数字引脚编号的引脚上，例如 `PB12` 和 `PB10`（Feather 上用 11 和 12，即 `PC3` 和 `PC2`），绝不要放在核心按模拟引脚编号的引脚上。该库将 CS 和 RST 保存在最大只能到 127 的 8 位有符号数中，而核心把模拟引脚编号为 192 及以上，库便将其视为“无引脚”：CS 永远不会动作，屏幕保持黑屏。D/C 可以放在任意引脚。按模拟编号的引脚：药丸形开发板为 `PA0` 至 `PA7`、`PB0` 和 `PB1`，Maple Mini 为 `PA0` 至 `PA7` 和 `PB0`，Feather 为 A0 到 A5（`PA4` 至 `PA7`、`PC4`、`PC5`），其他开发板为 `PA0` 至 `PA7`、`PB0`、`PB1` 和 `PC0` 至 `PC5`（Nucleo-F103RB 把 `PA2` 和 `PA3` 编号为数字引脚 1 和 0）。
- **`Keypad.h`** 在核心 3.x 下会漏键或重复按键：其行线没有上拉。在项目中添加文件 `hal_conf_extra.h`，内容为 `#define INPUT_PULLUP INPUT_PULLUP`。
- **`pulseIn()`** 在核心 3.x 下对端口的 8 至 15 号引脚（`PB8`...`PB15`）返回 0。HC-SR04 的 ECHO 请使用端口的 0 至 7 号引脚，例如 `PB1` 或 `PA0`。
- **`printf`** 不支持浮点数：请用 `Serial.print(x, 2)` 打印。
- **FastLED** 在这些开发板上无法工作：请使用 **Adafruit NeoPixel**。
- **在奇数地址将字节缓冲区读取为 `uint64_t`、`double` 或结构体**会使开发板停在 `HardFault_Handler`，此处与芯片上相同：请先用 `memcpy` 将字节复制出来。
- 在 **Olimex STM32-H405** 上，按钮与 `Serial` 的 TX 共用 `PA0`：会打印输出的草图无法读取该按钮。Olimex 和 Netduino 上不存在 `LED_BUILTIN`：请使用引脚名称。
- 在出厂状态的 **Nucleo** 上，Arduino 的 D0 和 D1 引脚没有连接（焊桥 SB62 和 SB63 断开）：`Serial` 通往 ST-LINK，接在 `D0` 或 `D1` 上的导线不通向任何地方。它的 A4 和 A5 是 `PC1` 和 `PC0`，不是 I2C。在 **Nucleo-F103RB** 上，对 LD2 使用 `analogWrite()` 只能开关它：F103RB 的 `PA5` 没有定时器；F401RE 和 F411RE 可以调节它的亮度。
- 在**黑色 F407** 上，`D2` 和 `D3` 是核心给 Arduino 引脚 2 和 3 起的名字，所以 `const int D2 = PA6;` 无法编译：LED 叫 `LED_D2` 和 `LED_D3`，低电平（LOW）时点亮。
- 在 **Black Pill F103C8** 上，LED 是 `PB12`，不是 `PC13`：让 `PC13` 闪烁的 Blue Pill 草图会让它保持熄灭，和真实开发板一样。
- 在 **Feather STM32F405** 上，`Serial` 输出到 TX 和 RX 焊盘，而不是 USB-C 端口。
- **Maple Mini** 没有 32.768 kHz 晶振：设置为使用 LSE 运行的 RTC 永远不会启动。

## 仿真器不具备的功能

- **USB**：通过 USB CDC 的 `Serial`、`Keyboard` 和 `Mouse`。`Serial` 位于 UART 上，如上表所示。
- 将芯片作为另一块开发板的 **I2C 或 SPI 从设备**：请通过 UART 连接两块开发板。
- Discovery 自带的加速度计、音频 DAC 和麦克风，以及黑色 F407 和 Feather 上的 microSD 卡槽和 SPI 闪存芯片。
- 多 ADC 模式，以及 RTC 的防篡改和时间戳输入。

## 开发板图示与引脚排列

每块开发板的画布图示和完整引脚图，均由仿真器生成：

[Blue Pill F103C8](/docs/zh-cn/boards/reference/stm32-bluepill/) ·
[Blue Pill F103CB](/docs/zh-cn/boards/reference/stm32-bluepill-f103cb/) ·
[Black Pill F411CE](/docs/zh-cn/boards/reference/stm32-blackpill/) ·
[Black Pill F401CE](/docs/zh-cn/boards/reference/stm32-blackpill-f401/) ·
[F4 Discovery](/docs/zh-cn/boards/reference/stm32-f4-discovery/) ·
[Olimex H405](/docs/zh-cn/boards/reference/stm32-olimex-h405/) ·
[Netduino Plus 2](/docs/zh-cn/boards/reference/stm32-netduino-plus2/) ·
[Netduino 2](/docs/zh-cn/boards/reference/stm32-netduino2/) ·
[Nucleo-F103RB](/docs/zh-cn/boards/reference/stm32-nucleo-f103rb/) ·
[Nucleo-F401RE](/docs/zh-cn/boards/reference/stm32-nucleo-f401re/) ·
[Nucleo-F411RE](/docs/zh-cn/boards/reference/stm32-nucleo-f411re/) ·
[Black F407VE](/docs/zh-cn/boards/reference/stm32-black-f407ve/) ·
[Black F407VG](/docs/zh-cn/boards/reference/stm32-black-f407vg/) ·
[Maple Mini](/docs/zh-cn/boards/reference/stm32-maple-mini/) ·
[Black Pill F103C8](/docs/zh-cn/boards/reference/stm32-blackpill-f103c8/) ·
[Feather STM32F405](/docs/zh-cn/boards/reference/stm32-feather-f405/)
