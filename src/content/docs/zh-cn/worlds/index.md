---
title: 使用并构建 3D 世界
description: 3D 世界入门，这是一个由你的电路驱动的场景。打开现成项目，让助手生成一个，或自行编写。
sidebar:
  hidden: true
---

**World** 就是位于 3D 或 2D 场景中的电路。固件驱动其中的物体运动，而电路中的传感器则对其进行测量。

## 打开一个世界

- [3D 世界](/docs/zh-cn/worlds/overview/)：什么是 World、如何打开它，以及它能与哪些内容配合使用。
- [日常项目](/docs/zh-cn/worlds/places/)：一个停车场、一座温室、一把门锁，以及另外十个项目，每个都有配套的电路和固件。
- 两个完整的机器人项目，分步讲解：[Romeo 循迹机器人](/docs/zh-cn/worlds/example-romeo-line-follower/)和 [Devastator 坦克](/docs/zh-cn/worlds/example-devastator-tank/)。

## 让助手制作一个

- [向 Velxio AI 索要一个](/docs/zh-cn/worlds/places/#ask-velxio-ai-for-one)：说明你想看到什么，并加上 _in 3D_。
- [通过 Claude Code 或 Codex](/docs/zh-cn/ai/connect-external-agent/#3d-worlds)，如果你使用自己的智能体。

## 自己制作一个

- 用鼠标[构建场景](/docs/zh-cn/worlds/scene-editor/)：机器人、赛道和障碍物。
- [使用 velxio/bench 构建场景](/docs/zh-cn/worlds/bench/)：把电路放在桌面上，并让物体随它运动。这需要编写一些 JavaScript。
- [编写你自己的 World](/docs/zh-cn/worlds/write-your-own/)：从第一行开始，打造属于你自己的页面。
- [电机与传感器](/docs/zh-cn/worlds/motors-and-sensors/)：World 读取和写入哪些内容，每个都配有一个示例程序。
