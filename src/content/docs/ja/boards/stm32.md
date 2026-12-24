---
title: STM32
description: "Blue Pill、Black Pill、Nucleo、F4 Discovery など：ブラウザで動く ARM Cortex-M ボード。"
sidebar:
  badge: PRO
  order: 6
---

定番の STM32 ボードを、チップとボードごとブラウザでエミュレート：

| ボード                            | MCU                              | コア           |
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

**言語：** Arduino C++（STM32duino コア）。

![Velxio キャンバス上の STM32 Blue Pill](../../../../assets/docs/boards/stm32-bluepill.png)

## 動作環境

ボードはブラウザのタブ内で、Velxio 独自の STM32 エンジン上で、チップ本来の速度で動作します。ファームウェアは実機のボードが受け取るものと同じで、本物の `stm32` Arduino コア（STM32duino 3.1.0）でビルドされるため、レジスタレベルのコード（`HAL_` 呼び出し、ペリフェラルへの直接アクセス）も机上の実機と同じようにビルドされ、動作します。GPIO、割り込み、タイマーと PWM、`Servo`、`tone()`、ADC、DAC、すべての UART（RTS と CTS、LIN ブレーク、同期クロックを含む）、SMBus 付きの I2C、SPI、I2S、CAN、USB ポート、RTC、`EEPROM`、ウォッチドッグ、スリープモード、メモリ保護ユニット、FreeRTOS が動作し、[3D World](/docs/ja/worlds/overview/) も同様です。STM32 ボードは有料ファミリーで、無料アカウントでは 3 回の試用セッションがあります。詳しくは[プラン](/docs/ja/getting-started/plans/)をご覧ください。

STM32 は UART、I2C、SPI を介してあらゆる種類の他のボードと通信でき、スレーブになることもできます：`Wire.begin(8)`、または `SPI.setSSEL(PA4)` と `SPI.begin(SPI_PERIPHERAL)`。詳しくは[相互に通信するボード](/docs/ja/circuit-editor/boards-together/)をご覧ください。

お持ちの正確なバリアントを選んでください：F103C8 と F103CB、F401 と F411、F407VE と F407VG の間のフラッシュ容量、ピン配置、クロックの違いがモデル化されています。Nucleo は工場出荷時のまま（はんだブリッジを含む）描かれており、Nucleo-F103RB はコアが設定する 64 MHz で動作し、72 MHz ではありません。

## ボードごとの詳細

| ボード                         | ボード上の LED                                     | ボタン                                                                                                              | `Serial`                                  | `Wire` SDA / SCL          |
| ----------------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- | ------------------------- |
| Blue Pill (F103C8, F103CB)    | `PC13`、LOW で点灯                                 | リセットのみ                                                                                                          | `PA9` TX、`PA10` RX                       | `PB7` / `PB6`             |
| Black Pill (F411, F401)       | `PC13`、LOW で点灯                                 | `PA0` の KEY、押すと LOW（`INPUT_PULLUP`）                                                                     | `PA9` TX、`PA10` RX                       | `PB7` / `PB6`             |
| STM32F4 Discovery             | `PD12` から `PD15`、HIGH で点灯                      | `PA0` の B1、押すと HIGH                                                                                      | `PA2` TX、`PA3` RX                        | `PB7` / `PB8`             |
| Olimex STM32-H405             | `PC12`、LOW で点灯                                 | `PA0` の BUT、押すと LOW                                                                                      | `PA0` TX、`PA1` RX                        | `PB7` / `PB6`             |
| Netduino 2 / Plus 2           | `PA10`、HIGH で点灯                                | `PB11` の SW1、押すと HIGH                                                                                    | `PA0` TX、`PA1` RX                        | `PB7` / `PB6`             |
| Nucleo-F103RB, F401RE, F411RE | LD2 `PA5` (D13)、HIGH で点灯                       | `PC13` の B1、押すと LOW（ボード上にプルアップ）                                                               | `PA2` TX、`PA3` RX、ST-LINK へ        | `PB9` / `PB8` (D14 / D15) |
| Black F407VE / F407VG         | `LED_D2` `PA6` と `LED_D3` `PA7`、LOW で点灯      | `PE4` の K0 と `PE3` の K1、押すと LOW（`INPUT_PULLUP`）；`PA0` の K_UP、押すと HIGH（`INPUT_PULLDOWN`） | `PA9` TX、`PA10` RX                       | `PB9` / `PB8`             |
| Maple Mini                    | `PB1`（ピン 33）、HIGH で点灯                        | `PB8`（ピン 32）の BUT、押すと HIGH                                                                            | `PA9` TX、`PA10` RX                       | `PB7` / `PB6`             |
| Black Pill F103C8             | `PB12`、LOW で点灯                                 | リセットのみ                                                                                                          | `PA9` TX、`PA10` RX                       | `PB7` / `PB6`             |
| Feather STM32F405             | 赤 `PC1` (13)、HIGH で点灯；`PC0` (8) の NeoPixel | リセットのみ                                                                                                          | `PB10` TX、`PB11` RX（TX と RX パッド） | `PB7` / `PB6`             |

SPI は `PA5` (SCK)、`PA6` (MISO)、`PA7` (MOSI) にありますが、black F407（`PB3`、`PB4`、`PB5`、NRF24L01 ソケットのもの）と Feather（`PB13`、`PB14`、`PB15` の SPI2、その SCK、MI、MO パッド）は例外です。Nucleo ではこの 3 つは D13 から D11 で、SCK が LD2 を点滅させます。ロジックは 3.3 V、Discovery では 3.0 V で、レギュレータの後にダイオードがあります：その HIGH ピン、`3V3` パッド、`analogRead()` のフルスケールがそれです。`analogRead()` は `analogReadResolution(12)` を呼ぶまで 0 から 1023 を返します。アナログパッドは、ピルでは `PA0` から `PA7`、`PB0`、`PB1`；Nucleo、Discovery、black F407、Olimex、Netduino では同じものに加えて `PC0` から `PC5`；Maple Mini では `PA0` から `PA7` と `PB0`（`PB1` は LED）；Feather では A0 から A5（`PA4` から `PA7`、`PC4`、`PC5`）のみで、コアが ADC にマップするのはこれらのパッドだけです。Nucleo では A0 から A5 は `PA0`、`PA1`、`PA4`、`PB0`、`PC1`、`PC0` です。

## アナログ出力

F405、F407、F205 を搭載したボードは、`PA4` と `PA5`（Feather の A0 と A1）に DAC を備えています。そこでの `analogWrite()` は PWM ではなく一定の電圧をピンに出力し、0 から 255 が 0 V から 3.3 V（Discovery では 3.0 V）に対応します。`analogWriteResolution(12)` の後は 0 から 4095 が同じ範囲になります。同じ配線につながったアナログ入力は、このボードのものでも別のボードのものでも、その電圧を読み取ります。カスタムチップと[オシロスコープ](/docs/ja/instruments/oscilloscope/)も同様です。

この出力は 5 kohm 以上の負荷を想定しています。LED には別のピンを使うか、DAC の後にトランジスタまたはオペアンプを入れてください。DAC に直接つなぐと、赤色 LED は約 1.7 V 未満では消えたままで、それより上でも暗くしか光りません。これは実機でも同じです。

## ボード自体がピンに与えるもの

- **リセットパッド**（シルクの `NRST`、`RST`、`R`）は動作します：回路が LOW に保っている間チップはリセット状態のままで、どのピンも駆動されず、離すとスケッチが最初からやり直されます。専用のプルアップがあるため、リセットボタンを `GND` との間に置くのに抵抗は不要です。
- **ボードにはんだ付けされた抵抗**は回路の一部です：Blue Pill では `PA12` から 3.3 V へ 10 kohm、Discovery の `PB6` と `PB9` に 4.7 kohm、Feather の `PB6` と `PB7` に 10 kohm（その I2C はこれ以上不要です）。
- **Discovery の加速度センサー**、LIS3DSH は `SPI`（`PA5`、`PA6`、`PA7`）で応答し、CS は `PE3`、INT1 は `PE0`、INT2 は `PE1` です。ボードの下の **Sensors**（センサー）を押し、Tilt パッドをドラッグして傾けます。X はボードの左端を、Y は下端を指します。平らに置くと Z は 1 g を読みます。新しいサンプルは INT1 で通知されます。FIFO とステートマシンは実装されていないため、INT2 は決して動きません。別の部品が `SPI` を使っている間は `PE3` を HIGH に保ってください。
- **black F407 と Feather の microSD スロット**にはカードが入っていて、チップの SDIO につながっています：クロックは `PC12`、コマンドは `PD2`、データは `PC8` から `PC11` です。部品の配置も配線も要りません。ライブラリ **STM32duino STM32SD**（FatFs も一緒に入ります）をインストールし、ピンを指定せずに `SD.begin()` を呼び出してください。`SD` ライブラリは `SPI` 上の microSD モジュール用です。カードにはプロジェクトのデータファイルが入っています。ボードの下の **SD カードのファイル** ボタンで自分のファイルを追加でき、スケッチが書いたものも一覧できます。例：[microSD カードに記録する](https://velxio.dev/example/stm32-black-f407ve-microsd)。

## USB ポート

Nucleo を除くすべてのボードでは、USB ソケットはチップ自身のもので、Velxio はケーブルの向こう側にコンピューターを持っています。ボードのシリアルポートを開き、ボードをキーボードやマウスとして認識します。スケッチがここで何を使えるかは、Arduino IDE のメニュー **USB support** で決まります。Velxio では、ボードを右クリックして**ボードの設定**を開きます。

| ボードの設定                       | Arduino IDE の USB support               | スケッチで使えるもの                                                         |
| ---------------------------------- | ---------------------------------------- | ---------------------------------------------------------------------------- |
| スケッチが使うもの                 |                                          | 使っていれば `Keyboard.h` と `Mouse.h`、または `SerialUSB`。`Serial` は UART |
| なし                               | None                                     | USB 上には何もない。`Serial` は UART                                         |
| シリアルポート（Serial として）    | CDC (generic 'Serial' supersede U(S)ART) | USB 経由の `Serial`                                                          |
| シリアルポート（SerialUSB として） | CDC (no generic 'Serial')                | USB 経由の `SerialUSB`。`Serial` は UART                                     |
| キーボードとマウス                 | HID (keyboard and mouse)                 | `Keyboard.h` と `Mouse.h`。`Serial` は UART                                  |

ボードは最初のもので始まり、ビルドログに何を使ったかが表示されます。

- **シリアルモニタ**は、スケッチが最初にそこへ出力したテキストからの USB ポートの端末で、双方向です。
- **スケッチが最初に出力した内容は失われます**。実機のボードと同じです。コンピューターが `setup()` の開始からポートを開くまでに約 0.15 秒かかり、実際のコンピューターではもっと長くかかることがよくあります。`while (!Serial);` または `while (!SerialUSB);` で待ちます。
- **キーボードやマウス**には、ここで入力するウィンドウがありません。シリアルモニタがボードの動作を伝えます: `USB keyboard: Hello`、`USB mouse: moved by 20, 10`。
- **`Keyboard.println()`** はこのコアではテキストを入力し、Enter は入力しません。`Keyboard.print()` の後に `Keyboard.write(KEY_RETURN)` を書きます。
- **`Mouse`** は 2 回の呼び出しの間に 10 ms が必要です。コンピューターは 8 ms ごとに移動を受け取り、コアは別の呼び出しが待っている間に来たものを捨てます。

**Nucleo** では、ソケットは ST-LINK のもので、`Serial` を中継します。チップ自身の USB にはコネクタがありません。

## I2S でのサウンド

F2 と F4 のボードは I2S2 または I2S3 で **MAX98357A** や **PCM5102A** に音を送れます（F411 には I2S が 5 つあります）。Arduino コアにはそのためのライブラリがありませんが、ST の HAL はすでに組み込まれています：`HAL_I2S_Init()` と `HAL_I2S_Transmit_DMA()` を呼び出してください。例：[Black Pill とアンプで曲を鳴らす](https://velxio.dev/example/stm32-blackpill-i2s-amplifier)。

**Discovery** にはオーディオジャックにつながる専用の DAC、CS43L22 があります。音は I2S3（MCK `PC7`、CK `PC10`、WS `PA4`、SD `PC12`）から届き、スケッチが I2C のアドレス 0x4A（SCL `PB6`、SDA `PB9`）で設定します。`PD4` はそのリセットで、スケッチが HIGH にするまで LOW です。ジャックの音はお使いのコンピューターから聞こえます。DAC がリセットのまま、マスタークロックがない、電源が切れている、またはヘッドホン出力がオフのときは音が出ず、シリアルモニターがそのどれなのかを伝えます。MB997-E01 までのボードには CS43L22 が、新しい MB997-G01 にはアドレス 0x1A の WM8904 が載っていて、この例は後者を設定しません。例：[オーディオジャックで曲を鳴らす](https://velxio.dev/example/stm32-f4-discovery-audio)。

## ここでスケッチが壊れる原因（実機でも同じ）

- **Adafruit TFT ライブラリ**（ILI9341、ST7735、ST7789）：CS と RST は、コアがデジタルピンとして番号付けするピン（`PB12` と `PB10`、Feather では 11 と 12、`PC3` と `PC2`）に置き、アナログピンとして番号付けするピンには決して置かないでください。ライブラリは CS と RST を 8 ビット符号付き数値に保持し、127 までしか表せません。コアはアナログピンを 192 から番号付けし、ライブラリはそれを「ピンなし」と解釈します：CS は決して動かず、画面は黒いままです。D/C はどこでも構いません。アナログとして番号付けされるピンは、ピルでは `PA0` から `PA7`、`PB0`、`PB1`、Maple Mini では `PA0` から `PA7` と `PB0`、Feather では A0 から A5（`PA4` から `PA7`、`PC4`、`PC5`）、その他のボードでは `PA0` から `PA7`、`PB0`、`PB1`、`PC0` から `PC5` です（Nucleo-F103RB は `PA2` と `PA3` をデジタルピン 1 と 0 として番号付けします）。
- **`Keypad.h`** はコア 3.x でキーを見逃したり繰り返したりします：その行にプルアップが付きません。プロジェクトに `hal_conf_extra.h` ファイルを追加し、`#define INPUT_PULLUP INPUT_PULLUP` を書いてください。
- **`pulseIn()`** はコア 3.x でポートのピン 8 から 15（`PB8`...`PB15`）で 0 を返します。HC-SR04 の ECHO には、ポートのピン 0 から 7（`PB1` や `PA0` など）を使ってください。
- **`printf`** は浮動小数点数に対応していません：`Serial.print(x, 2)` で出力してください。
- **FastLED** はこれらのボードでは動作しません：**Adafruit NeoPixel** を使ってください。
- **`GND` に接続された I2C ライン**はバスをビジーに保ち、`Wire.endTransmission()` はそれが離されるまで 4 を返します。間違ったピンに配線がないか確認してください。
- **`Wire` と `PB3`、`PB4`、`PB5` の SPI** は STM32F103（Blue Pill、Black Pill F103C8、Maple Mini、Nucleo-F103RB）では併用できません。I2C1 が有効な間、そのアラート信号が `PB5` を占有します：SPI は 1 しか送らず、`PB5` の PWM は HIGH のままです。ST はチップのエラッタシート（ES096、2.3.7）でこれを述べており、シリアルモニターには `[Velxio]` で始まる行が出ます。SPI は `PA5`、`PA6`、`PA7` に置くか、`Wire.begin()` の前に `Wire.setSDA(PB11)` と `Wire.setSCL(PB10)` で `Wire` を I2C2 に移してください。
- **一度も設定されない変数**は任意の値を持ちます。電源を入れたばかりのチップのメモリはノイズを含み、ここでも同様で、Run のたびに別のノイズになります：スケッチが書き込む前に読むローカル変数や `malloc()` は毎回異なる値を返します。グローバル変数は 0 から始まります。
- **black F407 や Feather の microSD スロットへの書き込み**は、ときどき失敗することがあります。512 バイトのブロック数千個に 1 個ほどです。STM32SD は各ブロックを 1 ワードずつチップに渡すため、コアの 1 ms 割り込みが最初の数ワードに重なると、チップは送るデータが間に合わず、そのブロックを捨てます。すると `print()` と `write()` は渡された数より少ない値を返し、その後はファイルを開き直すまで 0 を返します。上の例のように、戻り値を確認してください。
- **`uint64_t`、`double`、または構造体として奇数アドレスから読まれるバイトバッファ**は、ここでもチップ上でも `HardFault_Handler` でボードを停止させます：まず `memcpy` でバイトをコピーしてください。
- **Olimex STM32-H405** ではボタンが `PA0` を `Serial` の TX と共有します：出力するスケッチはボタンを読めません。`LED_BUILTIN` は Olimex と Netduino には存在しません：ピン名を使ってください。
- **Nucleo** では Arduino の D0 と D1 ピンは出荷時のままでは接続されていません（はんだブリッジ SB62 と SB63 が開いています）：`Serial` は ST-LINK へ行き、`D0` や `D1` に配線しても何にも届きません。その A4 と A5 は `PC1` と `PC0` で、I2C ではありません。**Nucleo-F103RB** では LD2 の `analogWrite()` は点灯を切り替えるだけです：そこでは `PA5` にタイマーがありません。F401RE と F411RE は調光できます。
- **black F407** では、`D2` と `D3` はコアが Arduino ピン 2 と 3 に付けた名前なので、`const int D2 = PA6;` はコンパイルできません：LED は `LED_D2` と `LED_D3` で、LOW で点灯します。
- **Black Pill F103C8** では LED は `PB12` で、`PC13` ではありません：`PC13` を点滅させる Blue Pill のスケッチでは、実機と同じく暗いままです。
- **Feather STM32F405** では、`Serial` は TX と RX パッドに出力します。USB-C ポートを使うには、**ボードの設定**で選びます。
- **Maple Mini** には 32.768 kHz のクリスタルがありません：LSE で動かすよう設定された RTC は決して起動しません。

## シミュレータにないもの

- **シリアルポート、キーボード、マウス以外の種類の USB デバイス**。コンピューターは他のデバイスと同じようにこれを設定しますが、その後は何も通信しません。
- **Ethernet、FSMC、カメラインターフェース**。
- Discovery のマイク、black F407 と Feather の SPI フラッシュチップ、Netduino Plus 2 の microSD スロット。`SPI` 上の microSD モジュールはどのボードでも動作します。
- UART のスマートカードモードと IrDA モード。
- 故障する電源やクリスタル：電圧検出器（PVD）はボードの電源を読み、それは決して変動せず、クロックセキュリティシステムも報告するものがありません。

## ボードのアートとピン配置

各ボードのキャンバスアートと完全なピンマップ（シミュレータから生成）：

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
