---
title: Oscilloscope
description: Watch any pin's waveform live — channels, time base and triggering.
sidebar:
  order: 2
---

Toggle the oscilloscope with the **Scope** button in the toolbar. It opens
as a bottom panel next to the serial monitor.

## Adding a channel

Click **+ Add Channel** and pick the board pin to monitor:

![Adding an oscilloscope channel](../../../assets/docs/instruments/oscilloscope-add-channel.png)

Each channel gets a color and a label (board + pin). Remove one with the
small **x** under its label.

To see a voltage instead of a pin's level, right-click a wire and choose
**Add to scope**. With no board on the canvas, the menu of **+ Add Channel**
lists the nets of the circuit.

## Reading the trace

Here the scope watches **GPIO2** — the blinking LED pin of the
[first project](/docs/getting-started/first-project/):

![A square wave on the oscilloscope](../../../assets/docs/instruments/oscilloscope.png)

The time is the board's own, not the computer's: a pulse of 1 ms is 1 ms wide
on a slow computer too. The channels of two boards share one time line, and a
new Run starts with a clean trace.

**The lines of a bus** show every bit. A UART's do on every board, and those of
the hardware SPI and I2C on the Arduino boards, the Pico and the STM32 boards.
Where they are not drawn, as on an ESP32, a label such as **I2C SDA** next to the
channel says so: that flat line is not an idle bus. A bus the sketch makes by
hand, pin by pin, shows everywhere.

## Controls

| Control                            | What it does                                                                                                                                                                                   |
| ---------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Time/div**                       | Horizontal scale, from 0.1 ms to 5 s per division. Match it to your signal: a 1 s blink reads best around 100 ms/div, a 1 kHz PWM around 0.5 ms/div.                                           |
| **V/div**, **Offset**, **DC / AC** | Vertical scale of a voltage channel. **Auto** fits each capture; **AC** takes the mean away, to see a small ripple.                                                                            |
| **Trigger**                        | **Auto** (free-running), **Normal** (only draws on trigger) or **Single** (one capture). Pick the trigger channel and edge: rising, falling or either. A voltage channel also has a **Level**. |
| **Pause / Run**                    | Freeze the display to inspect a waveform.                                                                                                                                                      |
| **Clear**                          | Wipe the traces.                                                                                                                                                                               |

## What to try

- **Measure a PWM duty cycle**: run an `analogWrite()` sketch, watch the
  pin at 0.5 ms/div, compare high vs low time.
- **Catch a one-shot event**: set trigger to **Single**, rising edge, then
  press a button in your circuit.
- **Compare two signals**: add two channels — e.g. an encoder's A and B
  outputs — and watch their phase relationship.
