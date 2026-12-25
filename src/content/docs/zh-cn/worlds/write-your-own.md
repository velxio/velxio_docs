---
title: 编写你自己的 World
description: 让 AI 根据包含你整个项目的提示词编写一个 World，或使用 window.velxio API 自行编写 world.html。
sidebar:
  order: 4
---

`world.html` 是一个普通的 HTML 页面。[场景工具包](/docs/zh-cn/worlds/scene-editor/)无法绘制的任何内容（一台机器、一个房间、一个游戏、一个自定义机器人）都可以是你自己编写的页面，可以手写，也可以由 AI 编写。

对于桌面上的模型，如果需要包含真实开发板、元件和接线，你不必从空白页面开始：[velxio/bench](/docs/zh-cn/worlds/bench/) 会把它们放好。

## 借助 AI

在 3D 介绍界面或 World 栏中按 **Copy AI prompt**（复制 AI 提示词）。该提示词是一份完整的任务说明，根据你当时的项目生成：

- **你的项目，从画布读取**：每块开发板、每个元件（带有简短设置，例如 LED 的颜色）、以网络形式呈现的接线（哪些引脚相连，也包括通过面包板的连接），以及固件文件。
- **World 可以读写什么**，涵盖你已有的元件以及 World 支持的每种元件，让 AI 能告诉你应添加哪个元件以及如何接线。
- **规则**：页面在哪里运行、`window.velxio` API、基于模拟时间的物理计算，以及编写 World 的两种方式（工具包场景或自由页面）。
- **回答方式**：完整的 `world.html`、需要更改时的新固件，以及逐引脚说明的接线变更。

把它粘贴到 ChatGPT、Claude、Gemini 或其他任何聊天工具中，并在末尾用任意语言写下你想构建的内容。例如，画布上有一块 ESP32 和四个舵机时，可以写：“一个拿起红色方块并把它放进盒子里的机械臂”。然后打开 World，切换到 **HTML**，用回答替换全部内容，再按 **Run**。

## 页面在哪里运行

- 一个沙箱化 iframe，无法访问 Velxio 的 API、你的账户或你的 Cookie。`localStorage` 可能不可用。
- 脚本和样式只能从 `cdn.jsdelivr.net`、`cdnjs.cloudflare.com`、`unpkg.com` 和 `esm.sh` 加载，另外还可使用内联代码。three.js 来自 `https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js`。
- 你的脚本运行时，`window.velxio` 已经存在。它是与电路之间的唯一联系。

## velxio API

```js
const info = await velxio.ready();
// { boards: [{ id, kind }],
//   parts: [{ id, type, board, outputs: [...], inputs: [{ key, kind, min, max, unit }] }],
//   theme: 'dark' | 'light' }

velxio.onFrame((f) => {            // about 125 times per second
  // f.t        simulated seconds since the board booted (null while stopped)
  // f.dt       simulated seconds since the previous frame
  // f.running  true while the firmware runs
  // f.parts    { [id]: { drive, rpm } } for motors, { [id]: { angle } } for servos,
  //            { [id]: { on, brightness } } for LEDs, { [id]: { on, frequency } } for buzzers
});

velxio.set(partId, values);        // write a sensor: only the keys it lists, values clamped
velxio.press(partId);              // a pushbutton, down until you release it
velxio.release(partId);
velxio.set(keypadId, { key: '5' });  // a key of a membrane keypad, { key: null } to let it go
velxio.display(partId);            // the picture of a screen, as a <canvas> that stays up to date
velxio.on('reset', fn);            // the firmware restarted: put the world back at its start
velxio.on('theme', fn);            // Velxio switched between dark and light
velxio.on('visibility', fn);       // stop drawing while hidden, keep the physics on frames
velxio.telemetry({ ... });         // optional state to show in Velxio
console.log(...);                  // goes to the World log
```

## 编写行为正确的 World 的规则

1. **基于模拟时间的物理计算。** 累加 `f.dt`，并以固定步长推进（2 ms 很合适），将积压时间限制在 0.25 s。用 `requestAnimationFrame` 绘制，但绝不要按现实时间移动任何东西：模拟器可能比实时运行得更慢或更快。
2. **仅在 `f.running` 为 true 时移动**，并在 `reset` 时把所有内容恢复到起始状态。
3. **仅在传感器值发生变化时写入传感器**，距离传感器在模拟时间中最多每 30 ms 写入一次。从场景中进行测量：在巡线传感器下方采样地面，为距离传感器投射射线。
4. **将电机的驱动值映射为轮速**，加入少量惯性（约 80 ms 的一阶滞后）和较小的死区。差速机器人通过两侧的速度差转向。
5. **适应窗口。** 页面会随所在面板调整大小，而该面板通常又高又窄；请在小型叠加层中显示关键读数。

## 一个最小的自由 World

```html
<!doctype html>
<html>
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>html,body{margin:0;height:100%;overflow:hidden;background:#15171a;color:#ddd;font:12px system-ui}</style>
</head>
<body>
  <script type="module">
    import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js';
    const info = await velxio.ready();
    // build the scene from info.parts ...
    const STEP = 0.002;
    let acc = 0;
    velxio.onFrame((f) => {
      if (!f.running) return;
      acc = Math.min(acc + f.dt, 0.25);
      while (acc >= STEP) {
        // step the physics: read f.parts[id].drive or f.parts[id].angle
        acc -= STEP;
      }
      // velxio.set('<sensor id>', { ... }) when a reading changed
    });
    velxio.on('reset', () => { /* back to the start */ });
    // requestAnimationFrame loop: draw only
  </script>
</body>
</html>
```

[Romeo ESP32-S3 循线机器人](/docs/zh-cn/worlds/example-romeo-line-follower/) 是一个完整的自由 World：一个 three.js 场景，包含自己的机器人模型、贴在胶带环形赛道上的三个巡线传感器，以及一个能看到你放到赛道上的盒子的 URM09。

## 将 World 拆分到多个文件

上千行的页面很难理解，无论对你还是对需要修改它的 AI 都是如此。World 的 JavaScript 可以作为 ES 模块放在 `world.html` 旁边的 `world/` 文件夹中：

```
sketch.ino
world.html          the frame: styles, and one line that starts the scene
world/main.js       what is in the scene and what each part of the circuit does
world/cars.js       how the cars behave
world/barrier.js    the barrier and its servo
```

`world.html` 用一个标签启动它，各文件通过相对名称互相导入：

```html
<script type="module" src="world/main.js"></script>
```

```js
// world/main.js
import * as THREE from 'three';          // from the import map of world.html
import { barrier } from './barrier.js';
```

- 要添加文件，请使用开发板文件列表中的 **New file**（新建文件），并在命名时包含其文件夹：`world/cars.js`。
- 仅支持 `.js` 和 `.mjs` 文件，最多 40 个，每个 128 KB，总计 512 KB。样式放在 `world.html` 中。
- 它们在浏览器中运行。开发板不会看到它们，它们也不计入开发板的闪存占用。

图库中的[地点](/docs/zh-cn/worlds/places/)都是这样编写的：打开一个，按 **Run**，然后修改它。它们使用的库有独立页面：[使用 velxio/bench 构建场景](/docs/zh-cn/worlds/bench/)。导入该库的 World 不需要 import map：`three` 和 `three/addons/` 已自动提供。
