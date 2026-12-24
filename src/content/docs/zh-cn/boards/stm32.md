---
title: STM32
description: "Blue Pill、Black Pill、Nucleo、F4 Discovery 等：在浏览器中运行的 ARM Cortex-M 开发板。"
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

## 运行位置

开发板在浏览器标签页中运行，使用 Velxio 自有的 STM32 引擎，并以芯片自身的速度运行：固件就是真实开发板所接受的固件，使用真正的 `stm32` Arduino 核心（STM32duino 3.1.0）构建，因此寄存器级代码（`HAL_` 调用、直接访问外设）的构建与行为都和你在桌面上一致。GPIO、中断、定时器与 PWM、`Servo`、`tone()`、ADC、DAC、每个 UART（支持 RTS 和 CTS、LIN 断开以及同步时钟）、带 SMBus 的 I2C、SPI、I2S、CAN、USB 端口、RTC、`EEPROM`、看门狗、睡眠模式、内存保护单元和 FreeRTOS 均可工作，[3D World](/docs/zh-cn/worlds/overview/) 也一样。STM32 开发板属于付费系列，免费账户可试用三次会话：参见[套餐](/docs/zh-cn/getting-started/plans/)。

STM32 还可以通过 UART、I2C 和 SPI 与任何类型的其他开发板通信，并且可以作为从机：`Wire.begin(8)`，或 `SPI.setSSEL(PA4)` 和 `SPI.begin(SPI_PERIPHERAL)`。参见[相互通信的开发板](/docs/zh-cn/circuit-editor/boards-together/)。

请选择你实际拥有的确切型号：F103C8 与 F103CB、F401 与 F411、F407VE 与 F407VG 之间的闪存大小、引脚排列和时钟差异都已建模。Nucleo 按出厂状态绘制，包括焊桥，并且 Nucleo-F103RB 以核心为其设置的 64 MHz 运行，而不是 72 MHz。

## 逐板说明

| 开发板                        | 板载 LED                                             | 按钮                                                                                                                | `Serial`                                  | `Wire` SDA / SCL          |
| ----------------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- | ------------------------- |
| Blue Pill (F103C8, F103CB)    | `PC13`，低电平时点亮                                | 仅复位                                                                                                              | `PA9` TX，`PA10` RX                       | `PB7` / `PB6`             |
| Black Pill (F411, F401)       | `PC13`，低电平时点亮                                | KEY 在 `PA0`，按下时为低（`INPUT_PULLUP`）                                                                          | `PA9` TX，`PA10` RX                       | `PB7` / `PB6`             |
| STM32F4 Discovery             | `PD12` 到 `PD15`，高电平时点亮                       | B1 在 `PA0`，按下时为高                                                                                             | `PA2` TX，`PA3` RX                        | `PB7` / `PB8`             |
| Olimex STM32-H405             | `PC12`，低电平时点亮                                 | BUT 在 `PA0`，按下时为低                                                                                            | `PA0` TX，`PA1` RX                        | `PB7` / `PB6`             |
| Netduino 2 / Plus 2           | `PA10`，高电平时点亮                                 | SW1 在 `PB11`，按下时为高                                                                                           | `PA0` TX，`PA1` RX                        | `PB7` / `PB6`             |
| Nucleo-F103RB, F401RE, F411RE | LD2 `PA5` (D13)，高电平时点亮                        | B1 在 `PC13`，按下时为低（板上有上拉）                                                                              | `PA2` TX，`PA3` RX，连接到 ST-LINK        | `PB9` / `PB8` (D14 / D15) |
| Black F407VE / F407VG         | `LED_D2` `PA6` 和 `LED_D3` `PA7`，低电平时点亮       | K0 在 `PE4` 和 K1 在 `PE3`，按下时为低（`INPUT_PULLUP`）；K_UP 在 `PA0`，按下时为高（`INPUT_PULLDOWN`）            | `PA9` TX，`PA10` RX                       | `PB9` / `PB8`             |
| Maple Mini                    | `PB1`（引脚 33），高电平时点亮                       | BUT 在 `PB8`（引脚 32），按下时为高                                                                                 | `PA9` TX，`PA10` RX                       | `PB7` / `PB6`             |
| Black Pill F103C8             | `PB12`，低电平时点亮                                 | 仅复位                                                                                                              | `PA9` TX，`PA10` RX                       | `PB7` / `PB6`             |
| Feather STM32F405             | 红色 `PC1` (13)，高电平时点亮；NeoPixel 在 `PC0` (8) | 仅复位                                                                                                              | `PB10` TX，`PB11` RX（TX 和 RX 焊盘）     | `PB7` / `PB6`             |

SPI 位于 `PA5` (SCK)、`PA6` (MISO) 和 `PA7` (MOSI)，但黑色 F407 例外（`PB3`、`PB4`、`PB5`，即 NRF24L01 插座）以及 Feather 例外（SPI2 位于 `PB13`、`PB14`、`PB15`，即其 SCK、MI 和 MO 焊盘）。在 Nucleo 上，这三个引脚是 D13 到 D11，并且 SCK 会使 LD2 闪烁。逻辑电平为 3.3 V，Discovery 上为 3.0 V，因为稳压器后面有一个二极管：其 HIGH 引脚、`3V3` 焊盘以及 `analogRead()` 的满量程都是如此。`analogRead()` 在调用 `analogReadResolution(12)` 之前返回 0 到 1023。在 pill 系列上，模拟焊盘是 `PA0` 到 `PA7`、`PB0` 和 `PB1`；在 Nucleo、Discovery、黑色 F407、Olimex 和 Netduino 上，是同样的引脚再加上 `PC0` 到 `PC5`；在 Maple Mini 上是 `PA0` 到 `PA7` 和 `PB0`（`PB1` 是其 LED）；在 Feather 上只有 A0 到 A5（`PA4` 到 `PA7`、`PC4`、`PC5`），这是其核心映射到 ADC 的唯一焊盘。在 Nucleo 上，A0 到 A5 是 `PA0`、`PA1`、`PA4`、`PB0`、`PC1`、`PC0`。

## 模拟输出

搭载 F405、F407 或 F205 的开发板在 `PA4` 和 `PA5`（Feather 的 A0 和 A1）上带有 DAC。在这两个引脚上，`analogWrite()` 输出的是稳定的电压，而不是 PWM：0 到 255 对应 0 V 到 3.3 V（Discovery 上为 3.0 V），调用 `analogWriteResolution(12)` 之后，0 到 4095 对应同样的范围。接在同一条线上的模拟输入，无论属于这块板还是另一块板，都会读到该电压，自定义芯片和[示波器](/docs/zh-cn/instruments/oscilloscope/)也一样。

该输出是为 5 kohm 或更大的负载设计的：LED 请接到其他引脚，或在 DAC 后面加一个晶体管或运算放大器。直接接在 DAC 上时，红色 LED 在约 1.7 V 以下不亮，高于此电压也只是微亮，这里与实验台上一样。

## 开发板自身在引脚上连接的内容

- **复位焊盘**（丝印上的 `NRST`、`RST` 或 `R`）有效：当电路将其保持为 LOW 时，芯片停留在复位状态，其引脚均不被驱动，松开后草图重新开始。它自带一个上拉电阻，因此在其与 `GND` 之间接一个复位按钮无需电阻。
- **板上焊接的电阻**是电路的一部分：Blue Pill 上从 `PA12` 到 3.3 V 的 10 kohm，Discovery 上 `PB6` 和 `PB9` 上的 4.7 kohm，Feather 上 `PB6` 和 `PB7` 上的 10 kohm，其 I2C 无需更多。
- **Discovery 的加速度计**，即 LIS3DSH，在 `SPI`（`PA5`、`PA6`、`PA7`）上应答，CS 在 `PE3`，INT1 在 `PE0`，INT2 在 `PE1`。在开发板下方按 **Sensors**（传感器）并拖动 Tilt 焊盘来倾斜它。X 指向开发板的左边缘，Y 指向底边缘；平放时，Z 读数为 1 g。新样本通过 INT1 发出信号。它没有 FIFO 和状态机，因此 INT2 永远不会变化。当其他器件使用 `SPI` 时，请保持 `PE3` 为 HIGH。
- **黑色 F407 和 Feather 的 microSD 插槽**里已经插着一张卡，接在芯片的 SDIO 上：时钟在 `PC12`，命令在 `PD2`，数据在 `PC8` 到 `PC11`。不需要放置器件，也不需要接线。请安装 **STM32duino STM32SD** 库，它会带上 FatFs，并调用不带引脚的 `SD.begin()`；`SD` 库用于接在 `SPI` 上的 microSD 模块。卡上有项目的数据文件。开发板下方的 **SD 卡文件** 按钮可以添加你自己的文件，并列出草图写入的内容。示例：[记录到 microSD 卡](https://velxio.dev/example/stm32-black-f407ve-microsd)。

## USB 端口

除 Nucleo 外，这里每块开发板的 USB 插座都是芯片自带的，线缆的另一端是 Velxio 的一台电脑。它会打开开发板的串口，并把开发板识别为键盘和鼠标。程序在这里拥有什么功能，由 Arduino IDE 的 **USB support** 菜单决定。在 Velxio 中，右键单击开发板并打开**开发板选项**：

| 开发板选项           | Arduino IDE 中的 USB support             | 程序可用的功能                                                                       |
| -------------------- | ---------------------------------------- | ------------------------------------------------------------------------------------ |
| 程序使用的功能       |                                          | 如果程序使用 `Keyboard.h` 和 `Mouse.h`，或 `SerialUSB`，则使用它们。`Serial` 是 UART |
| 无                   | None                                     | USB 上没有任何功能。`Serial` 是 UART                                                 |
| 串口，作为 Serial    | CDC (generic 'Serial' supersede U(S)ART) | 通过 USB 使用 `Serial`                                                               |
| 串口，作为 SerialUSB | CDC (no generic 'Serial')                | 通过 USB 使用 `SerialUSB`。`Serial` 是 UART                                          |
| 键盘和鼠标           | HID (keyboard and mouse)                 | `Keyboard.h` 和 `Mouse.h`。`Serial` 是 UART                                          |

开发板从第一项开始，构建日志会说明采用了哪一项。

- **串行监视器**是 USB 端口的终端，从程序在那里打印的第一段文本开始，双向通信。
- **程序最先打印的内容会丢失**，和真实开发板一样。电脑从 `setup()` 开始到打开端口大约需要 0.15 秒，真实电脑往往更久。`while (!Serial);` 会等待它，或者 `while (!SerialUSB);`。
- **键盘或鼠标**在这里没有可输入的窗口。串行监视器会说明开发板做了什么：`USB keyboard: Hello`、`USB mouse: moved by 20, 10`。
- **`Keyboard.println()`** 在这个核心中只输入文本，不输入 Enter：请在 `Keyboard.print()` 之后写 `Keyboard.write(KEY_RETURN)`。
- **`Mouse`** 两次调用之间需要 10 毫秒。电脑每 8 毫秒接收一次移动，而核心会丢弃在另一次移动等待期间到来的移动。

在 **Nucleo** 上，插座是 ST-LINK 的插座，它转发 `Serial`。芯片自带的 USB 在那里没有连接器。

## 通过 I2S 播放声音

F2 和 F4 开发板通过 I2S2 或 I2S3 把声音送到 **MAX98357A** 或 **PCM5102A**（F411 有五个 I2S）。Arduino 核心没有相应的库，但 ST 的 HAL 已经编译在内：直接调用 `HAL_I2S_Init()` 和 `HAL_I2S_Transmit_DMA()`。示例：[用 Black Pill 和功放播放一段旋律](https://velxio.dev/example/stm32-blackpill-i2s-amplifier)。

**Discovery** 的音频插孔后面有自己的 DAC，即 CS43L22。声音来自 I2S3（MCK `PC7`、CK `PC10`、WS `PA4`、SD `PC12`），草图通过 I2C 在地址 0x4A（SCL `PB6`、SDA `PB9`）对它进行设置。`PD4` 是它的复位引脚：在草图将其驱动为 HIGH 之前一直为 LOW。插孔播放的声音从你的电脑发出。如果 DAC 被保持在复位状态、没有主时钟、处于掉电状态或耳机输出被关闭，它就没有声音，串口监视器会指出是哪一种情况。MB997-E01 及更早的开发板装的是 CS43L22；较新的 MB997-G01 装的是地址为 0x1A 的 WM8904，本示例不对它进行设置。示例：[通过音频插孔播放一段旋律](https://velxio.dev/example/stm32-f4-discovery-audio)。

## 在这里（以及在真实开发板上）会破坏草图的情况

- **Adafruit TFT 库**（ILI9341、ST7735、ST7789）：将 CS 和 RST 放在核心编号为数字引脚的引脚上，例如 `PB12` 和 `PB10`（在 Feather 上是 11 和 12，`PC3` 和 `PC2`），绝不要放在核心编号为模拟引脚的引脚上。该库将 CS 和 RST 保存在一个 8 位有符号数中，最大可容纳 127，而核心从 192 起对其模拟引脚编号，库会将其视为“无引脚”：CS 永不变化，屏幕保持黑色。D/C 可以放在任何位置。编号为模拟引脚的引脚是：pill 系列上的 `PA0` 到 `PA7`、`PB0` 和 `PB1`，Maple Mini 上的 `PA0` 到 `PA7` 和 `PB0`，Feather 上的 A0 到 A5（`PA4` 到 `PA7`、`PC4`、`PC5`），以及其他开发板上的 `PA0` 到 `PA7`、`PB0`、`PB1` 和 `PC0` 到 `PC5`（Nucleo-F103RB 将 `PA2` 和 `PA3` 编号为数字引脚 1 和 0）。
- **`Keypad.h`** 在核心 3.x 下会漏键或重复按键：其行没有上拉。向项目中添加一个文件 `hal_conf_extra.h`，内容为 `#define INPUT_PULLUP INPUT_PULLUP`。
- **`pulseIn()`** 在核心 3.x 下对端口的引脚 8 到 15（`PB8`...`PB15`）返回 0。对于 HC-SR04 的 ECHO，请使用端口 0 到 7 的引脚，例如 `PB1` 或 `PA0`。
- **`printf`** 不支持浮点数：请用 `Serial.print(x, 2)` 打印它们。
- **FastLED** 在这些开发板上无法工作：请使用 **Adafruit NeoPixel**。
- **I2C 线路接到 `GND`** 会使总线保持忙碌，`Wire.endTransmission()` 会返回 4，直到它被松开。请查找接错引脚的导线。
- **`Wire` 与位于 `PB3`、`PB4`、`PB5` 的 SPI** 在 STM32F103（Blue Pill、Black Pill F103C8、Maple Mini 和 Nucleo-F103RB）上无法同时工作。当 I2C1 开启时，其警报信号占用 `PB5`：SPI 只发送 1，而 `PB5` 上的 PWM 保持 HIGH。ST 在芯片的勘误表（ES096，2.3.7）中说明了这一点，串口监视器中也会以一行以 `[Velxio]` 开头的消息提示。请将 SPI 留在 `PA5`、`PA6`、`PA7`，或在 `Wire.begin()` 之前用 `Wire.setSDA(PB11)` 和 `Wire.setSCL(PB10)` 将 `Wire` 放到 I2C2 上。
- **从未赋值的变量**具有任意值。刚上电的芯片内存中充满噪声，这里也是如此，并且每次 Run 时都是另一种噪声：草图在写入之前读取的局部变量或 `malloc()` 每次都会给出不同的结果。全局变量从 0 开始。
- **写入黑色 F407 或 Feather 的 microSD 插槽**偶尔会失败，几千个 512 字节的块中大约有一个。STM32SD 把每个块逐字交给芯片，如果核心的 1 ms 中断正好落在最前面的几个字上，芯片就来不及得到要发送的数据，会丢弃这个块。这时 `print()` 和 `write()` 的返回值小于交给它们的数量，此后一直返回 0，直到重新打开文件：请检查它们的返回值，就像上面的示例那样。
- **在奇数地址将字节缓冲区读取为 `uint64_t`、`double` 或结构体**会使开发板停在 `HardFault_Handler`，这里与芯片上一样：请先用 `memcpy` 将字节复制出来。
- 在 **Olimex STM32-H405** 上，按钮与 `Serial` 的 TX 共用 `PA0`：会打印的草图无法读取它。Olimex 或 Netduino 上不存在 `LED_BUILTIN`：请使用引脚名称。
- 在 **Nucleo** 上，Arduino D0 和 D1 引脚在出厂时未连接（焊桥 SB62 和 SB63 断开）：`Serial` 连接到 ST-LINK，接在 `D0` 或 `D1` 上的导线什么也连不到。其 A4 和 A5 是 `PC1` 和 `PC0`，不是 I2C。在 **Nucleo-F103RB** 上，对 LD2 调用 `analogWrite()` 只会开关它：`PA5` 在那里没有定时器；F401RE 和 F411RE 可以调光。
- 在**黑色 F407** 上，`D2` 和 `D3` 是核心对 Arduino 引脚 2 和 3 的命名，因此 `const int D2 = PA6;` 无法编译：LED 是 `LED_D2` 和 `LED_D3`，并且它们在 LOW 时点亮。
- 在 **Black Pill F103C8** 上，LED 是 `PB12`，不是 `PC13`：闪烁 `PC13` 的 Blue Pill 草图会让它保持熄灭，与真实开发板一样。
- 在 **Feather STM32F405** 上，`Serial` 在 TX 和 RX 焊盘上打印。要使用 USB-C 端口，请在**开发板选项**中选择它。
- **Maple Mini** 没有 32.768 kHz 晶振：设置为从 LSE 运行的 RTC 永远不会启动。

## 仿真器不具备的功能

- **串口、键盘和鼠标以外的 USB 设备**。电脑会像对待其他设备一样设置它，然后没有任何东西与它通信。
- **以太网、FSMC 和摄像头接口**。
- Discovery 的麦克风、黑色 F407 和 Feather 的 SPI 闪存芯片，以及 Netduino Plus 2 的 microSD 插槽。接在 `SPI` 上的 microSD 模块在所有开发板上都可以工作。
- UART 的智能卡和 IrDA 模式。
- 会失效的电源或晶振：电压检测器（PVD）读取开发板的电源，而它从不变化，时钟安全系统也没有可报告的内容。

## 开发板图与引脚图

每块开发板的画布图和完整引脚映射，由仿真器生成：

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
