---
title: AI 助手概览
description: "Velxio 编辑器的 AI 助手及其四种模式：Auto、Plan、Ask 和 Tutor。"
sidebar:
  order: 1
---

Velxio 有一个可处理你的项目的 AI 助手：它能看到画布上的电路，读取编辑器中的代码以及仿真打印的内容。它替你完成多少由你决定。聊天消息框中的按钮有四种模式：

| 模式 | 你可以用它做什么 | 可用套餐 | 所用资源 |
| --- | --- | --- | --- |
| [**Auto**](/docs/zh-cn/ai/agent-mode/) | 提出需求并让它构建：它会连接电路、编写代码、运行并修正，直到正常工作。 | Maker 和 Pro | 积分 |
| [**Plan**](/docs/zh-cn/ai/plan-mode/) | 在开始构建前查看步骤、修改步骤，并在你确认后让其构建。 | Free、Maker 和 Pro | 积分。在 Free 套餐上，占用当天消息额度中的一条 |
| [**Ask**](/docs/zh-cn/ai/chat/) | 询问错误、引脚或草图某一行的问题。它会回答并解释，不会更改你的电路或代码。 | Free、Maker 和 Pro | 不消耗积分：每天 300 条消息 |
| [**Tutor**](/docs/zh-cn/ai/tutor-mode/) | 在指南引导下自行构建：指南会给出下一步，并检查你完成的操作。 | Maker 和 Pro | 积分 |

No AI 套餐没有助手。各套餐有多少积分以及如何计算，请参阅[套餐](/docs/zh-cn/getting-started/plans/)。

## 选择模式

- **使用鼠标**：在消息框中按下显示当前模式的按钮，然后选择另一种模式。
- **使用键盘**：**Alt+P**（Mac 上为 Option+P）可切换到你的套餐支持的下一模式。
- **在消息中**：以 `/auto`、`/plan`、`/ask` 或 `/tutor` 开头。聊天会保持在该模式。

模式在发送消息时确定，并保持到该任务结束。如果你在助手工作期间更改模式，该更改会用于你的下一条消息。

在 Free 套餐下，菜单也会显示这四种模式：Auto 和 Tutor 会标注包含它们的套餐名称。

## 使用你自己的智能体

如果你已经在使用 Claude Code 或 Codex，消息框中的 **Claude / Codex** 按钮可将其连接到你的项目，插件会为它提供 Velxio 的命令和技能。这是一项 Pro 功能：请参阅[连接 Claude Code 或 Codex](/docs/zh-cn/ai/connect-external-agent/)。
