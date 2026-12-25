---
title: Connect Claude Code or Codex
description: Let your own AI agent, Claude Code or Codex, build in a saved Velxio project over MCP. It places and wires the parts, writes the firmware, compiles it, and makes 3D Worlds.
sidebar:
  order: 6
  badge:
    text: Pro
    variant: tip
---

Velxio's own assistant, in [Auto](/docs/ai/agent-mode/), builds for you
_inside_ the app. You can also have your own agent do it: **Claude Code** or
**OpenAI Codex**, in your terminal, connects to a project you saved and works in
it. The parts, the wires and the code appear on your canvas within a few seconds.

It works over [MCP](https://modelcontextprotocol.io), the Model Context
Protocol: Velxio is a server with the tools to build a circuit, and your agent
calls them.

![The window Connect AI agent, with the tabs Claude Code and Codex, the setup command and the active connection](../../../assets/docs/ai/connect-agent.png)

:::note
Connecting an external agent is a **Pro** feature. Inside the app, Maker has
the assistant that builds ([Auto](/docs/ai/agent-mode/)) and the one that
teaches ([Tutor](/docs/ai/tutor-mode/)), and Free has [Ask](/docs/ai/chat/)
and [Plan](/docs/ai/plan-mode/). See [plans](/docs/getting-started/plans/).
:::

## Before you start

**Save the project**: give it a name, and keep it open in a Velxio tab. Your
agent works in the saved project, and the tab is where you see it and press
**Run**.

## Install the plugin

The plugin brings the connection and the know-how in one step. The same one works
in Claude Code and in Codex.

### In Claude Code

```
/plugin marketplace add velxio/velxio-plugin
/plugin install velxio@velxio
/reload-plugins
```

Then type `/mcp`, choose the velxio server and sign in. Your browser opens, says
who wants to connect, and asks you to **Allow access**.

It gives you these commands:

| Command                                             | What it does                                                   |
| --------------------------------------------------- | -------------------------------------------------------------- |
| `/velxio:build an HC-SR04 that prints the distance` | Builds the circuit and its firmware, checks it and compiles it |
| `/velxio:world a smart bin`                         | Makes a [3D World](#3d-worlds) of the project                  |
| `/velxio:check`                                     | Checks and compiles what is there                              |
| `/velxio:connect`                                   | Helps when the connection does not work                        |

You do not need them: say what you want in your own words, and Claude finds the
tools.

### In Codex

In your terminal:

```bash
codex plugin marketplace add velxio/velxio-plugin
codex plugin add velxio@velxio
codex mcp login velxio
```

The last one opens your browser to sign in. Then start `codex` and say what you
want. To be sure that it uses what the plugin knows, type `$` and choose one of its
skills: `velxio:velxio-circuits` for a circuit, `velxio:velxio-worlds` for a 3D
World.

### Which project it works in

After you sign in, your agent works in the project that changed last. When you
have several open, name the one you mean: its id is in the command that the
window **Connect AI agent** shows.

```bash
VELXIO_PROJECT=your-project-id claude     # or codex
```

## Connect without the plugin

You get the same tools, without the commands and the skills of the plugin.

1. **Open the window.** Press **Claude / Codex** in the message box of the chat,
   or go to **File → Connect AI agent (Claude/Codex)** in the editor.
2. **Copy what it shows** for your agent, and put it in your terminal.

For Claude Code that is one command. It names your project, and you sign in with
`/mcp` the first time:

```bash
claude mcp add --transport http velxio https://velxio.dev/api/pro/mcp \
  --header "X-Velxio-Project: your-project-id"
```

For Codex, and wherever you cannot sign in with a browser, generate a **token** in
the window. It is for that one project and lasts 90 days. In
`~/.codex/config.toml`:

```toml
[mcp_servers.velxio]
url = "https://velxio.dev/api/pro/mcp"
http_headers = { "Authorization" = "Bearer vlxmcp_your_token_here" }
tool_timeout_sec = 480
```

In Claude Code:

```bash
claude mcp add --transport http velxio https://velxio.dev/api/pro/mcp \
  --header "Authorization: Bearer vlxmcp_your_token_here"
```

**Give it time to compile.** The first build with a large library can take some
minutes, and both agents wait only one. The plugin sets a longer limit. Without
it, `tool_timeout_sec = 480` does that in Codex, and in Claude Code start it with
`MCP_TIMEOUT=480000 claude`.

The window says **Connected** when your agent makes its first call.

## What the agent can do

Your agent has nearly all the tools of the assistant in the app. It can

- read the project: the boards, the parts, the wires and the files,
- place parts and boards, put parts on a breadboard, and wire them,
- write and change the code,
- start from one of the finished examples of the gallery,
- check the circuit, and **compile**: `compile_sketch` builds the firmware on the
  Velxio server and gives the agent what the compiler says, so it can correct its
  own mistakes,
- make a [3D World](#3d-worlds), when you ask for one.

It can also read Velxio's **skills**: the exact pin names of each part, how it is
wired, and what to look out for in the simulator. So it does not have to guess how
an SSD1306 or a DHT22 is connected.

**It cannot run the simulation.** That happens in your tab: when the build is
green, press **Run** there, and tell your agent what you see. If something is
wrong, paste it what the serial monitor says. Boards that run MicroPython or Linux
have nothing to compile: **Run** starts the program.

## 3D Worlds

A [World](/docs/worlds/overview/) is your circuit in a 3D scene: the firmware moves
what is in it, and the sensors measure it. Your agent makes one only when you ask:

> _"Build a smart bin with an Arduino Uno, in 3D."_

> _"Put this circuit on a table in 3D, and hang a barrier on the servo."_

- **It starts from something that works.** That is one of the
  [finished projects](/docs/worlds/places/), or your own circuit on a table, with
  the real board, parts and wires. What it writes is only what is new, in small
  files.
- **Ask for one thing at a time.** First the circuit on its table, then what moves,
  then what the sensor sees.
- **You are its eyes.** Your agent cannot see the scene. Press **3D** and **Run** in
  the Velxio tab, look, and tell it what is wrong, or give it a screenshot.

What it writes is a page and a few files that you can change by hand too: see
[Build a scene with velxio/bench](/docs/worlds/bench/).

## Security

When you **sign in**, the browser shows which program wants to connect, and to
which account. It can read and change your projects, and not your account, your
plan or your password. After 30 days you sign in again. To make a computer
forget the connection before, sign out in your agent: **Clear authentication** in
`/mcp` in Claude Code, `codex mcp logout velxio` in Codex. Velxio itself cannot
end a sign-in before the 30 days are over. On a computer that is not yours,
connect with a token instead: you can revoke it at any time.

A **token** can do less, and is made to be pasted into another program:

- **It is for one project.** It never opens another one, nor your account.
- **You see it once.** Velxio keeps only a hash of it.
- **You can revoke it.** The window lists each connection with **Revoke**, and
  **Revoke all** ends them all. It takes effect at once.
- **It expires** after 90 days. Generate a new one to go on.

If you paste a token somewhere by mistake, open the window and press **Revoke**.

## Notes and limits

- What the agent does is saved in your project as your own changes are.
- If the project is linked to [GitHub Sync](/docs/getting-started/github-sync/),
  its changes go to your repository too, several of them in one commit.
- When you and the agent change the project at the same moment, the agent is told
  that the project changed, and reads it again.
- An agent cannot add a library to the project. It seldom has to: for the libraries
  that Velxio has, the `#include` is enough. Another one you add yourself, with
  [**Libraries**](/docs/programming/libraries/) in the toolbar.
