---
title: "Plan: the steps before building"
description: The assistant studies your project and proposes the steps. Nothing is touched until you say so.
sidebar:
  order: 3
---

In **Plan** the assistant studies your project and proposes how to do what
you ask, step by step. It touches nothing: no parts, no wires, no code, and
it does not compile or run.

<!-- ![A plan in the AI panel, with its steps and its three buttons](../../../assets/docs/ai/mode-plan.png) -->

Try asking for:

- _"I want a plant that waters itself. How would you build it?"_
- _"Add a display to this project."_
- _"Move this project from the Arduino UNO to an ESP32."_

Plan works on Free, Maker and Pro.

## What you get

A card with a title, two to eight numbered steps and the parts it would
add. On Maker and Pro it has three buttons:

| Button | What happens |
| --- | --- |
| **Build it** | The plan goes to [Auto](/docs/ai/agent-mode/), which starts building it. |
| **Change something** | You say what you want different, and get a new plan. |
| **I will build it** | You build it, and the assistant guides you in [Tutor](/docs/ai/tutor-mode/). |

On Free it has two. The first names the plan that can build it, and **I will
build it** has the assistant guide you in [Ask](/docs/ai/chat/). To change the
steps, write what you want different.

If you move to that plan later, the card is still there, ready to be built: in
the chat of a saved project, or for 7 days in this browser if you did not save
it.

If all you needed was an answer, you get the answer and no card.

## What it looks at

Your code, the circuit and its wires, the serial monitor and the displays
of the simulation, the parts catalog, and any link you paste. It may ask
you something first, when the answer changes the plan.

## What it uses

On Maker and Pro a plan uses credits, counted the same way as in Auto. On
Free it is one of the day's 300 messages. See
[plans](/docs/getting-started/plans/).
