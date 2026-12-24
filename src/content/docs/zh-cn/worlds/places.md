---
title: 日常项目
description: 已完成的项目，包含电路、其固件以及由电路驱动的 3D 原型。打开一个项目，按下 Run，并将其改成你自己的。
sidebar:
  order: 1.5
---

这些是人们最常构建的项目，每个都已完成：电路、固件，以及一个 [World](/docs/zh-cn/worlds/overview/)，其中的原型放在桌面上。其中的电路板、面包板、传感器和导线都来自电路，并按真实尺寸呈现。超声波传感器测量在道闸前等待的汽车，而道闸升起是因为舵机转动了。在画布上剪断一根导线，它在桌面上也会停止工作。

打开一个项目，按下 **Run**（运行）并使用场景中的按钮。**Electronics**（电子）会带你靠近电路板。保存项目后，它就属于你了，可以随意修改。

## 街道与汽车

### 带道闸的停车场

![一辆红色汽车在停车场道闸前等待，旁边是 Arduino、面包板和 LCD](../../../../assets/docs/worlds/place-parking.webp)

[打开项目](https://velxio.dev/example/uno-smart-parking-3d)。
Arduino Uno、四个 HC-SR04、一个舵机、一个带 I2C 的 LCD 16x2、两个 LED。

一个 HC-SR04 观察入口处的汽车，另外三个监视车位。只有在有空车位时道闸才会升起，并且会等到汽车通过后才落下。LCD 会显示还剩多少个车位。

- **场景内：** 发送汽车，点击已停放的汽车让它离开，或开始高峰时段。**Sensors**（传感器）显示或隐藏每个 HC-SR04 看到的内容。
- **要修改：** 汽车被视为等待（`CAR_WAITING`）和已停放（`SPACE_TAKEN`）的距离。

### 带过街按钮的红绿灯

![斑马线处的两盏红绿灯，一辆蓝色模型车在等待，两个人形正在过街，旁边是 Arduino](../../../../assets/docs/worlds/place-crossing.webp)

[打开项目](https://velxio.dev/example/uno-traffic-light-crossing-3d)。
Arduino Uno、五个 LED、一个按钮、一个 HC-SR04。

汽车一直享有绿灯，直到有人按下按钮。随后程序会等待一个附近没有汽车的间隙，最长不超过十二秒，然后让汽车停下并让行人过街。

- **场景内：** 发送行人和汽车，自己按下按钮，或发送一个不看红绿灯的匆忙行人。
- **要修改：** `CAR_NEAR`，汽车要多近才算数，以及 `LONGEST_WAIT`，人们按下按钮后等待的最长时间。

### 车库停车传感器

![一辆蓝色模型车倒进胶合板车库，车库后墙上有距离传感器和三盏 LED](../../../../assets/docs/worlds/place-garage.webp)

[打开项目](https://velxio.dev/example/uno-garage-parking-sensor-3d)。
Arduino Uno、一个 HC-SR04、三个 LED、一个蜂鸣器。

后墙上的 HC-SR04 测量汽车的距离。灯光从绿色变为黄色再变为红色，汽车越近，蜂鸣器鸣叫得越快。

- **场景内：** 用方向键、两个踏板或拖动来把车开进去，并停在线内。**Follow the light**（跟随灯光）会替你驾驶。
- **要修改：** `SLOW_DOWN` 和 `STOP`，黄灯和红灯对应的距离，以及 `BEEP_FAST` 和 `BEEP_SLOW`，蜂鸣器鸣叫的频率。

### 路灯

![黄昏时的纸板房屋和三盏路灯，中间一盏亮着，照着人行道上的一个人影，旁边是 Arduino](../../../../assets/docs/worlds/place-lamps.webp)

[打开项目](https://velxio.dev/example/uno-street-lamps-3d)。
Arduino Uno、三个 LED、一个光传感器、一个 PIR 传感器。

白天三盏灯都熄灭。天黑后中间一盏会亮起，有人经过时三盏灯都会亮几秒钟。

- **场景内：** 把太阳从正午移到夜晚，并发送一个人去散步。没有路灯时，他们会被人行道上的箱子绊倒。仪表会将能耗与从不熄灭的路灯进行比较。
- **要修改：** `DARK` 和 `BRIGHT`，光照的两个阈值，以及 `STAY_ON`，最后一次检测到动作后灯还亮多久。

## 房屋

### 智能房间

![一个客厅模型，里面有亮着的灯、由舵机控制的百叶窗和墙上的风扇，旁边是 ESP32 及其 OLED](../../../../assets/docs/worlds/place-room.webp)

[打开项目](https://velxio.dev/example/esp32-smart-room-3d)。
ESP32、一个 PIR 传感器、一个光传感器、一个 DHT22、两个 LED、一个舵机、一个由晶体管控制的风扇、一个 OLED。

只有在天黑且有人在时灯才会亮，只有在炎热且有人在时风扇才会转。阳光强烈时百叶窗会关闭，即使房间空着也一样。仪表会将能耗与所有设备一直开着的房间进行比较。

- **场景内：** 让一个人走进走出，移动太阳，打开加热器，或让人睡觉：PIR 看到的是动作，而不是人。
- **要修改：** `EMPTY_AFTER`，没有动作后到灯熄灭的时间，以及 `DARK` 和 `NOT_DARK`，灯的光照两个阈值。

### 带恒温器的风扇

![一个透明箱子，里面有两个灯泡、一个温度计和一个风扇，旁边是 Arduino、一个旋钮和一个 LCD](../../../../assets/docs/worlds/place-fan.webp)

[打开项目](https://velxio.dev/example/uno-temperature-fan-3d)。
Arduino Uno、一个 DHT22、一个电位器、一个由 MOSFET 控制的风扇、一个带 I2C 的 LCD 16x2、一个 LED。

两个灯泡加热透明箱子中的空气，旋钮设定你想要的箱内温度。箱子越热，风扇向外吹风的速度越快；接近目标温度时，风扇会停转。

- **场景内：** 用鼠标转动旋钮，开关每个灯泡，或改变室外温度。风扇不会制造冷气：在炎热的日子里，它会把热量带进来。
- **要修改：** `START` 和 `FULL`，分别表示高出目标温度多少度时启动风扇以及达到全速。

### 燃气与火灾报警

![一个燃气瓶、一根带由舵机转动的阀门的铜管、一个燃烧器和一个排风扇，旁边是 Arduino](../../../../assets/docs/worlds/place-kitchen.webp)

[打开项目](https://velxio.dev/example/uno-gas-fire-kitchen-3d)。
Arduino Uno、一个气体传感器、一个火焰传感器、一个舵机、一个由 MOSFET 控制的风扇、一个蜂鸣器、两个 LED。

有燃气时，舵机关闭阀门，风扇净化空气，蜂鸣器响起。只有当空气已经清洁一段时间后，燃气才会恢复。

- **场景内：** 不点火放燃气，点燃炉灶，或点燃一块布，并比较两个传感器的读数。
- **要修改：** `GAS_ALARM` 和 `FIRE_ALARM`，并看看当它们太接近正常值时会发生什么。

这是关于传感器的一课。真实燃气需要经过认证的探测器。

### 带键盘的门锁

![一个木箱，窗口后面有一只怀表，一个舵机扣住门闩，旁边是键盘和 LCD](../../../../assets/docs/worlds/place-door.webp)

[打开项目](https://velxio.dev/example/uno-keypad-door-lock-3d)。
Arduino Uno、一个 4x4 键盘、一个带 I2C 的 LCD 16x2、一个舵机、两个 LED、一个蜂鸣器。

正确的四位数字会让箱子的门闩缩回五秒钟。输入三次错误密码后，锁会暂时拒绝开锁。

- **场景内：** 点击按键并推门。密码写在黄色便条上。一个陌生人会尝试人们最常用的密码。
- **要修改：** `CODE`、`OPEN_TIME`，门闩缩回的时间，以及 `MOST_WRONG`，输入多少次错误密码后锁会拒绝。

### 夜间警报

![一个剖开的房屋模型，一个人影在门口、位于 HC-SR04 前方，上方有一盏亮着的红色 LED，旁边是 ESP32](../../../../assets/docs/worlds/place-alarm.webp)

[打开项目](https://velxio.dev/example/esp32-night-alarm-3d)。
ESP32、一个 PIR 传感器、一个 HC-SR04、一个按钮、两个 LED、一个蜂鸣器。

按钮会布防警报，并留出五秒钟离开。随后 HC-SR04 监视前门，PIR 传感器监视客厅。从门进来的人有五秒钟按下按钮，因为那可能是主人。在客厅里走动的人是从别的途径进来的，警报器会立刻响起。

- **场景内：** 让一个小偷从门或窗进来，并让主人回家。在主人外出时按下按钮，再发送一个小偷，看看菱形标记消失。
- **要修改：** `EXIT_TIME` 和 `ENTRY_TIME`，离开和按下按钮的时间，以及 `IN_THE_DOOR`，一个人要多近才算数。

### 智能垃圾桶

![一个纸篓，盖子被舵机抬起打开，一团纸正掉进去](../../../../assets/docs/worlds/place-bin.webp)

[打开项目](https://velxio.dev/example/uno-smart-bin-3d)。
Arduino Uno、两个 HC-SR04、一个舵机、一个按钮、一个蜂鸣器、两个 LED。

前面的一个 HC-SR04 看到有人靠近，舵机便抬起盖子。另一个位于盖子下方，测量纸张的高度。垃圾桶满时，盖子保持关闭。

- **场景内：** 用按钮扔纸，或自己把纸团拖到垃圾桶上方。盖子打不开时，纸团会留在桌上，直到你清空垃圾桶。
- **要修改：** `SOMEBODY`，打开盖子的距离，以及 `BIN_FULL`。

### 雷达

![一个距离传感器在舵机上转动，下方桌面上印有刻度，周围有一个杯子、一个罐子和一个盒子](../../../../assets/docs/worlds/place-radar.webp)

[打开项目](https://velxio.dev/example/esp32-radar-3d)。
ESP32、一个装在舵机上的 HC-SR04、一个 OLED、一个 LED、一个蜂鸣器。

舵机带动 HC-SR04 左右转动，OLED 绘制它发现的东西。距离小于 7 cm 时，LED 和蜂鸣器发出警报。

- **场景内：** 把杯子、盒子和罐子拖到纸上，并将其刻度与屏幕进行比较，或让玩具车悄悄靠近雷达。它只知道波束扫过的东西。
- **要修改：** `TOO_NEAR`，步进的大小（`STEP`），以及舵机每一步有多少时间（`SETTLE`）。

## 水与植物

### 温室

![一个种有番茄植株的温室模型，屋顶由舵机抬起，一个水泵放在水罐中，旁边是 ESP32](../../../../assets/docs/worlds/place-farm.webp)

[打开项目](https://velxio.dev/example/esp32-smart-farm-3d)。
ESP32、一个土壤湿度传感器、一个 DHT22、一个由晶体管控制的水泵、一个舵机、一个 OLED、一个 LED。

土壤干燥时水泵给苗床浇水，空气炎热时舵机打开屋顶。

- **场景内：** 把太阳移到炎热的正午，让雨从打开的屋顶落进来，或手动浇水。缺水的植物会枯萎干死，被水淹没的苗床会把它们淹死。
- **要修改：** `START_WATER` 和 `STOP_WATER`。把它们调得很接近，观察水泵启动的频率。

### 水箱

![一个透明水箱位于木箱上方，一根软管连接井里的水泵，还有三个 LED 分别表示满、良好和低](../../../../assets/docs/worlds/place-tank.webp)

[打开项目](https://velxio.dev/example/esp32-water-tank-3d)。
ESP32、一个 HC-SR04、一个由晶体管控制的水泵、三个 LED、一个按钮、一个蜂鸣器。

HC-SR04 向下监测水面，程序会在两个限值之间给水箱注水。当水泵启动而水位不上升时，它会停止水泵、响起蜂鸣器并等待按钮。

- **场景内：** 打开水龙头，或把井抽干。
- **要修改：** `START_FILL` 和 `STOP_FILL`，以及水泵必须在多长时间内让水位上升（`MUST_RISE_IN`）。

## 原型是如何编写的

每个项目的 World 都是一个文件夹。`world.html` 很短，其余内容都在 `world/` 中，每样东西一个小文件：

| 文件 | 内容 |
| --- | --- |
| `sketch.ino` | 固件。它对场景一无所知 |
| `world.html` | 页面：几行加载 `world/main.js` 的代码 |
| `world/main.js` | 各部件名称、每个部件的位置、按钮，以及每一步发生什么 |
| `world/circuit.js` | 电路根据画布上各部件的名称说出和听到什么 |
| `world/bench.js` | 将电路板、面包板、部件和电路中的导线摆放到桌面上 |
| `world/parts.js` | 真实部件的模型，按名称索引 |
| `world/print.js` | 所有东西下面的纸，上面印有名称 |
| `world/stage.js`, `world/panel.js` | 相机和灯光；以及场景上方的按钮和数字 |
| 其他文件 | 每个文件负责一件事：`sonar.js` 显示 HC-SR04 看到的内容，`tank.js` 是水箱，`car.js` 是汽车 |

你不需要手动放置导线。`main.js` 说明电路板、面包板和传感器位于哪里，`bench.js` 会从你的画布读取电路并把它们连接起来。改变电路，桌面也会随之改变。下面这段来自停车场项目：

```js
const bench = await createBench(stage, {
  y: 6,                                     // the top of the table
  places: {
    board: { x: -203, z: -10 },
    breadboard: { x: -106, z: -10 },
    lcd: { x: -160, z: -92 },
    sonarGate: { x: 34, z: 40, turn: -62 },
  },
});
```

`lcd` 和 `sonarGate` 是画布上各部件名称。所有尺寸都以毫米为单位，从桌子中心量起：`x` 向右，`z` 朝向你，`y` 向上。`turn` 的单位是度。没有单独位置的部件，如果能插在面包板上就放到面包板上，否则放在旁边。

如果你要把场景用于自己的电路，而部件名称不同，请在 `main.js` 顶部修改它们。当缺少某个部件时，场景面板会指出是哪一个。

World 如何与电路通信，请参阅[编写你自己的 World](/docs/zh-cn/worlds/write-your-own/)。

## 向 Velxio AI 索要一个

在 [**Auto**](/docs/zh-cn/ai/agent-mode/)（自动）中，说明你需要什么，例如*一个带道闸的停车场和一个 Arduino Uno*。Velxio AI 会从已完成的项目开始：它带来电路及其程序，并告诉你已经有一个对应的 World。

World 会在你需要时出现。在请求中说*用 3D*，或者之后说*添加 3D World*，场景就会被添加到画布上的电路中，而电路保持不变。

你也可以要求修改场景：说明你想看到什么，它就会编辑包含该内容的那一个文件。
