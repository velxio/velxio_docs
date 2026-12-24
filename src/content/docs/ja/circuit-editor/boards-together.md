---
title: 互いに通信するボード
description: UART、I2C、SPI、または1本の線で2つ以上のボードを接続し、どのボードがスレーブになれるかを確認します。
sidebar:
  order: 6
---

キャンバスに2つ目のボードを置き、実機のブレッドボード上と同じように配線します。
各ボードには独自のファイル、独自のシリアルモニタタブ、独自の Run と Stop があります。
ツールバーのボードセレクタで、編集しているボードを選びます。

ボードは同じ種類である必要はありません。Arduino Uno が Blue Pill と、Raspberry Pi Pico が ESP32 と、実機と同じ配線で通信できます。

## 配線するもの

まずグラウンドを接続します。一方のボードの `GND` ピンをもう一方のボードの `GND` ピンにつなぎます。
次に信号線です。

| リンク             | 配線                                                                                            | 参加できるボード                                                                                       |
| ---------------- | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------- |
| **UART**         | 一方の TX をもう一方の RX へ、双方向に                                                          | すべてのボード。Uno ではピン 0 と 1 がシリアルモニタと共用なので、別の2ピンで `SoftwareSerial` を使います。 |
| **I2C**          | SDA を SDA へ、SCL を SCL へ                                                                     | マスター: すべてのボード。スレーブ: Arduino Uno、Nano、Mega、STM32 ボード、および Raspberry Pi Pico などの RP2040 または RP2350 搭載ボード。                           |
| **SPI**          | SCK を SCK へ、MOSI を MOSI へ、MISO を MISO へ、マスターのピンをスレーブの SS (NSS) ピンへ | マスター: すべてのボード。スレーブ: Arduino Uno、Nano、Mega、STM32 ボード、および Raspberry Pi Pico などの RP2040 または RP2350 搭載ボード。                           |
| **1本の線** | あるピンを別のピンへ                                                                               | すべてのボード。レベルは約 20 ms 後にもう一方のボードに届き、パルスはその長さを保ちます。           |

ESP32、Raspberry Pi、および RP2040 も RP2350 も搭載していない XIAO ボードは、現時点では I2C または SPI バスのマスターにしかなれません。Badger 2350 と 2 種類の Unicorn はパッドに SPI が出ていないため、スレーブになれるのは I2C だけです。Uno のような 5 V のボードはラインに 5 V を出力します。回路検証機能は、それを受け付けないもう一方のボードのピンを指摘します。

## I2C: Uno が Blue Pill に問い合わせる

`A4` (SDA) を `PB7` へ、`A5` (SCL) を `PB6` へ、`GND` を `GND` へ配線します。

Uno（マスター）:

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

Blue Pill（アドレス 8 のスレーブ）:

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

両方で Run を押します。Uno のモニタには、Blue Pill が `PA0` で読み取った値が表示され、Blue Pill が実行されていない間は -1 が表示されます。実機では、モジュールが内蔵していない限り、2本のラインそれぞれにプルアップ抵抗も必要です。

RP2040 または RP2350 を搭載したボードでは、`PA0` を `A0` に替えるだけで、このスレーブのスケッチをそのまま使えます。SDA は `GP4`、SCL は `GP5` で、Badger 2350 と Galactic Unicorn では `SDA` と `SCL` のパッドです。XIAO では `D4` と `D5` です。XIAO RP2350 ではこの 2 本が `Wire1` に属するため、`Wire` の代わりに `Wire1` と書いてください。

## SPI: スレーブになるボード

マスターは通常の SPI スケッチです。セレクトピンを LOW にし、`SPI.transfer()` でバイトを送り、再びピンを HIGH にします。

**Uno、Nano、Mega** では、Arduino ライブラリにスレーブモードがないため、スレーブはチップ自身のレジスタで動作します。セレクトピンは 10（Mega では 53）です。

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

**STM32** ではコアにスレーブモードがあります。セレクトピンはユニットの NSS パッドで、`SPI` の場合は `PA4` です。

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

**Raspberry Pi Pico** ではコアに `SPISlave` ライブラリがあります。マスターのバイトは GP16 に入り、応答は GP19 から出ます。クロックは GP18、セレクトピンは GP17 です。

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

`SPI_MODE0` では、このチップは2つのバイトの間でセレクトピンが HIGH になることを必要とします。そのためマスターは1バイトごとにピンを LOW にし、再び HIGH にします。`SPI_MODE3` では、1回のセレクトで複数のバイトを送れます。

RP2350 を搭載したボードでも同じスケッチを使えます。**XIAO RP2350** ではバイトは `D9` に入り、応答は `D10` から出ます。クロックは `D8`、セレクトピンは `D3` です。**Pico Plus 2 W** のコアは SP/CE コネクタのピンを既定にしているため、`SPISlave.begin()` の前に Pico のピンを指定します：`SPISlave.setRX(16)`、`SPISlave.setTX(19)`、`SPISlave.setSCK(18)`、`SPISlave.setCS(17)`。

マスターはスレーブを待ちません。スレーブが出力している間に届いたバイトは、実機と同様に失われます。長いメッセージはバッファにため、終わってから出力してください。

## 何も届かないとき

- **グラウンドが接続されていない**、または TX が TX につながっている。
- **もう一方のボードが実行されていない。** それぞれに独自の Run ボタンがあります。
- **スレーブが選択されていない**: SS ピンがマスターに配線されていない、またはマスターがそれを LOW にしない。
- **マスターが2つある**: アドレスなしで `Wire.begin()` を呼ぶボードが2つあっても、互いに受信できません。どちらかがスレーブになる必要があります。
- **2つの UART の設定が一致していない**: ボーレートが異なる、または片側だけパリティビットが有効な場合、実機と同様に誤ったバイトが届きます。Uno、Nano、Mega と STM32 では、レジスタにエラーも記録され（`UCSR0A` の `FE0` と `UPE0`、`USART_SR` の `FE` と `PE`）、LIN や DMX フレームの先頭のブレークも検出できます。
- **`Wire.endTransmission()` が 2 を返す**: そのアドレスに応答するボードがいません。STM32 では SDA または SCL が LOW に保持されている間は 4 を返します。`GND` への配線を確認してください。

[オシロスコープ](/docs/ja/instruments/oscilloscope/)は、両方のボードのラインを1つの時間軸上に描画します。
