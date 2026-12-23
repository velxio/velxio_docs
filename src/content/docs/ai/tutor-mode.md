---
title: "Tutor: learn electronics"
description: "A teacher that works over your live circuit: exercises, checks and theory."
sidebar:
  order: 5
---

**Tutor** turns the assistant into an electronics teacher that teaches
_over your circuit_, not from a textbook in the abstract. You do the
building; it does not change your circuit or your code:

![The AI panel in Tutor](../../../assets/docs/ai/mode-tutor.png)

What tutoring looks like:

- Tell it where you are: _"I'm new, teach me how LEDs and resistors
  work"_ or _"I know Arduino, get me started with I2C"_.
- It proposes a **small exercise**, you build it on the canvas, and it
  **checks your actual circuit and code**, pointing at the wire you
  crossed or the pull-up you forgot.
- The theory arrives when it explains _why_: Ohm's law when your LED is
  dim, debouncing when your counter jumps.

Because the simulator is real ([really running firmware](/docs/getting-started/faq/)),
everything the tutor teaches is verifiable on the spot: measure it with
the [oscilloscope](/docs/instruments/oscilloscope/), read it in the
[serial monitor](/docs/programming/serial-monitor/).

Tutor comes with the Maker and Pro plans and uses **credits**, like
[Auto](/docs/ai/agent-mode/): most answers take 1 to 4. See
[plans](/docs/getting-started/plans/).
