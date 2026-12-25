---
title: 3D Worlds
description: Put your circuit in a 3D or 2D scene. The board's firmware drives the robot, and the robot's sensors read the scene back.
sidebar:
  order: 1
---

A **World** puts your circuit in a scene: a robot on a track, a greenhouse, a
car park, a kitchen. The firmware runs on the emulated board exactly as it
would on the real one. What it moves and lights is seen in the scene, and what
happens in the scene is what the sensors of the circuit measure. The same code
then runs on the real hardware.

![The Romeo ESP32-S3 line follower in its World, next to the running circuit](../../../assets/docs/worlds/romeo-running.png)

## Open the World

Every project with a board has a **3D** button in the canvas header, next to
the board selector:

![The 3D button next to the board selector](../../../assets/docs/worlds/3d-button.png)

The first time, it opens an introduction with four ways in:

![The 3D World introduction](../../../assets/docs/worlds/intro.png)

- **Open a finished project**: a circuit, its firmware and its World, ready to
  press **Run**. The projects whose parts are closest to yours come first.
  [Places of everyday life](/docs/worlds/places/) are the projects people build
  most: a car park with a barrier, a greenhouse that waters itself, a street
  crossing, a kitchen with a gas alarm. *Robots and machines* are robots on
  wheels and on legs, an arm, a hand and a drone, among them the
  [Romeo ESP32-S3 line follower](/docs/worlds/example-romeo-line-follower/). All
  of them are in [the gallery](https://velxio.dev/examples?facet=3d), with more
  that the introduction does not show, such as the
  [Devastator tank](/docs/worlds/example-devastator-tank/).
- **Create a world for this circuit**: Velxio builds a starting scene from
  what is on your canvas. Motors become a robot (two or four wheels), line
  sensors get a taped track under them, a distance sensor gets obstacles in
  front of it, and servos alone become a robot arm on a small table. A screen
  with no motor or servo becomes a handheld device. A circuit with no DC motor,
  servo or screen starts with an empty scene, and the introduction says so.
- **Build with Velxio AI**: opens the assistant next to your circuit, to have
  it build the scene. How to ask for one is in
  [Ask Velxio AI for one](/docs/worlds/places/#ask-velxio-ai-for-one).
- **Copy AI prompt**: copies a brief with your boards, parts, wiring and
  firmware for ChatGPT, Claude or Gemini, so an AI can write any World you
  describe. See [Write your own World](/docs/worlds/write-your-own/).

Once the project has a World, the 3D button switches between the World and
your code.

## Press Run

When the simulation starts, the editor area shows the World and the canvas
stays next to it, so you can watch the motors turn on the circuit while the
robot drives. The loop closes about 125 times per second:

1. The firmware sets pins: a direction and a PWM duty for each motor, a pulse
   for each servo, a level for an LED, a tone for a buzzer.
2. Velxio reads each motor's drive (through whatever driver the circuit uses),
   each servo's angle, and whether each LED is lit and each buzzer sounds, and
   sends them to the World.
3. The World moves the robot and measures the scene: the tape under each line
   sensor, the nearest obstacle in front of each distance sensor, the robot's
   acceleration and turn rate for an IMU.
4. Velxio writes those readings into the sensor parts, and the firmware reads
   them on its next `digitalRead()`, `pulseIn()` or I2C transfer.

The World runs on the board's **simulated clock**, not on wall time. If your
computer runs the simulation at half speed, the robot moves at half speed too,
and it still agrees with the firmware's `millis()`.

## The World bar

| Control            | What it does                                                                                              |
| ------------------ | --------------------------------------------------------------------------------------------------------- |
| **World / HTML**   | Show the scene, or the `world.html` source behind it.                                                     |
| **Guide**          | A short explanation of the World, over the scene.                                                         |
| **Copy AI prompt** | Copy the brief for an outside AI chat (see [Write your own World](/docs/worlds/write-your-own/)).        |
| **Reload**         | Restart the World from its file.                                                                          |
| **Full screen**    | Show only the World. Press Esc to come back.                                                              |

Worlds made with Velxio's scene kit add their own toolbar inside the scene:
**Edit**, **Add**, **3D / 2D**, **Camera** (orbit, follow the robot, from
above) and **Reset** (put the robots back at their start). See
[Build a scene](/docs/worlds/scene-editor/).

## 3D or 2D

The 3D view needs WebGL. The **2D** top view draws the same scene and runs
the same physics with no graphics card, so it works on any school computer,
and it is the fallback when 3D is not available.

![The Devastator arena in the 2D top view](../../../assets/docs/worlds/view-2d.png)

## What a World works with

- **Reads**: DC motors and gear motors (behind an L293D, a transistor or
  MOSFET, a board's onboard driver, or straight on a pin), servos, steppers,
  LEDs and RGB LEDs, buzzers, relays, joysticks and slide switches. It shows the
  picture of a screen too: the 16x2 and 20x4 LCDs, OLEDs, TFTs and e-paper.
- **Feeds**: distance sensors, line trackers, motion (PIR), light, temperature
  and humidity, soil moisture, water, gas, flame, RFID cards and the MPU6050
  IMU. It also presses pushbuttons and the keys of a keypad.

Every other part (a 7-segment display, a potentiometer, an LED strip) keeps
working on the canvas. The complete list, with firmware recipes:
[Motors and sensors](/docs/worlds/motors-and-sensors/).

## It is a file, and a folder when it grows

A World is `world.html`, in the board's file group next to the sketch. A World
of more than a few hundred lines is easier to read and to change in parts: its
JavaScript can go in a folder `world/` beside the page, one thing in each file
(see [Write your own World](/docs/worlds/write-your-own/#a-world-in-several-files)).
What a scene on a table needs, from the real parts to the panel, is in a library
that every World can import: see
[Build a scene with velxio/bench](/docs/worlds/bench/).

Both are saved, shared and exported with the project, and never go to the
board: they are not compiled, not written to flash and not copied to the
microSD card. Delete `world.html` and the project has no World.
