---
title: 互相通信的开发板
description: 通过 UART、I2C、SPI 或一根单线连接两块或多块开发板，并了解哪些开发板可以作为从机。
sidebar:
  order: 6
---

在画布上放置第二块开发板，并像在实验台上那样把两块板连接起来。
每块板都有自己的文件、自己的串口监视器标签页以及各自的 Run 和 Stop：
工具栏中的开发板选择器决定你正在编辑哪一块。

这些开发板不必是同一型号。Arduino Uno 可以与 Blue Pill 通信，
Raspberry Pi Pico 也可以与 ESP32 通信，所用的连线与真实硬件相同。

## 需要连接什么

先连接地线：将一块板的 `GND` 引脚连接到另一块板的 `GND` 引脚。
然后连接信号线：

| 链路             | 连线                                                                                            | 哪些板可以参与                                                                                       |
| ---------------- | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------- |
| **UART**         | 一块板的 TX 接另一块板的 RX，双向连接                                                          | 所有开发板。在 Uno 上，引脚 0 和 1 同时也是串口监视器使用的引脚：请改用另外两个引脚上的 `SoftwareSerial`。 |
| **I2C**          | SDA 接 SDA，SCL 接 SCL                                                                           | 主机：所有开发板。从机：Arduino Uno、Nano 和 Mega，STM32 开发板，以及带 RP2040 或 RP2350 的开发板，例如 Raspberry Pi Pico。                           |
| **SPI**          | SCK 接 SCK，MOSI 接 MOSI，MISO 接 MISO，并将主机的一个引脚接到从机的 SS（NSS）引脚 | 主机：所有开发板。从机：Arduino Uno、Nano 和 Mega，STM32 开发板，以及带 RP2040 或 RP2350 的开发板，例如 Raspberry Pi Pico。                           |
| **一根普通线** | 一个引脚接另一个引脚                                                                               | 所有开发板。电平大约在 20 ms 后到达另一块板，脉冲会保持其长度。           |

ESP32、Raspberry Pi，以及不带 RP2040 或 RP2350 的 XIAO 开发板，目前只能作为 I2C 或 SPI 总线的主机。Badger 2350 和两款 Unicorn 的焊盘上没有 SPI，因此只能在 I2C 上作为从机。
5 V 开发板（例如 Uno）会在其线路上输出 5 V：电路验证器会指出另一块板上不能承受该电压的引脚。

## I2C：Uno 询问 Blue Pill

将 `A4`（SDA）接到 `PB7`，`A5`（SCL）接到 `PB6`，`GND` 接到 `GND`。

Uno，作为主机：

```cpp
#include <Wire.h>

void setup() {
  Serial.begin(115200);
  Wire.begin();
}

void loop() {
  Wire.requestFrom(8, 2);
  int value = Wire.read() << 8;
  value |= Wire.read();
  Serial.println(value);
  delay(500);
}
```

Blue Pill，作为地址为 8 的从机：

```cpp
#include <Wire.h>

volatile int value = 0;

void answer() {  // the master is asking: runs as an interrupt
  Wire.write(value >> 8);
  Wire.write(value & 0xFF);
}

void setup() {
  Wire.begin(8);
  Wire.onRequest(answer);
}

void loop() {
  value = analogRead(PA0);
}
```

在两块板上都按下 Run。Uno 的监视器会打印 Blue Pill 在 `PA0` 上读到的值，
当 Blue Pill 未运行时则打印 -1。在实验台上，这两条线还各需要一个上拉电阻，
除非线上的模块自带。

带 RP2040 或 RP2350 的开发板可以直接使用这个从机程序，只需把 `PA0` 换成 `A0`。SDA 是 `GP4`，SCL 是 `GP5`，也就是 Badger 2350 和 Galactic Unicorn 上的 `SDA` 和 `SCL` 焊盘。在 XIAO 上，它们是 `D4` 和 `D5`；在 XIAO RP2350 上，这两个引脚属于 `Wire1`，因此要把 `Wire` 写成 `Wire1`。

## SPI：作为从机的开发板

主机是普通的 SPI 程序：它将片选引脚拉 LOW，用 `SPI.transfer()` 发送字节，
然后再将该引脚拉 HIGH。

在 **Uno、Nano 或 Mega** 上，从机通过芯片自身的寄存器工作，因为
Arduino 库没有从机模式。片选引脚是 10（Mega 上是 53）：

```cpp
volatile byte last = 0;

ISR(SPI_STC_vect) {
  last = SPDR;      // the byte that came
  SPDR = last + 1;  // the one that goes out with the next
}

void setup() {
  Serial.begin(115200);
  pinMode(MISO, OUTPUT);
  SPCR |= _BV(SPE) | _BV(SPIE);
}

void loop() {
  Serial.println(last);
  delay(500);
}
```

在 **STM32** 上，核心库提供了从机模式。片选引脚是该单元的 NSS 焊盘，
对于 `SPI` 来说是 `PA4`：

```cpp
#include <SPI.h>

void setup() {
  Serial.begin(115200);
  SPI.setSSEL(PA4);
  SPI.begin(SPI_PERIPHERAL);
}

void loop() {
  byte got = SPI.transfer(0x42);  // waits for a byte of the master
  Serial.println(got);
}
```

在 **Raspberry Pi Pico** 上，核心库带有 `SPISlave` 库。主机的字节从 GP16 进入，
应答从 GP19 发出。时钟是 GP18，片选引脚是 GP17：

```cpp
#include <SPISlave.h>

volatile byte last = 0;
byte answer = 0;

void received(uint8_t *data, size_t length) {  // runs as an interrupt
  last = data[length - 1];       // the byte that came
  answer = last + 1;
  SPISlave.setData(&answer, 1);  // the one that goes out with the next
}

void setup() {
  Serial.begin(115200);
  SPISlave.onDataRecv(received);
  SPISlave.begin(SPISettings(1000000, MSBFIRST, SPI_MODE0));
}

void loop() {
  Serial.println(last);
  delay(500);
}
```

在 `SPI_MODE0` 下，该芯片要求片选引脚在两个字节之间为 HIGH，因此主机要为每个字节把它拉 LOW
再拉 HIGH。在 `SPI_MODE3` 下，一次片选可以传送多个字节。

带 RP2350 的开发板可以使用同一个程序。在 **XIAO RP2350** 上，字节从 `D9` 进入，应答从 `D10` 发出；时钟是 `D8`，片选引脚是 `D3`。在 **Pico Plus 2 W** 上，要在 `SPISlave.begin()` 之前指定 Pico 的引脚，因为它的核心库默认使用 SP/CE 连接器的引脚：`SPISlave.setRX(16)`、`SPISlave.setTX(19)`、`SPISlave.setSCK(18)` 和 `SPISlave.setCS(17)`。

主机不会等待从机：从机正在打印时到达的字节会丢失，这一点与实验台上相同。
请将较长的消息保存在缓冲区中，等接收完毕后再打印。

## 收不到数据时

- **地线没有连接**，或者 TX 接到了 TX。
- **另一块板没有运行。** 每块板都有自己的 Run 按钮。
- **从机未被选中**：它的 SS 引脚没有接到主机，或者主机从未将其拉 LOW。
- **两个主机**：两块都调用 `Wire.begin()` 且不带地址的开发板互相听不到对方。
  其中一块必须作为从机。
- **两个 UART 的设置不一致**：波特率不同，或者只有一侧启用了校验位，就会收到错误的字节，
  这一点与实验台上相同。Uno、Nano 或 Mega 与 STM32 还会在寄存器中记录错误
  （`UCSR0A` 中的 `FE0` 和 `UPE0`，`USART_SR` 中的 `FE` 和 `PE`），
  并能检测到 LIN 或 DMX 帧起始处的 break。
- **`Wire.endTransmission()` 返回 2**：该地址上没有设备应答。在 STM32 上，
  当 SDA 或 SCL 被拉 LOW 时它返回 4：请检查是否有导线接到了 `GND`。

[示波器](/docs/zh-cn/instruments/oscilloscope/)会在同一条时间线上绘制两块板的线路。
