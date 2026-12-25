---
title: AI assistant overview
description: "The AI assistant of the Velxio editor and its four modes: Auto, Plan, Ask and Tutor."
sidebar:
  order: 1
---

Velxio has an AI assistant that works on your project: it sees the circuit
on the canvas, reads the code in the editor and what the simulation
prints. How much it does is up to you. The button in the chat's message
box has four modes:

| Mode | What you can do with it | Plans | What it uses |
| --- | --- | --- | --- |
| [**Auto**](/docs/ai/agent-mode/) | Ask for something and have it built: it wires the circuit, writes the code, runs it and corrects it until it works. | Maker and Pro | Credits |
| [**Plan**](/docs/ai/plan-mode/) | See the steps before anything is built, change them, and have them built when you say so. | Free, Maker and Pro | Credits. On Free, one of the day's messages |
| [**Ask**](/docs/ai/chat/) | Ask about an error, a pin or a line of the sketch. It answers and explains, and does not change your circuit or your code. | Free, Maker and Pro | No credits: 300 messages a day |
| [**Tutor**](/docs/ai/tutor-mode/) | Build it yourself, with a guide that gives you the next step and checks what you did. | Maker and Pro | Credits |

The No AI plan has no assistant. How many credits each plan has, and how
they are counted, is in [plans](/docs/getting-started/plans/).

## Choosing a mode

- **With the mouse**: press the button that shows the mode, in the message
  box, and pick another one.
- **With the keyboard**: **Alt+P** (Option+P on a Mac) goes to the next mode
  your plan has.
- **In the message itself**: start it with `/auto`, `/plan`, `/ask` or
  `/tutor`. The chat stays in that mode.

The mode is taken when you send the message and holds until that task
ends. If you change it while the assistant is working, the change is for
your next message.

On Free the menu shows the four modes too: Auto and Tutor carry the name
of the plan they come with.

## Using your own agent

If you already work with Claude Code or Codex, the **Claude / Codex**
button in the message box connects it to your project, and a plugin brings it
Velxio's commands and skills. It is a Pro feature: see
[Connect Claude Code or Codex](/docs/ai/connect-external-agent/).
