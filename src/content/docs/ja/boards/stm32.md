---
title: STM32
description: Blue Pill、Black Pill、F4 Discovery など、ブラウザで動く ARM Cortex-M ボード。
sidebar:
  badge: PRO
  order: 6
---

定番のホビー向け STM32 ボードを、チップとボードの両方までエミュレートしてブラウザで動かします:

| ボード                            | MCU                  | コア           |
| -------------------------------- | -------------------- | -------------- |
| **Blue Pill**                    | STM32F103C8 (64 KB)  | Cortex-M3      |
| **Blue Pill F103CB**             | STM32F103CB (128 KB) | Cortex-M3      |
| **Black Pill**                   | STM32F411CE          | Cortex-M4      |
| **Black Pill F401**              | STM32F401CE          | Cortex-M4      |
| **STM32F4 Discovery**            | STM32F407VG          | Cortex-M4      |
| **Olimex STM32-H405**            | STM32F405RG          | Cortex-M4      |
| **Netduino Plus 2 / Netduino 2** | STM32F405 / F205     | Cortex-M4 / M3 |

**言語:** Arduino C++（STM32duino コア）。

![Velxio キャンバス上の STM32 Blue Pill](../../../../assets/docs/boards/stm32-bluepill.png)

## 動作環境

ボードはブラウザのタブ内で、Velxio 独自の STM32 エンジン上で、チップ本来の速度で動作します。ファームウェアは実機のボードが受け取るものと同じで、本物の `stm32` Arduino コア（STM32duino 3.1.0）でビルドされるため、レジスタレベルのコード（`HAL_` 呼び出し、ペリフェラルへの直接アクセス）も机上の実機と同じようにビルドされ、同じように動作します。GPIO、割り込み、タイマーと PWM、`Servo`、`tone()`、ADC、すべての UART、I2C、SPI、RTC、`EEPROM`、ウォッチドッグ、スリープモード、FreeRTOS が動作し、[3D World](/docs/ja/worlds/overview/) も使えます。STM32 ボードは有料ファミリーで、無料アカウントでは 3 回のトライアルセッションが利用できます。詳しくは[プラン](/docs/ja/getting-started/plans/)をご覧ください。

お持ちの正確なバリアントを選んでください。F103C8 と F103CB、あるいは F401 と F411 の間のフラッシュ容量、ピン配置、クロックの違いがモデル化されています。

## ボードごとの詳細

| ボード                      | ボード上の LED                  | ボタン                                          | `Serial`            | `Wire` SDA / SCL |
| -------------------------- | ------------------------------- | ----------------------------------------------- | ------------------- | ---------------- |
| Blue Pill (F103C8, F103CB) | `PC13`、LOW で点灯              | リセットのみ                                    | `PA9` TX, `PA10` RX | `PB7` / `PB6`    |
| Black Pill (F411, F401)    | `PC13`、LOW で点灯              | `PA0` の KEY、押すと LOW（`INPUT_PULLUP`）      | `PA9` TX, `PA10` RX | `PB7` / `PB6`    |
| STM32F4 Discovery          | `PD12` から `PD15`、HIGH で点灯 | `PA0` の B1、押すと HIGH                        | `PA2` TX, `PA3` RX  | `PB7` / `PB8`    |
| Olimex STM32-H405          | `PC12`、LOW で点灯              | `PA0` の BUT、押すと LOW                        | `PA0` TX, `PA1` RX  | `PB7` / `PB6`    |
| Netduino 2 / Plus 2        | `PA10`、HIGH で点灯             | `PB11` の SW1、押すと HIGH                      | `PA0` TX, `PA1` RX  | `PB7` / `PB6`    |

SPI はすべてのボードで `PA5`（SCK）、`PA6`（MISO）、`PA7`（MOSI）にあります。ロジックは 3.3 V です。`analogRead()` は `analogReadResolution(12)` を呼ぶまで 0 から 1023 を返します。アナログパッドは `PA0` から `PA7`、`PB0`、`PB1` で、Discovery、Olimex、Netduino ではさらに `PC0` から `PC5` も使えます。

## ここでも実機でもスケッチが動かなくなる原因

- **Adafruit TFT ライブラリ**（ILI9341、ST7735、ST7789）: CS と RST は `PB12` や `PB10` のような通常のデジタルパッドに置き、`PA0` から `PA7`、`PB0`、`PB1` には決して置かないでください。ライブラリはこれらのピンを 8 ビットの符号付き数値で保持し、コアはアナログパッドを 127 より大きい番号にし、ライブラリはそれを「ピンなし」と解釈します。そのため CS は動かず、画面は真っ黒のままです。D/C はどこに置いてもかまいません。
- **`Keypad.h`** はコア 3.x でキーを取りこぼしたり重複したりします。行にプルアップが付かないためです。プロジェクトに `hal_conf_extra.h` というファイルを追加し、`#define INPUT_PULLUP INPUT_PULLUP` を書いてください。
- **`pulseIn()`** はコア 3.x でポートのピン 8 から 15（`PB8`...`PB15`）では 0 を返します。HC-SR04 の ECHO には `PB1` か `PA0` を使ってください。
- **`printf`** は浮動小数点数に対応していません。`Serial.print(x, 2)` で出力してください。
- **FastLED** はこれらのボードでは動作しません。**Adafruit NeoPixel** を使ってください。
- **バイトバッファを `uint64_t`、`double`、または奇数アドレスの構造体として読む**と、ここでもチップ上でも `HardFault_Handler` でボードが停止します。先に `memcpy` でバイトを取り出してください。
- **Olimex STM32-H405** ではボタンが `Serial` の TX と `PA0` を共有しています。出力するスケッチはボタンを読めません。`LED_BUILTIN` は Olimex と Netduino には存在しません。ピン名を使ってください。

## シミュレータにないもの

- **USB**: USB CDC 経由の `Serial`、`Keyboard`、`Mouse`。`Serial` は上の表のとおり UART 上にあります。
- 別のボードの **I2C または SPI スレーブ**としてのチップ: 2 つのボードは UART で接続してください。
- Discovery 自身の加速度計、オーディオ DAC、マイク。
- マルチ ADC モード、および RTC のタンパー入力とタイムスタンプ入力。

## ボードのイラストとピン配置

各ボードのキャンバス用イラストと完全なピンマップ（シミュレータから生成）:

[Blue Pill F103C8](/docs/ja/boards/reference/stm32-bluepill/) ·
[Blue Pill F103CB](/docs/ja/boards/reference/stm32-bluepill-f103cb/) ·
[Black Pill F411CE](/docs/ja/boards/reference/stm32-blackpill/) ·
[Black Pill F401CE](/docs/ja/boards/reference/stm32-blackpill-f401/) ·
[F4 Discovery](/docs/ja/boards/reference/stm32-f4-discovery/) ·
[Olimex H405](/docs/ja/boards/reference/stm32-olimex-h405/) ·
[Netduino Plus 2](/docs/ja/boards/reference/stm32-netduino-plus2/) ·
[Netduino 2](/docs/ja/boards/reference/stm32-netduino2/)
