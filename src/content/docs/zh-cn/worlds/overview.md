---
title: 3D 世界
description: 将电路放入 3D 或 2D 场景。开发板固件驱动机器人，机器人的传感器则读取场景信息。
sidebar:
  order: 1
---

**World** 将你的电路置于一个场景中：轨道上的机器人、温室、停车场、厨房。固件在仿真开发板上运行，与在真实开发板上完全一样。它驱动和点亮的内容会显示在场景中，而场景中发生的事情则由电路的传感器测量。随后，同一份代码可在真实硬件上运行。

![处于 World 中的 Romeo ESP32-S3 巡线机器人，旁边是正在运行的电路](../../../../assets/docs/worlds/romeo-running.png)

## 打开 World

每个带有开发板的项目，其画布顶部栏中都有一个 **3D** 按钮，紧邻开发板选择器：

![开发板选择器旁边的 3D 按钮](../../../../assets/docs/worlds/3d-button.png)

首次打开时，会显示一个介绍页面，其中提供四种入口：

![3D World 介绍页面](../../../../assets/docs/worlds/intro.png)

- **Open a finished project**（打开现成项目）：一个电路、它的固件和 World 都已就绪，只需按下 **Run**（运行）。与你所用部件最接近的项目会排在前面。[日常生活场所](/docs/zh-cn/worlds/places/) 是人们最常构建的项目：带道闸的停车场、自动浇水的温室、街道路口、带燃气报警器的厨房。*机器人与机械* 包括轮式机器人、足式机器人、机械臂、机械手和无人机，其中包括 [Romeo ESP32-S3 巡线机器人](/docs/zh-cn/worlds/example-romeo-line-follower/)。所有这些项目都在[图库](https://velxio.dev/examples?facet=3d)中，其中还有介绍页面未展示的更多项目，例如 [Devastator 坦克](/docs/zh-cn/worlds/example-devastator-tank/)。
- **Create a world for this circuit**（为此电路创建 World）：Velxio 会根据画布上的内容构建一个初始场景。电机变成机器人（两轮或四轮），巡线传感器下方会出现贴有胶带的轨道，距离传感器前方会出现障碍物，而只有舵机时则会变成小桌子上的机械臂。有屏幕但没有电机或舵机时，会变成手持设备。如果电路中没有直流电机、舵机或屏幕，则会从空场景开始，介绍页面也会说明这一点。
- **Build with Velxio AI**（用 Velxio AI 构建）：会在你的电路旁打开助手，让它构建场景。如何提出请求，请参阅[让 Velxio AI 构建一个 World](/docs/zh-cn/worlds/places/#ask-velxio-ai-for-one)。
- **Copy AI prompt**（复制 AI 提示词）：复制一份包含开发板、部件、接线和固件的简要说明，供 ChatGPT、Claude 或 Gemini 使用，让 AI 可以编写你描述的任何 World。请参阅[编写你自己的 World](/docs/zh-cn/worlds/write-your-own/)。

项目拥有 World 后，3D 按钮会在 World 和你的代码之间切换。

## 按下 Run

仿真开始时，编辑区会显示 World，画布则保留在旁边，因此你可以在机器人行驶时观察电路上的电机转动。该闭环每秒完成约 125 次：

1. 固件设置引脚：为每个电机设置方向和 PWM 占空比，为每个舵机设置脉冲，为 LED 设置电平，为蜂鸣器设置音调。
2. Velxio 读取每个电机的驱动情况（通过电路使用的任何驱动器）、每个舵机的角度、每个 LED 是否点亮以及每个蜂鸣器是否发声，并将这些信息发送给 World。
3. World 移动机器人并测量场景：每个巡线传感器下方的胶带、每个距离传感器前方最近的障碍物，以及供 IMU 使用的机器人加速度和转向角速度。
4. Velxio 将这些读数写入传感器部件，固件会在下一次 `digitalRead()`、`pulseIn()` 或 I2C 传输时读取它们。

World 依据开发板的**仿真时钟**运行，而非实际时间。如果你的电脑以半速运行仿真，机器人也会以半速移动，并且仍与固件的 `millis()` 保持一致。

## World 栏

| 控件 | 作用 |
| --- | --- |
| **World / HTML** | 显示场景，或显示其背后的 `world.html` 源代码。 |
| **Guide**（指南） | 在场景上方显示关于 World 的简短说明。 |
| **Copy AI prompt** | 复制供外部 AI 对话使用的简要说明（参见[编写你自己的 World](/docs/zh-cn/worlds/write-your-own/)）。 |
| **Reload**（重新加载） | 从其文件重新启动 World。 |
| **Full screen**（全屏） | 仅显示 World。按 Esc 返回。 |

使用 Velxio 场景工具包制作的 World 会在场景内添加自己的工具栏：**Edit**（编辑）、**Add**（添加）、**3D / 2D**、**Camera**（环绕、跟随机器人、俯视）和 **Reset**（让机器人回到起点）。参见[构建场景](/docs/zh-cn/worlds/scene-editor/)。

## 3D 或 2D

3D 视图需要 WebGL。**2D** 俯视图绘制相同的场景，并在没有显卡的情况下运行相同的物理模拟，因此可在任何学校电脑上使用，同时它也是 3D 不可用时的后备方案。

![2D 俯视图中的 Devastator 竞技场](../../../../assets/docs/worlds/view-2d.png)

## World 可配合使用的内容

- **读取**：直流电机和减速电机（经由 L293D、晶体管或 MOSFET、开发板板载驱动器，或直接接在引脚上）、舵机、步进电机、LED 和 RGB LED、蜂鸣器、继电器、摇杆和滑动开关。它还会显示屏幕画面：16x2 和 20x4 LCD、OLED、TFT 和电子纸。
- **提供输入**：距离传感器、巡线传感器、运动（PIR）、光线、温度与湿度、土壤湿度、水、气体、火焰、RFID 卡和 MPU6050 IMU。它还会按下按钮和键盘的按键。

其他所有部件（七段数码管、电位器、LED 灯带）仍可在画布上正常工作。完整列表及固件示例请参见：[电机与传感器](/docs/zh-cn/worlds/motors-and-sensors/)。

## 它是一个文件，内容变多时则是一个文件夹

World 就是 `world.html`，位于开发板的文件组中，与 sketch 相邻。超过几百行的 World 若分成多个部分会更容易阅读和修改：它的 JavaScript 可以放在页面旁的 `world/` 文件夹中，每个文件放一类内容（参见[编写你自己的 World](/docs/zh-cn/worlds/write-your-own/#a-world-in-several-files)）。桌面场景所需的一切，从真实部件到面板，都位于每个 World 都可以导入的库中：参见[使用 velxio/bench 构建场景](/docs/zh-cn/worlds/bench/)。

两者都会随项目一起保存、共享和导出，但绝不会进入开发板：它们不会被编译，不会写入闪存，也不会复制到 microSD 卡。删除 `world.html` 后，项目就没有 World。
