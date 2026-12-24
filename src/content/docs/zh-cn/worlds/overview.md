---
title: 3D 世界
description: 将电路放入 3D 或 2D 场景中。开发板上的固件驱动机器人，机器人的传感器再把场景读回来。
sidebar:
  order: 1
---

**World**（世界）把电路放入一个场景中：轨道上的机器人、温室、停车场、厨房。固件在仿真开发板上运行，就像在真实开发板上一样。它驱动和点亮的东西会显示在场景中，而场景中发生的事情正是电路传感器所测量的。然后同一份代码可在真实硬件上运行。

![Romeo ESP32-S3 循迹机器人在它的 World 中，旁边是正在运行的电路](../../../../assets/docs/worlds/romeo-running.png)

## 打开 World

每个带有开发板的项目，其画布标题栏中都有一个 **3D** 按钮，就在开发板选择器旁边：

![开发板选择器旁的 3D 按钮](../../../../assets/docs/worlds/3d-button.png)

首次打开时，会显示一个介绍页面，提供四种入口：

![3D 世界介绍界面](../../../../assets/docs/worlds/intro.png)

- **Open a finished project**：一个现成的电路、固件和 World，只需按下 **Run** 即可运行。元件与你的电路最接近的项目会排在最前面。[日常生活场所](/docs/zh-cn/worlds/places/) 是人们最常构建的项目：带道闸的停车场、自动浇水的温室、街道十字路口、带燃气报警器的厨房。*机器人与机械* 包括轮式机器人、足式机器人、机械臂、机械手和无人机，其中包括 [Romeo ESP32-S3 循迹机器人](/docs/zh-cn/worlds/example-romeo-line-follower/)。它们都收录在[图库](https://velxio.dev/examples?facet=3d)中，还有更多介绍页面未展示的项目，例如 [Devastator 坦克](/docs/zh-cn/worlds/example-devastator-tank/)。
- **Create a world for this circuit**：Velxio 会根据画布上的内容生成起始场景。电机会变成机器人（两轮或四轮），循迹传感器下方会出现一条用胶带标出的轨道，距离传感器前方会出现障碍物，只有舵机时则会变成小桌子上的机械臂。没有电机或舵机但带有屏幕的电路会变成手持设备。没有直流电机、舵机或屏幕的电路会以空场景开始，介绍页面中也会说明这一点。
- **Build with Velxio AI**：会在电路旁打开助手，由它来构建场景。参见 [Auto](/docs/zh-cn/ai/agent-mode/)。
- **Copy AI prompt**：复制一份包含你的开发板、元件、接线和固件的简要说明，供 ChatGPT、Claude 或 Gemini 使用，这样 AI 就能编写你描述的任何 World。参见[编写你自己的 World](/docs/zh-cn/worlds/write-your-own/)。

项目拥有 World 后，3D 按钮会在 World 和你的代码之间切换。

## 按下 **Run**

仿真启动后，编辑区会显示 World，画布则保留在旁边，因此你可以在机器人行驶时观察电路上的电机转动。这个闭环每秒大约闭合 125 次：

1. 固件设置引脚：为每个电机设置方向和 PWM 占空比，为每个舵机设置脉冲，为 LED 设置电平，为蜂鸣器设置音调。
2. Velxio 读取每个电机的驱动情况（通过电路所使用的任意驱动方式）、每个舵机的角度，以及每个 LED 是否点亮、每个蜂鸣器是否发声，并将这些信息发送给 World。
3. World 移动机器人并测量场景：每个循迹传感器下方的胶带、每个距离传感器前方最近的障碍物，以及供 IMU 使用的机器人加速度和转向速率。
4. Velxio 将这些读数写入传感器元件，固件则在下一次 `digitalRead()`、`pulseIn()` 或 I2C 传输时读取它们。

World 运行在开发板的**仿真时钟**上，而不是实际时间。如果你的计算机以一半速度运行仿真，机器人也会以一半速度移动，并且仍与固件的 `millis()` 保持一致。

## World 栏

| 控件               | 功能                                                                                                      |
| ------------------ | --------------------------------------------------------------------------------------------------------- |
| **World / HTML**   | 显示场景，或显示其背后的 `world.html` 源代码。                                                             |
| **Guide**          | 在场景上方显示一段关于 World 的简短说明。                                                                  |
| **Copy AI prompt** | 复制用于外部 AI 对话的简要说明（参见[编写你自己的 World](/docs/zh-cn/worlds/write-your-own/)）。                 |
| **Reload**         | 从其文件重新启动 World。                                                                                   |
| **Full screen**    | 仅显示 World。按 Esc 返回。                                                                                |

使用 Velxio 场景工具包制作的 World 会在场景内添加自己的工具栏：**Edit**、**Add**、**3D / 2D**、**Camera**（环绕、跟随机器人、俯视）和 **Reset**（将机器人放回起始位置）。参见[构建场景](/docs/zh-cn/worlds/scene-editor/)。

## 3D 或 2D

3D 视图需要 WebGL。**2D** 俯视图会绘制相同的场景，并在没有显卡的情况下运行相同的物理模拟，因此它能在任何学校计算机上运行，也是 3D 不可用时的回退方案。

![2D 俯视图中的 Devastator 竞技场](../../../../assets/docs/worlds/view-2d.png)

## World 支持哪些元件

- **读取**：直流电机和减速电机（通过 L293D、晶体管或 MOSFET、开发板板载驱动器，或直接接在引脚上）、舵机、步进电机、LED 和 RGB LED、蜂鸣器、继电器、摇杆和滑动开关。它还会显示屏幕画面：16x2 和 20x4 LCD、OLED、TFT 以及电子纸。
- **输入**：距离传感器、循迹传感器、运动（PIR）、光线、温湿度、土壤湿度、水、气体、火焰、RFID 卡和 MPU6050 IMU。它还会按下按钮和小键盘的按键。

其他所有元件（数码管、电位器、LED 灯带）在画布上仍可正常工作。完整列表及固件示例：[电机和传感器](/docs/zh-cn/worlds/motors-and-sensors/)。

## 它既是一个文件，变大时也是一个文件夹

World 是一个 `world.html` 文件，位于开发板的文件组中，紧挨着草图。超过几百行的 World 拆成多个部分会更易读、更易修改：其 JavaScript 可以放在页面旁边的 `world/` 文件夹中，每个文件放一项内容（参见[编写你自己的 World](/docs/zh-cn/worlds/write-your-own/#由多个文件组成的-world)）。

两者都会随项目一起保存、共享和导出，但绝不会传到开发板：它们不会被编译，不会写入闪存，也不会复制到 microSD 卡。删除 `world.html` 后，项目就没有 World 了。
