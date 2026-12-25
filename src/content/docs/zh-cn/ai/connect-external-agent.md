---
title: 连接 Claude Code 或 Codex
description: 让您自己的 AI 智能体 Claude Code 或 Codex 通过 MCP 在已保存的 Velxio 项目中构建。它会放置并连接元件、编写固件、编译固件，并创建 3D Worlds。
sidebar:
  order: 6
  badge:
    text: Pro
    variant: tip
---

Velxio 自带的助手可在 [Auto](/docs/zh-cn/ai/agent-mode/) 中为您构建，它就在应用_内部_工作。您也可以让您自己的智能体来完成：终端中的 **Claude Code** 或 **OpenAI Codex** 可以连接到您保存的项目并在其中工作。元件、导线和代码会在几秒钟内出现在您的画布上。

它通过 [MCP](https://modelcontextprotocol.io)（Model Context Protocol，模型上下文协议）工作：Velxio 是一个带有构建电路工具的服务器，您的智能体会调用这些工具。

![Connect AI agent 窗口，包含 Claude Code 和 Codex 选项卡、设置命令以及活动连接](../../../../assets/docs/ai/connect-agent.png)

:::note
连接外部智能体是一项 **Pro** 功能。在应用内，Maker 提供负责构建的助手（[Auto](/docs/zh-cn/ai/agent-mode/)）和负责教学的助手（[Tutor](/docs/zh-cn/ai/tutor-mode/)），Free 则提供 [Ask](/docs/zh-cn/ai/chat/) 和 [Plan](/docs/zh-cn/ai/plan-mode/)。请参阅[套餐](/docs/zh-cn/getting-started/plans/)。
:::

## 开始之前

**保存项目**：给它取个名字，并让它在 Velxio 标签页中保持打开。您的智能体在已保存的项目中工作，而您要在该标签页中查看结果并按下 **Run**（运行）。

## 安装插件

该插件一步即可带来连接和相关知识。同一个插件在 Claude Code 和 Codex 中都能使用。

### 在 Claude Code 中

```
/plugin marketplace add velxio/velxio-plugin
/plugin install velxio@velxio
/reload-plugins
```

然后输入 `/mcp`，选择 velxio 服务器并登录。浏览器会打开，显示是谁想要连接，并要求您 **Allow access**（允许访问）。

它会为您提供以下命令：

| 命令 | 作用 |
| --------------------------------------------------- | -------------------------------------------------------------- |
| `/velxio:build an HC-SR04 that prints the distance` | 构建电路及其固件，检查并编译 |
| `/velxio:world a smart bin`                         | 为项目创建一个 [3D World](#3d-worlds) |
| `/velxio:check`                                     | 检查并编译现有内容 |
| `/velxio:connect`                                   | 在连接无法工作时提供帮助 |

您并不需要使用它们：用自己的话说明想要什么，Claude 就会找到相应的工具。

### 在 Codex 中

在终端中：

```bash
codex plugin marketplace add velxio/velxio-plugin
codex plugin add velxio@velxio
codex mcp login velxio
```

最后一条命令会打开浏览器供您登录。然后启动 `codex` 并说明您想要什么。为确保它使用插件所知道的内容，输入 `$` 并选择一项技能：电路使用 `velxio:velxio-circuits`，3D World 使用 `velxio:velxio-worlds`。

### 它会在哪个项目中工作

登录后，您的智能体会在最近更改过的项目中工作。如果您同时打开了多个项目，请指明您指的那个：它的 id 会出现在 **Connect AI agent**（连接 AI 智能体）窗口显示的命令中。

```bash
VELXIO_PROJECT=your-project-id claude     # or codex
```

## 不借助插件进行连接

您会获得相同的工具，但没有插件提供的命令和技能。

1. **打开窗口。** 在聊天消息框中按 **Claude / Codex**，或在编辑器中转到 **File → Connect AI agent (Claude/Codex)**。
2. **复制它显示的内容**，用于您的智能体，并放入终端。

对于 Claude Code，这就是一条命令。它会指定您的项目，第一次使用时通过 `/mcp` 登录：

```bash
claude mcp add --transport http velxio https://velxio.dev/api/pro/mcp \
  --header "X-Velxio-Project: your-project-id"
```

对于 Codex，以及任何无法通过浏览器登录的场景，请在窗口中生成一个 **令牌**（token）。它仅适用于那一个项目，有效期为 90 天。在 `~/.codex/config.toml` 中：

```toml
[mcp_servers.velxio]
url = "https://velxio.dev/api/pro/mcp"
http_headers = { "Authorization" = "Bearer vlxmcp_your_token_here" }
tool_timeout_sec = 480
```

在 Claude Code 中：

```bash
claude mcp add --transport http velxio https://velxio.dev/api/pro/mcp \
  --header "Authorization: Bearer vlxmcp_your_token_here"
```

**给它足够的编译时间。** 使用大型库的首次构建可能需要几分钟，而两个智能体默认只等待一分钟。插件会设置更长的限制。如果不使用插件，在 Codex 中可通过 `tool_timeout_sec = 480` 设置；在 Claude Code 中则使用 `MCP_TIMEOUT=480000 claude` 启动。

当您的智能体发出第一次调用时，窗口会显示 **Connected**（已连接）。

## 智能体可以做什么

您的智能体几乎拥有应用内助手的全部工具。它可以

- 读取项目：开发板、元件、导线和文件，
- 放置元件和开发板，将元件放到面包板上，并进行接线，
- 编写和修改代码，
- 从图库中的一个成品示例开始，
- 检查电路并**编译**：`compile_sketch` 会在 Velxio 服务器上构建固件，并把编译器输出告诉智能体，以便它修正自己的错误，
- 在您要求时创建一个 [3D World](#3d-worlds)。

它还可以读取 Velxio 的**技能**：每个元件的准确引脚名称、接线方式，以及在模拟器中需要注意的事项。因此，它不必猜测 SSD1306 或 DHT22 是如何连接的。

**它无法运行仿真。** 仿真在您的标签页中进行：当构建通过时，在那里按下 **Run**，并告诉您的智能体您看到了什么。如果出现问题，请把串口监视器显示的内容粘贴给它。运行 MicroPython 或 Linux 的开发板无需编译：**Run** 会直接启动程序。

## 3D Worlds

一个 [World](/docs/zh-cn/worlds/overview/) 就是您电路所在的 3D 场景：固件会驱动其中的物体，传感器会对其进行测量。您的智能体只会在您要求时创建一个：

> _"用 Arduino Uno 构建一个 3D 智能垃圾桶。"_

> _"把这个电路放在 3D 场景中的桌子上，并在舵机上挂一个挡杆。"_

- **它从可运行的内容开始。** 它可以是一个[成品项目](/docs/zh-cn/worlds/places/)，也可以是您放在桌子上的自有电路，其中包含真实开发板、元件和导线。它只写入新增内容，且文件很小。
- **一次只要求一件事。** 先让电路出现在桌子上，再处理哪些东西会动，最后处理传感器看到什么。
- **您是它的眼睛。** 您的智能体看不到场景。在 Velxio 标签页中按下 **3D** 和 **Run**，查看后告诉它哪里不对，或者给它一张截图。

它写入的是一个页面和几个文件，您也可以手动修改：请参阅[使用 velxio/bench 构建场景](/docs/zh-cn/worlds/bench/)。

## 安全性

当您**登录**时，浏览器会显示哪个程序想要连接，以及连接到哪个账户。它可以读取和更改您的项目，但不会访问您的账户、套餐或密码。30 天后您需要再次登录。要让某台计算机提前忘记该连接，请在您的智能体中退出登录：在 Claude Code 的 `/mcp` 中使用 **Clear authentication**，在 Codex 中使用 `codex mcp logout velxio`。在 30 天结束之前，Velxio 本身无法终止登录。在非您本人的计算机上，请改用令牌连接：您可以随时撤销它。

**令牌**（token）能做的事情更少，而且就是设计用来粘贴到另一个程序中的：

- **它只适用于一个项目。** 它绝不会打开其他项目，也不会访问您的账户。
- **您只能看到它一次。** Velxio 只保留它的哈希值。
- **您可以撤销它。** 窗口会列出每个连接及对应的 **Revoke**（撤销），而 **Revoke all**（全部撤销）会结束所有连接。撤销会立即生效。
- **它会过期**，有效期为 90 天。请生成一个新的令牌以继续使用。

如果您不小心把令牌粘贴到了某处，请打开窗口并按 **Revoke**。

## 注意事项和限制

- 智能体所做的操作会像您自己的更改一样保存在项目中。
- 如果项目已链接到 [GitHub Sync](/docs/zh-cn/getting-started/github-sync/)，它的更改也会进入您的仓库，其中多次更改可能会放在一个提交中。
- 当您和智能体同时更改项目时，智能体会被告知项目已发生变化，并会重新读取项目。
- 智能体无法向项目添加库。它很少需要这样做：对于 Velxio 已有的库，`#include` 就足够了。如果还需要其他库，请自行使用工具栏中的 [**Libraries**](/docs/zh-cn/programming/libraries/)（库）添加。
