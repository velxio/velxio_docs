---
title: 使用 velxio/bench 构建场景
description: 将你的电路放在 3D 桌面上，包含真实的开发板、元件和导线，并让你自己的东西随它一起动起来。一次导入，无需复制。
sidebar:
  order: 4.5
---

`velxio/bench` 是图库中[日常项目](/docs/zh-cn/worlds/places/)所使用的库。它把你画布上的电路放到一张桌子上：开发板、面包板、元件和导线，都按其真实尺寸呈现，每一个都在做电路所做的事。它还有场景的其余部分：相机和灯光、带按钮的面板、能测量其前方物体的传感器，以及元件、汽车和人物的[模型](#the-models)。

你按名称导入它，只编写属于你的部分。Velxio 会把该库放入页面：无需安装，也无需向项目中复制任何内容。

```js
import { createStage, createBench } from 'velxio/bench';
```

本页将构建一个小闸门。一辆汽车驶来，HC-SR04 检测到它，舵机抬起栏杆。这需要写一些 JavaScript。若要让助手来编写，请参阅[让 Velxio AI 为你编写](/docs/zh-cn/worlds/places/#ask-velxio-ai-for-one)。

![一辆蓝色模型汽车停在距离传感器前方，一根由舵机抬起的木杆，旁边是 Arduino 和面包板](../../../../assets/docs/worlds/bench-gate.webp)

## 电路

一块 Arduino Uno、一个信号接在引脚 9 的舵机，以及一个 TRIG 接引脚 2、ECHO 接引脚 3 的 HC-SR04。两者都接 5V 和 GND。草图对场景一无所知：

```cpp title="sketch.ino"
#include <Servo.h>

const int TRIG = 2, ECHO = 3;
Servo gate;

float distanceCm() {
  digitalWrite(TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG, LOW);
  return pulseIn(ECHO, HIGH, 30000) / 58.0;   // 0: no echo
}

void setup() {
  pinMode(TRIG, OUTPUT);
  pinMode(ECHO, INPUT);
  gate.attach(9);
  gate.write(0);
}

void loop() {
  float cm = distanceCm();
  gate.write(cm > 0 && cm < 5 ? 90 : 0);
  delay(200);
}
```

## 页面

在开发板的文件列表中，通过 **New file**（新建文件）创建 `world.html`。它只是框架，保持这样即可。该库在 `scene` 中绘制，并在 `tags` 中写入其小标签，因此请保留这两个元素。

```html title="world.html"
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Gate</title>
<style>
  html, body {
    margin: 0; height: 100%; overflow: hidden;
    color: #e6edf3; background: #1b1f26;
    font: 12px/1.5 system-ui, sans-serif;
  }
  body.light { color: #1f2328; background: #ccd4dc; }
  #scene, #tags { position: absolute; inset: 0; overflow: hidden; }
  #scene { width: 100%; height: 100%; }
  #tags { pointer-events: none; }
</style>
</head>
<body>
<canvas id="scene"></canvas>
<div id="tags"></div>
<script type="module" src="world/main.js"></script>
</body>
</html>
```

## 桌上的电路

场景位于文件夹 `world/` 中。创建一个名为 `world/main.js` 的文件：

```js title="world/main.js"
import {
  createBase, createBench, createByHand, createPanel, createReadout,
  createStage,
} from 'velxio/bench';

const Y = 6;           // the top of the base: everything stands on it
const ROAD = 40;       // the middle of the road
// The room for your scene: x from 0 to 240, z from -70 to 70.
const WIDE = 240, DEEP = 140;

// The tallest thing is the bar when it is up.
const stage = createStage({ height: 100 });
const panel = createPanel('Gate');

const bench = await createBench(stage, {
  y: Y,
  // The board and the breadboard stand on the left of x = 0,
  right: 0,
  // and these two in the scene. The servo lies on its side.
  places: {
    sonar: { x: 116, z: -25, kind: 'hc-sr04' },
    gate: { x: 170, y: 16, z: 0, roll: 90, kind: 'servo' },
  },
  // No wire lies on the road.
  keepOff: [[0, WIDE, ROAD - 22, ROAD + 22]],
});
createBase(stage, bench, {
  y: Y, width: WIDE, depth: DEEP,
  draw(c) {
    c.fillStyle = '#5b626b';
    c.fillRect(0, ROAD - 22, WIDE, 44);
  },
});

// A slider for each sensor, and a line for what the program drives.
createByHand(stage, bench, panel);
createReadout(panel);
```

按下 **3D**，然后按下 **Run**（运行）：你的电路就出现在桌上。将滑块 **Distance**（距离）移到 5 cm 以下，舵机就会转动，无论是在桌上还是在画布上。你没有放置任何开发板或导线：`createBench` 从画布读取电路，当你在画布上修改它时，桌面也会随之变化。

- **一切单位均为毫米**：`x` 向右，`z` 朝向你，`y` 向上。
- **`places` 说明某个元件站在哪里。** 省略它，该元件就与其他元件放在一起：能插入的会放在面包板上，不能插入的则放在旁边。
- **`turn` 使元件在桌面上转动，单位为度**，而 `tip` 和 `roll` 使其平放。这里的舵机侧躺着，使其摆臂上下运动。此时 `y` 表示其中心的高度：即其宽度的一半，它搁在底座上。仅用 `y` 时，元件被搁到该高度，朝向与在桌上时一致：对于搁架上的传感器，就是搁架顶部。
- **当某一类元件只有一个时，名称由你决定。** 使用 `kind: 'servo'` 时，画布上唯一的舵机就占据该位置。当有两个时，请按各自元件的 id 来命名每个位置。下面这行代码会把 id 写入浏览器的控制台：

  ```js
  for (const p of velxio.parts) console.log(p.id, p.type);
  ```

## 第一个会动的东西

挂在舵机摆臂（horn）上的东西会随之转动。请把每样东西放在各自的文件中，这样每个文件都能保持简短。这个文件是 `world/gate.js`：

```js title="world/gate.js"
import { slab, STUFF } from 'velxio/bench';

export function hangBar(servo) {
  // 64 mm long, 3 thick and 6 high, along the horn.
  const bar = slab(64, 3, 6, STUFF.wood);
  bar.position.set(36, 4, 0);
  servo.node('horn').add(bar);
}
```

下面这些行放在 `world/main.js` 的末尾。`import` 可以出现在文件中的任意位置：

```js title="world/main.js, at the end"
import { hangBar } from './gate.js';

const gate = bench.part('gate');
hangBar(gate);
```

栏杆在 0 度时横跨道路，在 90 度时竖起。

## 能看见它的传感器

现在给 HC-SR04 一些能看见的东西。汽车驶向闸门并在那里等待。

```js title="world/car.js"
import { part } from 'velxio/bench';

const FAST = 90;       // millimetres a second

export async function createCar({ from, stop, to, z, y }) {
  const model = await part('model-car-hatch', { x: from, y, z });
  model.paint('paint', '#1f5fae');
  return {
    model,
    back() { model.position.x = from; },
    drive(dt, open) {
      const before = model.position.x, x = before + FAST * dt;
      // It waits when the gate is shut.
      if (before <= stop && x > stop && !open) return;
      model.position.x = x < to ? x : from;
    },
  };
}
```

```js title="world/main.js, at the end"
import { everyStep, onStart, sonar } from 'velxio/bench';
import { createCar } from './car.js';

const car = await createCar({
  from: 34, stop: 95, to: 206, z: ROAD, y: Y,
});
stage.add(car.model);
const eye = sonar(stage, bench, 'sonar');

everyStep((dt) => {
  // The circuit opens the gate, and the car passes.
  car.drive(dt, gate.angle() > 80);
  // The car is what the sensor measures.
  eye.measure([car.model]);
  stage.redraw();
});
onStart(car.back);
```

滑块会自动从面板上消失：现在由场景来说明距离是多少。

`everyStep` 按开发板的时钟以短步长运行，与程序同步。因此，场景和草图共享同一时间，即使在慢速计算机上也是如此。

打开闸门的是电路，而不是场景。在画布上拔掉 TRIG 的导线：草图什么也听不到，栏杆保持放下，汽车就一直等待。

## 该库提供的内容

| 名称 | 用途 |
| --- | --- |
| `createStage({ height, look, turnMost })` | 灯光、相机和绘制。`height` 是场景中最高的物体。在较高的窗口中，相机会更多地从左侧观察；`turnMost: 0` 使其保持在正前方 |
| `createBench(stage, { y, right, places, keepOff })` | 画布上的电路在桌上的呈现。`right` 是电子部分结束的位置，`keepOff` 是一个 `[x0, x1, z0, z1]` 列表，其中不得有导线经过 |
| `createBase(stage, bench, { y, width, depth, notes, draw })` | 位于所有东西下方的印刷板，会随电路扩展。`notes` 是名称：`{ x, z, text, small }`。`draw` 以毫米为单位在其上绘制 |
| `createPrint({ width, depth, high, notes, draw })` | 固定尺寸的印刷板，中心为 0, 0。图库中的项目就站在这样一块板上 |
| `createPanel(title)` | 写在场景上方的文字：数值、按钮、滑块和一条注释 |
| `createByHand(stage, bench, panel, { except })` | 为场景未提供数据的每个传感器提供一个滑块，并为 PIR 传感器或读卡器提供一个按钮 |
| `createReadout(panel, { except })` | 为程序驱动的对象提供一行显示：LED、舵机、电机、蜂鸣器、继电器 |
| `everyStep(fn)`, `onStart(fn)`, `onPower(fn)` | 开发板时钟的一步；程序从头开始；Run 和 Stop |
| `circuit` | 按名称访问的元件：舵机的 `angle`、LED 的 `lit`、电机的 `drive`、蜂鸣器的 `sounds`、旋钮的 `turned`、按钮的 `press` 和 `release`，以及用于设置任意传感器的 `tell` |
| `sonar(stage, bench, name)` | HC-SR04 所听到的内容：`measure(things)` 用于检测所有可能位于其前方的物体，或在已知距离时使用 `hears(mm)` |
| `sense(stage, bench, kind, name)` | 其他传感器的值：`feels(value)`。`kind` 为 `light`、`climate`、`soil`、`gas`、`ppm`、`flame`、`water` 或 `tilt` |
| `motion(stage, bench, name, { reach })` | PIR 传感器，用于观察其元件朝向的位置：每一步调用 `sees(moving, dt)`，`covers(x, z)` 用于判断其前方的东西 |
| `part(name, { x, y, z, turn, tip, roll })` | 一个[模型](#the-models) |
| `slab`, `rod`, `sheet`, `outline`, `crate`, `block` | 一个方块、一根圆棒、按形状裁剪的板、该形状、由板拼成的盒子、一个纯暗色块 |
| `STUFF` | 物品的材质：`wood`、`card`、`white`、`black`、`steel`、`brass`、`copper`、`clear` |
| `createRoute(points, radius)` | 一条带圆角的路径，若未指定则为 30 mm：`place(thing, distance, long)` 将一个 `long` 毫米长（40）的东西放在其上 |

- **`stage`** 拥有 `add`、`remove` 和 `redraw`，`onClick(thing, fn)`，`onDrag(thing, { move })`，用于在物体上方显示文字的 `tag(x, y, z)`，用于相机的 `fly({ at, look })`，以及 `daylight(level)`，从 1（白天）到 0（夜晚）。
- **`panel`** 拥有 `value(name)`（返回一个用于改变该值的函数）、`button(label, key, fn)`、`slider(label, { from, to, value }, fn)` 和 `say(text, seconds)`。
- **`bench.part(name)`** 拥有 `angle()` 和 `speed()`、用于挂载东西的 `node(name)`、用于移动元件的 `foot`，以及 `paint(material, color)`。
- **面板可以用你的语言显示**，通过 `words`，即 `createPanel` 的最后一个参数：`createPanel('Puerta', { words: { Distance: 'Distancia', quiet: 'en silencio' } })`。`createByHand` 的滑块、`createReadout` 的各行以及传感器上方的标签也会使用它们。

场景是用 [three.js](https://threejs.org) 制作的，你的场景也可以。在使用了该库的 World 中，`import * as THREE from 'three'` 可直接使用。

## 模型

每个模型都是一个真实元件，按其真实尺寸呈现：`x` 乘 `y` 乘 `z`。`part('servo-sg90')` 会再给你一个这样的模型。对于你电路中的元件，你无需调用任何东西：`createBench` 会为每个元件选用正确的模型。

| 模型 | 所属电路元件及其供 `node()` 使用的部件 | 尺寸（毫米） |
| --- | --- | --- |
| `arduino-uno` | Arduino Uno | 73x13x53 |
| `esp32-devkit-v1` | ESP32 DevKit V1 | 53x7x28 |
| `breadboard-400` | 面包板 | 83x9x55 |
| `servo-sg90` | 舵机：`horn` | 32x33x12 |
| `motor-130` | 直流电机：`shaft` | 38x17x20 |
| `mini-pump` | 在其位置使用 `model: 'mini-pump'` 的直流电机：`shaft` | 64x33x24 |
| `led-5mm` | LED：`lens` | 6x14x6 |
| `buzzer` | 蜂鸣器 | 12x11x12 |
| `lcd1602-i2c` | 带 I2C 的 16x2 LCD：`glass` | 82x17x36 |
| `oled-ssd1306` | 4 引脚 OLED SSD1306：`glass` | 27x5x37 |
| `hc-sr04` | HC-SR04 距离传感器 | 45x15x29 |
| `pir-hc-sr501` | PIR 运动传感器 | 32x24x32 |
| `dht22` | DHT22 | 15x27x8 |
| `ldr-module` | 光敏传感器模块 | 39x8x15 |
| `gas-mq2` | 气体传感器（MQ-2） | 37x23x20 |
| `flame-module` | 火焰传感器 | 48x7x15 |
| `soil-moisture-grove` | 土壤湿度传感器（Grove） | 24x7x60 |
| `push-button-12mm` | 按钮：`cap` | 13x13x13 |
| `potentiometer` | 电位器：`knob` | 17x21x25 |
| `keypad-4x4` | 4x4 薄膜键盘：`key_1` 至 `key_9`、`key_0`、`key_A` 至 `key_D`、`key_star`、`key_hash` | 69x4x161 |
| `resistor` | 电阻，带有表示其阻值的色环 | 11x3x2 |
| `diode-1n4007` | 二极管 | 11x3x3 |
| `transistor-to92` | 晶体管 | 6x10x4 |
| `mosfet-to220` | MOSFET | 10x21x5 |

HC-SR04 和两个屏幕在 `part()` 给出时是仰面平放的。在你电路的桌上，它们是立着的。没有模型的开发板或元件会显示为带有其名称的普通方块，其余部分照常进行。

以下是用于场景的：

| 模型 | 说明及其可供 `paint()` 使用的颜色 | 尺寸（毫米） |
| --- | --- | --- |
| `model-car-hatch` | 一辆小型模型汽车：`paint`、`window` | 67x23x31 |
| `model-car-sedan` | 一辆轿车模型汽车：`paint`、`window` | 69x22x31 |
| `model-car-van` | 一辆厢式货车模型：`paint`、`window` | 68x31x32 |
| `model-person-standing` | 站立的形象：`matte` | 21x71x17 |
| `model-person-walking` | 行走的形象：`matte` | 18x69x38 |
| `model-person-sitting` | 坐着的形象：`matte` | 24x57x31 |
| `model-person-reaching` | 伸手的形象：`matte` | 20x72x36 |
| `model-child-walking` | 行走的儿童：`matte` | 15x49x27 |
| `fan-blade-75` | 风扇叶片，用于电机的 `shaft`：`plastic` | 14x75x75 |
| `desk-robot` | 一个桌面机器人，内含 ESP32 和一块屏幕：`plastic`、`parts` | 58x117x69 |

## 从这里继续

- **看看完成的场景。**[日常项目](/docs/zh-cn/worlds/places/)就是这样编写的，每样东西一个简短的文件。打开一个项目，先读它的 `world/main.js`。
- **把东西带过来。**项目中的栏杆、水泵或人物就是其文件夹中的一个文件。把它复制到你自己的 `world/` 中即可。
- **较旧的项目**可能在 `world/bench/` 中有一份库的副本。它仍可继续工作，你无需修改它。

一个 World 的文件夹中最多可以有 40 个文件：请参阅[由多个文件组成的 World](/docs/zh-cn/worlds/write-your-own/#a-world-in-several-files)。
