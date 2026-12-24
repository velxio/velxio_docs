---
title: 编写你自己的 World
description: 让 AI 根据包含你整个项目的提示词编写一个 World，或使用 window.velxio API 自己编写 world.html。
sidebar:
  order: 4
---

`world.html` 是一个普通的 HTML 页面。任何[场景套件](/docs/zh-cn/worlds/scene-editor/)无法绘制的内容（机器、房间、游戏、自定义机器人），都可以成为你自己编写的页面，由你手动编写或由 AI 编写。

## 借助 AI

在 3D 介绍或 World 栏中，按 **Copy AI prompt**（复制 AI 提示词）。该提示词是一份完整的简报，根据你当时的项目生成：

- **你的项目，从画布读取**：每块开发板、每个部件（附带简要设置，例如 LED 的颜色）、以网络形式表示的接线（哪些引脚相连，也包括通过面包板的连接），以及固件文件。
- **World 可以读取和写入的内容**，既针对你已有的部件，也针对 World 支持的每一个部件，因此 AI 可以告诉你应添加哪个部件以及如何接线。
- **规则**：页面在哪里运行、`window.velxio` API、基于模拟时间的物理，以及编写 World 的两种方式（套件场景或自由页面）。
- **如何作答**：完整的 `world.html`、需要更改时的新固件，以及逐引脚的接线变更。

将它粘贴到 ChatGPT、Claude、Gemini 或任何其他聊天中，并在末尾用任意语言写下你想构建的内容。例如，当画布上有一个 ESP32 和四个舵机时：“一个抓起红色方块并将其放入盒子的机械臂”。然后打开 World，切换到 **HTML**，用回答替换全部内容，并按 **Run**（运行）。

## 页面运行在哪里

- 一个沙盒化的 iframe，无法访问 Velxio 的 API、你的账户或你的 Cookie。`localStorage` 可能不可用。
- 脚本和样式只能从 `cdn.jsdelivr.net`、`cdnjs.cloudflare.com`、`unpkg.com` 和 `esm.sh` 加载，另外还可使用内联代码。three.js 来自 `https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js`。
- `window.velxio` 在你的脚本运行时已经存在。它是与电路之间的唯一连接。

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

## 让 World 行为正确的规则

1. **基于模拟时间的物理。** 累加 `f.dt`，并以固定步长推进（2 ms 效果不错），将积压时间限制在 0.25 s。使用 `requestAnimationFrame` 绘制，但绝不要按实际时间移动任何东西：模拟器的运行速度可能比真实时间慢，也可能更快。
2. **仅当 `f.running` 为 true 时移动**，并在 `reset` 时将所有内容恢复到初始状态。
3. **仅当传感器的值发生变化时才写入**，并且距离传感器最多每 30 ms 模拟时间写入一次。从场景中进行测量：对巡线传感器下方的地面进行采样，为距离传感器投射一条射线。
4. **将电机的驱动量映射为车轮速度**，加入少量惯性（约 80 ms 的一阶滞后）和较小的死区。差速机器人通过两侧的速度差转向。
5. **适应窗口。** 页面会随所在面板调整大小，而该面板通常又高又窄，并在小型叠加层中显示关键读数。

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

[Romeo ESP32-S3 巡线机器人](/docs/zh-cn/worlds/example-romeo-line-follower/) 是一个完整的自由 World：一个 three.js 场景，包含它自己的机器人模型、贴有胶带的环形线路上的三个巡线传感器，以及一个 URM09；该传感器能看到你放到赛道上的盒子。

## 由多个文件组成的 World

上千行的页面很难理解，对你和需要修改它的 AI 来说都是如此。World 的 JavaScript 可以放在 `world.html` 旁边的 `world/` 文件夹中，作为 ES 模块：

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

- 要添加文件，请在开发板的文件列表中使用 **New file**（新建文件），并在命名时包含其文件夹：`world/cars.js`。
- 仅支持 `.js` 和 `.mjs` 文件，最多 24 个，每个 128 KB，总计 512 KB。样式放在 `world.html` 中。
- 它们在浏览器中运行。开发板永远不会看到它们，它们也不计入开发板的闪存。

画廊中的[地点](/docs/zh-cn/worlds/places/)都是这样编写的：打开其中一个，按 **Run**，然后修改它。
