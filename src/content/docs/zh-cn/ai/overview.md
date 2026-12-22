---
title: AI 助手概览
description: Velxio 编辑器中的 AI 助手和它的四种模式：Auto、计划、询问和 Tutor。
sidebar:
  order: 1
---

Velxio 有一个直接在您的项目上工作的 AI 助手：它能看到画布上的电路，读取编辑器中的代码和仿真输出的内容。它做多少由您决定。聊天消息框里的按钮有四种模式：

| 模式 | 您可以用它做什么 | 可用套餐 | 消耗什么 |
| --- | --- | --- | --- |
| [**Auto**](/docs/zh-cn/ai/agent-mode/) | 提出需求，让它搭好：它连接电路、编写代码、运行并修正，直到能正常工作。 | Maker 和 Pro | 积分 |
| [**计划**](/docs/zh-cn/ai/plan-mode/)（Plan） | 在任何内容被改动之前先看步骤，修改它们，等您决定后再让它搭建。 | Free、Maker 和 Pro | 积分。在 Free 上算作当天的一条消息 |
| [**询问**](/docs/zh-cn/ai/chat/)（Ask） | 询问一个错误、一个引脚或草图中的一行代码。它回答并讲解，不改动您的电路和代码。 | Free、Maker 和 Pro | 不消耗积分：每天 300 条消息 |
| [**Tutor**](/docs/zh-cn/ai/tutor-mode/) | 自己动手搭建，由它给出下一步并检查您做的内容。 | Maker 和 Pro | 积分 |

No AI 套餐没有助手。每个套餐有多少积分、如何计算，请参见[套餐](/docs/zh-cn/getting-started/plans/)。

## 选择模式

- **用鼠标**：点击消息框里显示当前模式的按钮，选择另一种模式。
- **用键盘**：**Alt+P**（Mac 上为 Option+P）切换到您的套餐可用的下一种模式。
- **在消息中**：以 `/auto`、`/plan`、`/ask` 或 `/tutor` 开头。聊天会保持在该模式。

模式在您发送消息时确定，并一直保持到该任务结束。如果您在助手工作时切换模式，新模式从您的下一条消息开始生效。

在 Free 上，菜单同样显示全部四种模式：Auto 和 Tutor 旁边标有包含它们的套餐名称。

## 使用您自己的智能体

如果您已经在使用 Claude Code 或 Codex，消息框里的 **Claude / Codex** 按钮可以把它连接到您的项目。这是 Pro 功能：参见[连接 Claude Code 或 Codex](/docs/zh-cn/ai/connect-external-agent/)。
