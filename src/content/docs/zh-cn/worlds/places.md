---
title: 日常生活中的场所
description: 已完成的项目，包含电路、固件以及由该电路驱动的 3D 场景。打开一个，按 Run，然后把它改成你自己的项目。
sidebar:
  order: 1.5
---

这些是人们最常构建的项目，每一个都已完成：电路、固件，以及一个让它正常工作的 [World](/docs/zh-cn/worlds/overview/)。电路中的超声波传感器测量在道闸前等待的汽车，而道闸升起是因为电路中的舵机转动了。在画布上剪断一根导线，它在场景中也会停止工作。

打开一个，按 **Run**，然后使用场景中的按钮。保存后，它就成为一个属于你自己的项目，可以随意修改。

## 街道与汽车

### 带道闸的停车场

![一辆汽车在停车场道闸前等待，头顶是显示空余车位数量的标志牌](../../../../assets/docs/worlds/place-parking.webp)

[打开项目](https://velxio.dev/example/uno-smart-parking-3d)。
Arduino Uno、四个 HC-SR04、一个舵机、一个带 I2C 的 LCD 16x2、两个 LED。

一个 HC-SR04 检测入口处的汽车，另外三个监测车位。只有当有空位时道闸才会升起，并且会等到汽车通过后才落下。LCD 显示还剩多少个空位。

- **场景中：** 发送汽车，点击已停好的汽车让它离开，或开始高峰时段。**Sensors** 显示或隐藏每个 HC-SR04 能看到的内容。
- **要修改：** 汽车被视为等待的距离（`CAR_WAITING`）和被视为已停车的距离（`SPACE_TAKEN`）。

### 带过街按钮的交通灯

![行人在斑马线过街，一辆汽车在红灯前等待](../../../../assets/docs/worlds/place-crossing.webp)

[打开项目](https://velxio.dev/example/uno-traffic-light-crossing-3d)。
Arduino Uno、五个 LED、一个按钮、一个 HC-SR04。

三个 LED 是汽车信号灯，两个是行人信号灯。有人按下按钮后，程序会寻找没有汽车的时机，让汽车停下并让行人通过，绿灯在结束前会闪烁。

- **场景中：** 发送行人和汽车，或发送一个不看灯的匆忙行人。
- **要修改：** 信号灯的各个时间都位于 sketch 顶部（`WALK_TIME`、`YELLOW_TIME`、`LONGEST_WAIT`）。

### 车库泊车传感器

![一辆汽车倒车进入车库，朝距离传感器和墙上的三盏灯靠近](../../../../assets/docs/worlds/place-garage.webp)

[打开项目](https://velxio.dev/example/uno-garage-parking-sensor-3d)。
Arduino Uno、一个 HC-SR04、三个 LED、一个蜂鸣器。

后墙上的 HC-SR04 测量汽车有多远。灯从绿色变为黄色再变为红色，随着汽车靠近，蜂鸣器鸣叫得更快。

- **场景中：** 用方向键、两个踏板或拖动来把车开进去，并停在线上。**Follow the light** 会替你驾驶。
- **要修改：** `SLOW_DOWN` 和 `STOP`，即黄灯和红灯的距离，以及蜂鸣器的鸣叫速度。

### 路灯

![傍晚，三盏路灯亮着，有人从房屋旁走过](../../../../assets/docs/worlds/place-lamps.webp)

[打开项目](https://velxio.dev/example/uno-street-lamps-3d)。
Arduino Uno、一个光传感器、一个 PIR 传感器、三个 LED。

白天路灯关闭，夜晚亮一盏，有人经过时三盏全亮。这是一个很好的入门项目：sketch 很短，而 World 展示了它为什么重要，因为在黑暗中人们会被人行道上的箱子绊倒。

- **场景中：** 将太阳从正午移动到夜晚，并发送一个人去散步。
- **要修改：** `DARK` 和 `BRIGHT`。光线越少，传感器给出的数值越高。

## 房屋与庭院

### 智能房间

![一间客厅，里面有灯、百叶窗、风扇和墙上的屏幕](../../../../assets/docs/worlds/place-room.webp)

[打开项目](https://velxio.dev/example/esp32-smart-room-3d)。
ESP32、一个 PIR 传感器、一个光传感器、一个 DHT22、两个 LED、一个舵机、一个由晶体管驱动的风扇、一个 OLED。

只有当光线暗且有人在时，灯才会亮；只有当天气热且有人在时，风扇才会转。阳光强烈时百叶窗会关闭，空房间中也是如此。一个计量表会将其能耗与所有设备一直开着的房间进行比较。

- **场景中：** 让一个人走进走出、移动太阳、打开加热器，或让这个人睡觉：PIR 看到的是移动，而不是人。
- **要修改：** `EMPTY_AFTER`，即没有移动直到灯熄灭的时间；以及 `DARK` 和 `NOT_DARK`，即灯的两个光线界限。

### 教室风扇

![一间教室，里面有学生、墙上的风扇和温度计](../../../../assets/docs/worlds/place-fan.webp)

[打开项目](https://velxio.dev/example/uno-temperature-fan-3d)。
Arduino Uno、一个 DHT22、一个电位器、一个由 MOSFET 驱动的风扇、一个带 I2C 的 LCD 16x2、一个 LED。

旋钮设定你想要的温度。教室越热，窗户上的风扇转得越快；接近目标温度时，它会停止。

- **场景中：** 开始和结束上课、让阳光照进来，或改变室外的温度。风扇不会制造冷气：在炎热的日子里，它会把热量带进来。
- **要修改：** 在画布上转动旋钮，或修改 `START` 和 `FULL`，即比目标温度高多少度时启动风扇并让它达到全速。

### 带燃气和火灾报警器的厨房

![一间厨房，里面有燃气瓶、阀门、炉灶、风扇和报警器](../../../../assets/docs/worlds/place-kitchen.webp)

[打开项目](https://velxio.dev/example/uno-gas-fire-kitchen-3d)。
Arduino Uno、一个气体传感器、一个火焰传感器、一个舵机、一个由 MOSFET 驱动的风扇、一个蜂鸣器、两个 LED。

检测到燃气时，舵机关闭阀门，风扇净化空气，蜂鸣器鸣响。只有当空气已经清洁一段时间后，燃气才会重新供应。

- **场景中：** 在没有火焰的情况下放出燃气、点燃炉灶，或点燃一块布，并比较两个传感器的读数。
- **要修改：** `GAS_ALARM` 和 `FIRE_ALARM`，并看看当它们离正常值太近时会发生什么。

这是关于传感器的一课。真实的燃气需要经过认证的探测器。

### 夜间报警器

![夜晚的一栋房屋，一个小偷从窗户爬出，以及报警器的红灯](../../../../assets/docs/worlds/place-alarm.webp)

[打开项目](https://velxio.dev/example/esp32-night-alarm-3d)。
ESP32、一个 PIR 传感器、一个 HC-SR04、一个按钮、一个蜂鸣器、两个 LED。

按钮会布防报警器，并给出五秒钟离开。随后 HC-SR04 监视前门，PIR 监视客厅。

- **场景中：** 发送一个小偷从门或窗户进入，或让主人回家，主人有五秒钟按下按钮。
- **要修改：** `EXIT_TIME` 和 `ENTRY_TIME`。

### 带键盘的门锁

![访客在门旁的键盘上输入密码](../../../../assets/docs/worlds/place-door.webp)

[打开项目](https://velxio.dev/example/uno-keypad-door-lock-3d)。
Arduino Uno、一个 4x4 键盘、一个带 I2C 的 LCD 16x2、一个舵机、两个 LED、一个蜂鸣器。

输入正确的四位数字后，门闩会缩回五秒钟。三次错误密码后，锁会在一段时间内拒绝开锁。

- **场景中：** 点击墙上的按键，或在键盘上输入，然后推门。一个陌生人会尝试人们最常用的密码。
- **要修改：** `CODE`、门闩保持缩回的时间，以及三次错误密码的后果。场景中的朋友会一直输入旧密码，直到你也修改 `world/main.js` 中的 `FRIEND_CODE`。

### 智能垃圾桶

![有人带着垃圾走来时，垃圾桶盖打开](../../../../assets/docs/worlds/place-bin.webp)

[打开项目](https://velxio.dev/example/uno-smart-bin-3d)。
Arduino Uno、两个 HC-SR04、一个舵机、一个按钮、一个蜂鸣器、两个 LED。

前面的一个 HC-SR04 检测谁来了，舵机便掀起盖子。另一个位于盖子下方的 HC-SR04 测量垃圾有多高。垃圾桶满时，盖子保持关闭。

- **场景中：** 发送带着垃圾的人。当盖子不打开时，他们会把垃圾丢在地上，直到有人清空垃圾桶。
- **要修改：** `SOMEBODY`，即打开盖子的距离，以及 `BIN_FULL`。

### 雷达

![传感器扫过场地，屏幕绘制出它发现的东西](../../../../assets/docs/worlds/place-radar.webp)

[打开项目](https://velxio.dev/example/esp32-radar-3d)。
ESP32、一个装在舵机上的 HC-SR04、一个 OLED、一个 LED、一个蜂鸣器。

舵机带动 HC-SR04 左右转动，OLED 绘制出它发现的东西。距离小于一米时，LED 和蜂鸣器发出警报。

- **场景中：** 把箱子、鸭子和飞机拖到场地上的不同位置，或让一只猫悄悄靠近鱼。雷达只知道其波束扫过的东西。
- **要修改：** `TOO_NEAR`、步长大小（`STEP`），以及舵机每一步获得的时间（`SETTLE`）。

## 水与植物

### 温室

![温室，里面有植物、水泵、蓄水桶和屏幕](../../../../assets/docs/worlds/place-farm.webp)

[打开项目](https://velxio.dev/example/esp32-smart-farm-3d)。
ESP32、一个土壤湿度传感器、一个 DHT22、一个由晶体管驱动的水泵、一个舵机、一个 OLED、一个 LED。

土壤干燥时，水泵给苗床浇水；空气炎热时，舵机打开屋顶。

- **场景中：** 将太阳移到炎热的正午、让雨水穿过打开的屋顶落下，或手动浇水。缺水的植物会枯萎干死，而被水淹没的苗床会把它们淹死。
- **要修改：** `START_WATER` 和 `STOP_WATER`。把它们调近，观察水泵启动的频率。

### 水箱

![塔上的水箱、井边的水泵，以及带三盏灯的配电板](../../../../assets/docs/worlds/place-tank.webp)

[打开项目](https://velxio.dev/example/esp32-water-tank-3d)。
ESP32、一个 HC-SR04、一个由晶体管驱动的水泵、三个 LED、一个按钮、一个蜂鸣器。

HC-SR04 向下测量水面，程序在两个限值之间给水箱注水。当水泵运转而水位没有上升时，它会停止、鸣响蜂鸣器并等待按钮。

- **场景中：** 打开花园里的水龙头，或把井抽干。
- **要修改：** `START_FILL` 和 `STOP_FILL`，以及水泵必须在这段时间内让水位上升（`MUST_RISE_IN`）。

## 场所是如何编写的

每个项目的 World 都是一个文件夹。`world.html` 很短，其余内容都在 `world/` 中，每个东西对应一个小文件：

| 文件 | 其中内容 |
| --- | --- |
| `sketch.ino` | 固件。它对场景一无所知 |
| `world.html` | 页面：加载 `world/main.js` 的几行代码 |
| `world/main.js` | 部件的名称、场景、场景按钮，以及每个步骤中发生的事情 |
| `world/circuit.js` | 电路中的部件，按它们在画布上的名称区分 |
| `world/stage.js` | 相机、灯光和地面 |
| `world/panel.js` | 场景上方的按钮和数值 |
| 其他文件 | 每个文件对应一个东西：`barrier.js`、`car.js`、`lamp.js`、`water.js`、`person.js` |

`main.js` 顶部是部件的名称，与画布上的名称相同：

```js
const SONAR_GATE = 'sonarGate';
const SERVO = 'barrier';
const LED_FREE = 'ledFree', LED_FULL = 'ledFull';
```

如果你把场景应用到自己的电路上，而其中部件的名称不同，请在那里修改这些名称。当某个部件缺失时，场景面板会指出是哪一个。

关于 World 如何与电路通信，请参阅
[编写你自己的 World](/docs/zh-cn/worlds/write-your-own/)。

## 让 Velxio AI 生成一个

在 [**Auto**](/docs/zh-cn/ai/agent-mode/) 中，说出你的需求，例如 *一个带道闸的停车场和一个 Arduino Uno*。Velxio AI 会从已完成的项目开始：它会带来电路及其程序，并告诉你已经有一个适用于它的 World。

World 会在你需要时出现。在请求中说 *in 3D*，或稍后说 *add the 3D World*，场景就会被添加到画布上的电路中，而电路保持不变。

你也可以要求修改场景：说出你想看到的内容，它就会编辑包含该内容的那个文件。
