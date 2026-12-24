---
title: モーターとセンサー
description: World が回路から読み取るもの、センサーに書き戻すもの、および各ドライバーでロボットを駆動するファームウェア。
sidebar:
  order: 3
---

World はユーザーのコードを実行せず、ピンに直接触れることもありません。回路が駆動する内容を読み取り、センサーが測定するはずの値を書き込むため、ファームウェアは実機のロボットで動くものと同じコードになります。

## World が読み取るもの

| 部品                                    | World が取得する値                                          |
| --------------------------------------- | ------------------------------------------------------------- |
| DC モーター、エンコーダー付きギアモーター | `drive`、-1 から 1: モーターのデューティ、符号は方向 |
| サーボ                                   | `angle`、0 から 180 度                                     |
| LED                                     | `on`（点灯時に true）と `brightness`、0 から 1（PWM に追従）   |
| RGB LED                                 | `red`、`green`、`blue`、それぞれ 0 から 1（PWM に追従）          |
| ブザー、Grove ブザー                   | `on`（鳴っている間 true）と `frequency`、音高（Hz）  |
| リレー                                   | `on`（コイルが励磁されている間 true）                       |
| ステッピングモーター                           | プログラム開始以降のシャフトの `turns`、時計回りが正  |
| ジョイスティック、スライドスイッチ                  | 人が保持している位置: `x` と `y` は -1 から 1、`value` は 0 または 1 |
| LCD 16x2 および 20x4、OLED、TFT、e-paper   | モデルや看板に表示するための、画面上の画像        |

モーターの駆動は、それを駆動するものを通じて読み取られます。L293D、トランジスタまたは MOSFET、ボードのオンボードドライバー（Romeo ボード）、あるいはモーターに直接つながったピンなどです。ロボットの片側は、その側のモーターの平均駆動に追従します。実物のギアボックスのように、わずかな慣性（約 80 ms）と小さな不感帯があります。

LED、ブザー、画面は何も動かしませんが、自分で書く World ではこれらを表示できます。交差点の信号機、ドアの上のサイレン、駐車場入口の空き台数などです。ギャラリーの[場所](/docs/ja/worlds/places/)では、この 3 つすべてを実演しています。

## World が書き込むもの

| 部品                                   | 値                                                     | ファームウェアでの読み取り方法                                     |
| -------------------------------------- | ---------------------------------------------------------- | ------------------------------------------------------------- |
| DFRobot Gravity ライン追跡センサー（SEN0017） | 反射率 0 から 1、`black`                                | 黒いテープ上で `digitalRead(pin) == LOW`                 |
| DFRobot URM09、Trig モード（SEN0388）     | 距離、2 から 500 cm                                      | 1 本のピン: 10 us のトリガー後、`pulseIn(pin, HIGH) / 58.0`    |
| DFRobot URM37 V5.0、PWM モード           | 距離、2 から 500 cm                                      | COMP/TRIG を LOW にした後、`pulseIn(ECHO, LOW) / 50`            |
| HC-SR04                                | 距離、2 から 400 cm                                      | TRIG を 10 us HIGH にした後、`pulseIn(ECHO, HIGH) / 58.0`      |
| Grove 赤外線距離センサー、80 cm         | 距離、10 から 80 cm                                      | `analogRead`: 遠いほど電圧が低い                          |
| PIR 人感センサー（HC-SR501）           | 人の動き                                             | `digitalRead`: 最後の動きから 3 秒間 HIGH     |
| 光センサーモジュール（LDR）              | 照度（lux）、0 から 1000                                    | AO の `analogRead`: 明るいほど電圧が低い                 |
| DHT22、Grove DHT11                     | 温度（摂氏）、湿度（%）                      | DHT ライブラリ、2 秒に 1 回                         |
| DS18B20                                | 温度（摂氏）、-55 から 125                         | DallasTemperature ライブラリ                                 |
| NTC 温度センサー                 | 温度（摂氏）、-40 から 125                         | `analogRead`: 暖かいほど電圧が低い                           |
| 土壌水分（Grove、DFRobot）         | 水分率 %、0 が乾燥、100 が水中                       | `analogRead`: 濡れるほど、Grove 版では電圧が高く、DFRobot 版では低い |
| ガスセンサー（MQ-2、単体および Grove）     | ガスレベル 0 から 1023、Grove 版は ppm               | `analogRead`: ガスが多いほど電圧が高い                          |
| 炎センサー                           | 強度、0 が炎なし、1023 が目の前の炎       | AOUT の `analogRead`: 炎があると電圧が低い                  |
| Grove 水センサー                     | 濡れている割合（%）                                | `analogRead`: 濡れるほど電圧が低い                           |
| RFID リーダー RC522                      | カードが置かれているか、置かれている場合は 4 枚のうちどれか                     | MFRC522 ライブラリ                                           |
| Grove 125 kHz RFID リーダー              | 通過するカードの番号                           | リーダーのシリアルポート                                 |
| MPU6050                                | 加速度（g）、回転速度（度/秒）          | I2C、実チップと同様                                       |

ロボットでは、距離センサーはバンパーから真正面を見据え、左右それぞれ約 12 度の狭い円錐範囲を持ちます。ラインセンサーは真下のマット（またはランプ）をサンプリングします。自分で作る World では、各センサーが何を測定するかを決められます。

World は回路の **プッシュボタン**や **メンブレンキーパッド**のキーを押すこともできます。プログラムは、キャンバス上でそれらをクリックした場合と同じように読み取ります。

## ロボットを駆動する：ファームウェア側

駆動値の符号が方向を決めます。World 上で片側が逆に回る場合は、ファームウェアを修正するか、[シーンエディター](/docs/ja/worlds/scene-editor/)でその側の **Reverse**（逆転）にチェックを入れます。

### L293D（任意のボード）

チャネル 1: EN1（PWM）と IN1、IN2、出力は OUT1 と OUT2。チャネル 2: EN2 と IN3、IN4。IN1 が HIGH、IN2 が LOW のときが正の駆動で、EN1 のデューティが速度を決めます。

```cpp
// Arduino Uno: left motor on channel 1, right motor on channel 2
const int EN_L = 5, IN1 = 4, IN2 = 7;
const int EN_R = 6, IN3 = 8, IN4 = 12;

void side(int en, int a, int b, int speed) {   // speed -255..255
  digitalWrite(a, speed >= 0 ? HIGH : LOW);
  digitalWrite(b, speed >= 0 ? LOW : HIGH);
  analogWrite(en, min(abs(speed), 255));
}

void drive(int left, int right) {
  side(EN_L, IN1, IN2, left);
  side(EN_R, IN3, IN4, right);
}
```

### DFRobot Romeo BLE および Romeo BLE mini

M1: 方向 D4、PWM D5。M2: 方向 D7、PWM D6。各モーターをボードの M1+/M1- または M2+/M2- 端子に配線します。

```cpp
void side(int dirPin, int pwmPin, int speed) {
  digitalWrite(dirPin, speed >= 0 ? HIGH : LOW);
  analogWrite(pwmPin, min(abs(speed), 255));
}
void drive(int left, int right) { side(4, 5, left); side(7, 6, right); }   // M1 left, M2 right
```

DFRobot の DFMobile ライブラリ（Devastator のサンプルで使用）は、`Robot.Direction(LOW, HIGH)` で前進時に方向ピンを LOW に駆動するため、これを使うロボットでは両側で **Reverse** にチェックを入れる必要があります。

### DFRobot Romeo ESP32-S3

PH/EN モードの 4 つの DRV8876 ドライバー。M1 は EN 12 / PH 13、M2 は 14 / 21、M3 は 9 / 10、M4 は 47 / 11。PH が HIGH で前進です。

```cpp
const int EN[4] = { 12, 14, 9, 47 }, PH[4] = { 13, 21, 10, 11 };
void motor(int i, int speed) {
  digitalWrite(PH[i], speed >= 0 ? HIGH : LOW);
  analogWrite(EN[i], min(abs(speed), 255));
}
void drive(int left, int right) { motor(0, left); motor(2, left); motor(1, right); motor(3, right); }
```

### トランジスタまたは MOSFET

一方向のみ: ゲートピンのデューティが駆動値になります。

## 動作

3 センサーのライントレーサー:

```cpp
bool L = digitalRead(LINE_L) == LOW, C = digitalRead(LINE_C) == LOW, R = digitalRead(LINE_R) == LOW;
if (C && !L && !R) drive(150, 150);        // on the line
else if (L)        drive(40, 170);         // tape on the left: turn left
else if (R)        drive(170, 40);         // tape on the right: turn right
else               drive(-80, 80);         // lost: spin and look for it
```

障害物回避ロボットは前進し、20 から 35 cm を下回ると停止して後退し、より広い方へ向きを変えます（サーボ上のソナーで先に 0 度と 180 度を調べることもできます）。ソナーは 50 から 100 ms ごとに読み取り、`loop()` 内で長時間ブロックしないでください。

フル駆動時の速度は、2WD ロボットが 0.55 m/s、4WD が 0.61 m/s、タンクが 0.36 m/s です。22 mm テープのライントレーサーでは、255 のうち 120 から 170 にするとライン上を維持できます。
