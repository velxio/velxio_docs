---
title: Interface tour
description: The editor at a glance — canvas, code editor, toolbar, consoles and the AI panel.
sidebar:
  order: 4
---

This is the Velxio editor with a project running:

![The Velxio editor, annotated by region](../../../assets/docs/getting-started/first-project-running.png)

## The menu bar

![The Velxio menu bar: File, Edit, View, Account, Help](../../../assets/docs/getting-started/interface-menu-bar.png)

**File · Edit · View · Account · Help** — project operations, undo/redo,
panel visibility, your account and plan, and help resources.

## The toolbar

![The editor toolbar, from the layout toggles to the Add button](../../../assets/docs/getting-started/interface-toolbar.png)

From left to right:

| Control              | What it does                                                                                               |
| -------------------- | ---------------------------------------------------------------------------------------------------------- |
| Layout toggles       | Show the **Code** editor, the **Circuit** canvas, or **Both** side by side                                 |
| Language selector    | **Arduino C++**, **MicroPython** or **ESP-IDF** — per board, see [Languages](/docs/programming/languages/) |
| **Compile** (Ctrl+B) | Build without running                                                                                      |
| **Run**              | Compile if needed, then start the simulation                                                               |
| **Stop** / **Reset** | Halt the simulation / restart the firmware from the top                                                    |
| **Libraries**        | Search and install Arduino libraries                                                                       |
| Output toggle        | Show/hide the compiler output console                                                                      |
| Board selector       | Which board the code editor and Run apply to (projects can have several)                                   |
| **Serial**           | Toggle the [serial monitor](/docs/programming/serial-monitor/)                                             |
| **Scope**            | Toggle the [oscilloscope / logic analyzer](/docs/instruments/oscilloscope/)                                |
| **Add**              | Open the [component picker](/docs/circuit-editor/placing-components/)                                      |

## The workspace panel (left)

![The workspace panel with the project file tree](../../../assets/docs/getting-started/interface-workspace.png)

Your project's file tree: each board has its own files (`sketch.ino`,
`libraries.json`, anything you add). The icons above it create a new
workspace from a [starter template](/docs/getting-started/projects/), open
a project file, and save.

## The canvas (center)

![The canvas with an ESP32 blink circuit, the SPICE badge and the zoom controls](../../../assets/docs/getting-started/interface-canvas.png)

Where the circuit lives. Scroll to pan, use the zoom controls at the bottom
right, click parts to select them, right-click for their
[inspector](/docs/circuit-editor/part-inspector/). The yellow **SPICE**
badge reports the analog engine's state for the selected circuit.

## The consoles (bottom)

![The output console and the serial monitor side by side](../../../assets/docs/programming/serial-monitor.png)

- **Output** — compiler and system messages.
- **Serial monitor** — one tab per running board; input box to send data
  back. See [Serial monitor](/docs/programming/serial-monitor/).
- **Oscilloscope** — when toggled on. See
  [Oscilloscope](/docs/instruments/oscilloscope/).

## The AI panel (right)

![The AI panel: the chat, and the message box with the button that chooses the mode](../../../assets/docs/getting-started/interface-ai-panel.png)

The assistant. The button in its message box chooses what it does:
**Auto** builds for you, **Plan** proposes the steps, **Ask** answers
questions and **Tutor** guides you while you build. See
[AI assistant](/docs/ai/overview/). Minimize it with the arrow button when
you want the full canvas.
