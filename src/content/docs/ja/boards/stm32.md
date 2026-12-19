---
title: STM32
description: Blue Pill、Black Pill、Nucleo、F4 Discovery など、ブラウザで動く ARM Cortex-M ボード。
sidebar:
  badge: PRO
  order: 6
---

定番の STM32 ボードを、チップとボードの両方までエミュレートしてブラウザで動かします:

| ボード                           | MCU                              | コア           |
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

**言語:** Arduino C++（STM32duino コア）。

![Velxio キャンバス上の STM32 Blue Pill](../../../../assets/docs/boards/stm32-bluepill.png)

## 動作環境

ボードはブラウザのタブ内で、Velxio 独自の STM32 エンジン上で、チップ本来の速度で動作します。ファームウェアは実機のボードが受け取るものと同じで、本物の `stm32` Arduino コア（STM32duino 3.1.0）でビルドされるため、レジスタレベルのコード（`HAL_` 呼び出し、ペリフェラルへの直接アクセス）も机上の実機と同じようにビルドされ、同じように動作します。GPIO、割り込み、タイマーと PWM、`Servo`、`tone()`、ADC、すべての UART、I2C、SPI、RTC、`EEPROM`、ウォッチドッグ、スリープモード、FreeRTOS が動作し、[3D World](/docs/ja/worlds/overview/) も使えます。STM32 ボードは有料ファミリーで、無料アカウントでは 3 回のトライアルセッションが利用できます。詳しくは[プラン](/docs/ja/getting-started/plans/)をご覧ください。

お持ちの正確なバリアントを選んでください。F103C8 と F103CB、F401 と F411、あるいは F407VE と F407VG の間のフラッシュ容量、ピン配置、クロックの違いがモデル化されています。Nucleo は出荷時の状態どおり、はんだブリッジも含めて描かれており、Nucleo-F103RB はコアが設定する 64 MHz で動きます（72 MHz ではありません）。

## ボードごとの詳細

| ボード                        | ボード上の LED                                      | ボタン                                                                                                   | `Serial`                                  | `Wire` SDA / SCL           |
| ----------------------------- | --------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | ----------------------------------------- | -------------------------- |
| Blue Pill (F103C8, F103CB)    | `PC13`、LOW で点灯                                  | リセットのみ                                                                                             | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`              |
| Black Pill (F411, F401)       | `PC13`、LOW で点灯                                  | `PA0` の KEY、押すと LOW（`INPUT_PULLUP`）                                                               | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`              |
| STM32F4 Discovery             | `PD12` から `PD15`、HIGH で点灯                     | `PA0` の B1、押すと HIGH                                                                                 | `PA2` TX, `PA3` RX                        | `PB7` / `PB8`              |
| Olimex STM32-H405             | `PC12`、LOW で点灯                                  | `PA0` の BUT、押すと LOW                                                                                 | `PA0` TX, `PA1` RX                        | `PB7` / `PB6`              |
| Netduino 2 / Plus 2           | `PA10`、HIGH で点灯                                 | `PB11` の SW1、押すと HIGH                                                                               | `PA0` TX, `PA1` RX                        | `PB7` / `PB6`              |
| Nucleo-F103RB, F401RE, F411RE | LD2 `PA5`（D13）、HIGH で点灯                       | `PC13` の B1、押すと LOW（ボード上にプルアップ）                                                         | `PA2` TX, `PA3` RX、ST-LINK へ            | `PB9` / `PB8`（D14 / D15） |
| Black F407VE / F407VG         | `LED_D2` `PA6` と `LED_D3` `PA7`、LOW で点灯        | `PE4` の K0 と `PE3` の K1、押すと LOW（`INPUT_PULLUP`）。`PA0` の K_UP、押すと HIGH（`INPUT_PULLDOWN`） | `PA9` TX, `PA10` RX                       | `PB9` / `PB8`              |
| Maple Mini                    | `PB1`（ピン 33）、HIGH で点灯                       | `PB8`（ピン 32）の BUT、押すと HIGH                                                                      | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`              |
| Black Pill F103C8             | `PB12`、LOW で点灯                                  | リセットのみ                                                                                             | `PA9` TX, `PA10` RX                       | `PB7` / `PB6`              |
| Feather STM32F405             | 赤 `PC1`（13）、HIGH で点灯。NeoPixel は `PC0`（8） | リセットのみ                                                                                             | `PB10` TX, `PB11` RX（TX と RX のパッド） | `PB7` / `PB6`              |

SPI は `PA5`（SCK）、`PA6`（MISO）、`PA7`（MOSI）にあります。例外は黒い F407（NRF24L01 ソケットの `PB3`、`PB4`、`PB5`）と Feather（SCK、MI、MO パッドの `PB13`、`PB14`、`PB15` にある SPI2）です。Nucleo ではこの 3 本が D13 から D11 にあたり、SCK で LD2 がちらつきます。ロジックは 3.3 V です。`analogRead()` は `analogReadResolution(12)` を呼ぶまで 0 から 1023 を返します。アナログパッドは、ピル型ボードでは `PA0` から `PA7`、`PB0`、`PB1`、Nucleo、Discovery、黒い F407、Olimex、Netduino ではそれに加えて `PC0` から `PC5`、Maple Mini では `PA0` から `PA7` と `PB0`（`PB1` は LED）、Feather では A0 から A5（`PA4` から `PA7`、`PC4`、`PC5`）だけで、コアが ADC につなぐパッドはこれだけです。A0 から A5 は、Nucleo では `PA0`、`PA1`、`PA4`、`PB0`、`PC1`、`PC0` です。

## ここでも実機でもスケッチが動かなくなる原因

- **Adafruit TFT ライブラリ**（ILI9341、ST7735、ST7789）: CS と RST は、`PB12` や `PB10`（Feather では 11 と 12、つまり `PC3` と `PC2`）のように、コアがデジタルピンとして番号を付けるピンに置き、アナログピンとして番号を付けるピンには決して置かないでください。ライブラリは CS と RST を 127 までしか入らない 8 ビットの符号付き数値で保持し、コアはアナログピンに 192 以上の番号を付けるため、ライブラリはそれを「ピンなし」と解釈します。そのため CS は動かず、画面は真っ黒のままです。D/C はどこに置いてもかまいません。アナログとして番号が付くピンは、ピル型ボードでは `PA0` から `PA7`、`PB0`、`PB1`、Maple Mini では `PA0` から `PA7` と `PB0`、Feather では A0 から A5（`PA4` から `PA7`、`PC4`、`PC5`）、その他のボードでは `PA0` から `PA7`、`PB0`、`PB1`、`PC0` から `PC5` です（Nucleo-F103RB は `PA2` と `PA3` をデジタルピン 1 と 0 として番号付けします）。
- **`Keypad.h`** はコア 3.x でキーを取りこぼしたり重複したりします。行にプルアップが付かないためです。プロジェクトに `hal_conf_extra.h` というファイルを追加し、`#define INPUT_PULLUP INPUT_PULLUP` を書いてください。
- **`pulseIn()`** はコア 3.x でポートのピン 8 から 15（`PB8`...`PB15`）では 0 を返します。HC-SR04 の ECHO には、`PB1` や `PA0` のようにポートのピン 0 から 7 を使ってください。
- **`printf`** は浮動小数点数に対応していません。`Serial.print(x, 2)` で出力してください。
- **FastLED** はこれらのボードでは動作しません。**Adafruit NeoPixel** を使ってください。
- **バイトバッファを `uint64_t`、`double`、または奇数アドレスの構造体として読む**と、ここでもチップ上でも `HardFault_Handler` でボードが停止します。先に `memcpy` でバイトを取り出してください。
- **Olimex STM32-H405** ではボタンが `Serial` の TX と `PA0` を共有しています。出力するスケッチはボタンを読めません。`LED_BUILTIN` は Olimex と Netduino には存在しません。ピン名を使ってください。
- **Nucleo** では、出荷時のボードの Arduino D0 と D1 ピンはつながっていません（はんだブリッジ SB62 と SB63 が開放）。`Serial` は ST-LINK に向かい、`D0` や `D1` に配線してもどこにも届きません。A4 と A5 は `PC1` と `PC0` で、I2C ではありません。**Nucleo-F103RB** では、LD2 への `analogWrite()` は点灯と消灯を切り替えるだけです。F103RB の `PA5` にはタイマーがないためです。F401RE と F411RE では明るさを変えられます。
- **黒い F407** では、`D2` と `D3` はコアが Arduino のピン 2 と 3 に付けた名前なので、`const int D2 = PA6;` はコンパイルできません。LED は `LED_D2` と `LED_D3` で、LOW で点灯します。
- **Black Pill F103C8** の LED は `PC13` ではなく `PB12` です。`PC13` を点滅させる Blue Pill のスケッチでは、実機と同じく LED は消えたままです。
- **Feather STM32F405** の `Serial` は、USB-C ポートではなく TX と RX のパッドに出力します。
- **Maple Mini** には 32.768 kHz の水晶がありません。LSE で動かすよう設定した RTC は起動しません。

## シミュレータにないもの

- **USB**: USB CDC 経由の `Serial`、`Keyboard`、`Mouse`。`Serial` は上の表のとおり UART 上にあります。
- 別のボードの **I2C または SPI スレーブ**としてのチップ: 2 つのボードは UART で接続してください。
- Discovery 自身の加速度計、オーディオ DAC、マイク、そして黒い F407 と Feather の microSD スロットと SPI フラッシュチップ。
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
[Netduino 2](/docs/ja/boards/reference/stm32-netduino2/) ·
[Nucleo-F103RB](/docs/ja/boards/reference/stm32-nucleo-f103rb/) ·
[Nucleo-F401RE](/docs/ja/boards/reference/stm32-nucleo-f401re/) ·
[Nucleo-F411RE](/docs/ja/boards/reference/stm32-nucleo-f411re/) ·
[Black F407VE](/docs/ja/boards/reference/stm32-black-f407ve/) ·
[Black F407VG](/docs/ja/boards/reference/stm32-black-f407vg/) ·
[Maple Mini](/docs/ja/boards/reference/stm32-maple-mini/) ·
[Black Pill F103C8](/docs/ja/boards/reference/stm32-blackpill-f103c8/) ·
[Feather STM32F405](/docs/ja/boards/reference/stm32-feather-f405/)
