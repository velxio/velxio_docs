---
title: "Auto: it builds for you"
description: Say what you want and the assistant places the parts, wires them, writes the code, runs it and corrects it until it works.
sidebar:
  order: 2
---

In **Auto** you say what you want and the assistant builds it on your
canvas while you watch. It places the parts, wires them, writes the code,
compiles it, runs it, and corrects the circuit or the code until it works:

![The AI panel in Auto](../../../assets/docs/ai/mode-auto.png)

Try asking for:

- _"Build a traffic light with 3 LEDs."_
- _"Add an OLED display to this board and show a counter on it."_
- _"My button reads are bouncing. Fix the sketch."_
- _"Convert this project to MicroPython."_

Auto comes with the Maker and Pro plans. On Free you can have the same
request planned step by step in [Plan](/docs/ai/plan-mode/).

## You stay in control

- Everything lands in your normal project: the parts appear on the canvas
  and the edits in the code editor. Look at what it did, change it, or ask
  for the next step.
- **Stop** ends the task at once.
- **Undo this turn**, under the last answer, puts the project back as it
  was before that answer.
- When a build or a run fails, the assistant reads the compiler output and
  the serial monitor, the same way you would, and tries again.

## Working well with Auto

- **Ask for small steps**: "add a DHT22 and print the temperature" gets
  better results than a page of requirements.
- **For a big project, start in Plan**: read the steps, change what you do
  not like, and press **Build it**.
- **Let it finish**: one task can be many actions (place, wire, code,
  compile, run), and the panel tells you what it is doing.
- **Attach a picture** of a circuit you want reproduced: it can work from
  a photo or a schematic.

## What it uses

Auto uses **credits**: a request takes what its work costs, added up and
rounded up once. A question usually takes 1 to 3, a small change 2 to 6, and
a big piece, such as a new part of a large game, 15 to 40. Under the last
answer you see how many it took, and under the message box how many you have
used today. When the day's credits are gone, [Ask](/docs/ai/chat/) still
works. See [plans](/docs/getting-started/plans/).
