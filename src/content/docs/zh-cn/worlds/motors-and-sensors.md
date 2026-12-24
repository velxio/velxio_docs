---
title: 电机与传感器
description: World 从电路中读取什么、向传感器回写什么，以及用各种驱动器驱动机器人的固件。
sidebar:
  order: 3
---

World 从不运行你的代码，也从不直接接触引脚。它读取电路驱动的内容，并写入传感器将要测量的值，因此固件就是运行在真实机器人上的同一份代码。

## World 读取的内容

| 部件                                    | World 获得的值                                                |
| --------------------------------------- | ------------------------------------------------------------- |
| 直流电机、带编码器的减速电机            | `drive`，从 -1 到 1：电机的占空比，符号表示方向               |
| 舵机                                    | `angle`，0 到 180 度                                         |
| LED                                     | `on`（点亮时为 true）和 `brightness`，0 到 1（跟随 PWM）      |
| RGB LED                                 | `red`、`green` 和 `blue`，各自 0 到 1（跟随 PWM）             |
| 蜂鸣器、Grove 蜂鸣器                    | `on`（发声时为 true）和 `frequency`，单位为 Hz 的音高         |
| 继电器                                  | `on`（线圈吸合时为 true）                                     |
| 步进电机                                | 程序启动以来轴的 `turns`，顺时针递增                          |
| 操纵杆、滑动开关                        | 人将其保持的位置：`x` 和 `y` 从 -1 到 1，`value` 为 0 或 1   |
| LCD 16x2 和 20x4、OLED、TFT、电子纸     | 屏幕上的画面，可用于模型或标牌                                |

电机的驱动值通过驱动它的任何元件读取：L293D、晶体管或 MOSFET、板载驱动器（Romeo 开发板），或直接连接到电机的引脚。机器人一侧会跟随其电机的平均驱动值，带有少量惯性（约 80 ms）和很小的死区，就像真实的变速箱一样。

LED、蜂鸣器或屏幕不会让任何物体运动，但你自行编写的 World 可以将其显示出来：路口的交通信号灯、门上方的警报器、停车场入口的空余车位数。展示库中的[场所](/docs/zh-cn/worlds/places/)对这三者都有呈现。

## World 写入的内容

| 部件                                   | 值                                                         | 固件如何读取                                                  |
| -------------------------------------- | ---------------------------------------------------------- | ------------------------------------------------------------- |
| DFRobot Gravity 巡线传感器（SEN0017）  | 反射率 0 到 1，`black`                                     | 位于黑色胶带上方时 `digitalRead(pin) == LOW`                  |
| DFRobot URM09，Trig 模式（SEN0388）    | 距离，2 到 500 cm                                          | 单引脚：10 微秒触发，然后 `pulseIn(pin, HIGH) / 58.0`         |
| DFRobot URM37 V5.0，PWM 模式           | 距离，2 到 500 cm                                          | 将 COMP/TRIG 拉低，然后 `pulseIn(ECHO, LOW) / 50`             |
| HC-SR04                                | 距离，2 到 400 cm                                          | TRIG 拉高 10 微秒，然后 `pulseIn(ECHO, HIGH) / 58.0`          |
| Grove 红外测距，80 cm                  | 距离，10 到 80 cm                                          | `analogRead`：越远电压越低                                    |
| PIR 运动传感器（HC-SR501）             | 有人移动                                                   | `digitalRead`：最后一次移动后保持 HIGH 3 秒                   |
| 光敏传感器模块（LDR）                  | 光照，单位 lux，0 到 1000                                  | AO 上的 `analogRead`：光越强电压越低                          |
| DHT22、Grove DHT11                     | 温度（摄氏度）、湿度（%）                                  | DHT 库，每 2 秒读取一次                                       |
| DS18B20                                | 温度（摄氏度），-55 到 125                                 | DallasTemperature 库                                          |
| NTC 温度传感器                         | 温度（摄氏度），-40 到 125                                 | `analogRead`：越热电压越低                                    |
| 土壤湿度（Grove、DFRobot）             | 湿度（%），0 表示干燥，100 表示在水中                      | `analogRead`：Grove 款越湿电压越高，DFRobot 款越湿电压越低    |
| 气体传感器（MQ-2，普通版和 Grove 版）  | 气体浓度 0 到 1023，Grove 版为 ppm                         | `analogRead`：气体越多电压越高                                |
| 火焰传感器                             | 强度，0 表示无火焰，1023 表示正前方有火焰                  | AOUT 上的 `analogRead`：有火焰时电压更低                      |
| Grove 水传感器                         | 浸湿程度（%）                                              | `analogRead`：越湿电压越低                                    |
| RFID 读卡器 RC522                      | 上面是否有卡，以及四张卡中的哪一张                         | MFRC522 库                                                    |
| Grove 125 kHz RFID 读卡器              | 经过的卡号                                                 | 读卡器的串口                                                  |
| MPU6050                                | 加速度（g）、旋转（度/秒）                                 | I2C，与真实芯片一样                                           |

在机器人上，距离传感器从保险杠正前方探测，每侧约有 12 度的窄锥角，而巡线传感器则采样正下方的垫子（或坡道）。在你自行编写的 World 中，由你决定每个传感器测量什么。

World 还可以按下电路中的**按钮**，以及**薄膜键盘**的按键：程序读取这些输入时，就如同你在画布上点击了它们一样。

## 驱动机器人：固件侧

驱动值的正负号决定方向。如果某一侧在 World 中反向运行，要么修改固件，要么在[场景编辑器](/docs/zh-cn/worlds/scene-editor/)中为该侧勾选 **Reverse**（反转）。

### L293D（任意开发板）

通道 1：EN1（PWM）配合 IN1 和 IN2，输出 OUT1 和 OUT2。通道 2：EN2 配合 IN3 和 IN4。IN1 为 HIGH 且 IN2 为 LOW 时为正驱动，EN1 上的占空比决定速度。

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

### DFRobot Romeo BLE 和 Romeo BLE mini

M1：方向 D4，PWM D5。M2：方向 D7，PWM D6。将每个电机接到开发板的 M1+/M1- 或 M2+/M2- 端子。

```cpp
void side(int dirPin, int pwmPin, int speed) {
  digitalWrite(dirPin, speed >= 0 ? HIGH : LOW);
  analogWrite(pwmPin, min(abs(speed), 255));
}
void drive(int left, int right) { side(4, 5, left); side(7, 6, right); }   // M1 left, M2 right
```

DFRobot 的 DFMobile 库（Devastator 示例使用）通过 `Robot.Direction(LOW, HIGH)` 将方向引脚拉低以表示前进，因此运行该库的机器人需要在两侧都勾选 **Reverse**。

### DFRobot Romeo ESP32-S3

四个 DRV8876 驱动器，采用 PH/EN 模式。M1 EN 12 / PH 13，M2 14 / 21，M3 9 / 10，M4 47 / 11。PH 为 HIGH 时前进。

```cpp
const int EN[4] = { 12, 14, 9, 47 }, PH[4] = { 13, 21, 10, 11 };
void motor(int i, int speed) {
  digitalWrite(PH[i], speed >= 0 ? HIGH : LOW);
  analogWrite(EN[i], min(abs(speed), 255));
}
void drive(int left, int right) { motor(0, left); motor(2, left); motor(1, right); motor(3, right); }
```

### 晶体管或 MOSFET

仅支持一个方向：栅极引脚的占空比就是驱动值。

## 行为

三传感器巡线程序：

```cpp
bool L = digitalRead(LINE_L) == LOW, C = digitalRead(LINE_C) == LOW, R = digitalRead(LINE_R) == LOW;
if (C && !L && !R) drive(150, 150);        // on the line
else if (L)        drive(40, 170);         // tape on the left: turn left
else if (R)        drive(170, 40);         // tape on the right: turn right
else               drive(-80, 80);         // lost: spin and look for it
```

避障程序向前行驶，当距离低于 20 到 35 cm 时停下、后退，并转向空间更大的一侧（装在舵机上的声呐可以先查看 0 度和 180 度方向）。每 50 到 100 ms 读取一次声呐，并且绝不在 `loop()` 中长时间阻塞。

在满驱动下，2WD 机器人的速度为 0.55 m/s，4WD 为 0.61 m/s，履带式为 0.36 m/s。对于在 22 mm 胶带上运行的巡线程序，将输出保持在 120 到 170（满值 255）之间即可使其留在线上。
