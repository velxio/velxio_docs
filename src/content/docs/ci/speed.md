---
title: How long a run takes
description: The two clocks of a CI run, the wall limit every run has, the speeds we measured per board family, what makes firmware slow in simulation, and what a CI run does not have.
sidebar:
  order: 6.3
---

A CI run has two clocks, and they answer different questions.

- **Simulated time** is the time your firmware believes has passed: what
  `millis()` returns. `--timeout` is a budget of simulated time, the steps of
  a [scenario](/docs/ci/scenarios/) wait on it, and it is the only thing you
  are billed for.
- **Wall time** is how long you wait for the answer. It depends on how fast
  the simulator runs your firmware, and that depends on what the firmware
  does.

Firmware that sleeps between events (`delay()`, a timer, an RTOS that idles)
runs at about real time on every board. Firmware that never sleeps can run
many times slower on some chips. This page says how slow, how long a run may
take before we stop it, and what to change.

## The wall limit

Every run has a wall limit, known before it starts:

> **30 seconds plus 40 times its `--timeout`**, and never more than
> **30 minutes** on No AI and Maker or **60 minutes** on Pro.

| `--timeout` (simulated) | Wall limit, No AI and Maker | Wall limit, Pro |
| ----------------------- | --------------------------- | --------------- |
| 1 s                     | 1 min 10 s                  | 1 min 10 s      |
| 5 s                     | 3 min 50 s                  | 3 min 50 s      |
| 10 s                    | 7 min 10 s                  | 7 min 10 s      |
| 30 s (the default)      | 20 min 30 s                 | 20 min 30 s     |
| 45 s                    | 30 min                      | 30 min 30 s     |
| 60 s                    | 30 min                      | 40 min 30 s     |
| 120 s                   | 30 min                      | 60 min          |
| 300 s (5 min)           | 30 min                      | 60 min          |
| 600 s (10 min, Pro)     | not offered                 | 60 min          |

The limit does not depend on the board, and nothing measured during the run
moves it. It is a ceiling, not an estimate: an ordinary run finishes in
seconds. A run only gets near it when its firmware simulates at a few
hundredths of real time.

The plan maximum starts to matter above a budget of about 44 s on No AI and
Maker and 89 s on Pro. Past that point a run needs a higher average speed to
finish: a 300 s budget fits in 30 minutes only above about 0.17 of real time.

### When a run reaches it

The run ends with status `limit`, reason `wall_limit`, and the CLI exits
**43**:

- It is **not a failed test** (that is exit 1) and **not a fault of the
  service** (exit 5). Your firmware was still running; it was too slow in
  simulation to finish its budget in the time a run may take.
- It is **not billed**. Your CI minutes are untouched.
- **Running it again as it is gives the same result**, and holds a runner for
  as long again. Change the test or the firmware first: see
  [what to change](#what-to-change).

The time such runs hold a runner counts toward the monthly allowance of
unbilled runner time (10 hours on No AI and Maker, 40 hours on Pro); see
[what each ending costs](/docs/ci/exit-codes/#what-each-ending-costs).

## What you see while you wait

A run that goes on is never silent. Every 15 seconds of running (every
minute once it has run for five) the CLI prints a progress line: the
simulated time reached, the current speed against real time and how long the
rest of the budget needs at that speed. The first line also names the wall
limit of the run.

```
[info] 3.1 of 45.0 s simulated after 15 s (0.21x real time). At this speed the rest of the budget takes about 3 min; the wall limit for this run is 30 min.
[info] 6.2 of 45.0 s simulated after 30 s (0.21x real time); about 3 min to the end of the budget.
```

As soon as two lines in a row agree that the budget will not fit under the
wall limit, the run prints one warning, with the code `slow_run`:

```
warning: At 0.02x real time this run reaches its wall limit of 30 min after about 35.9 of 45.0 s simulated. It will end there unless the scenario finishes first, and it will not be billed. Stopping it now with Ctrl-C costs nothing. What makes a simulation slow: https://velxio.dev/docs/ci/speed/ [slow_run]
```

From that moment you can press Ctrl-C at no cost: a run cancelled after that
warning is not billed. Waiting for the limit costs nothing either, but it
holds one of your plan's job slots until then. The estimate is only that: a
scenario that finishes before the limit still passes or fails as usual.

## What we measured

Speeds are simulated seconds per second of wall clock: 1.0 is real time, 0.1
means ten seconds of waiting per simulated second. Measured in the CI runner
on 2026-12-06 with one run at a time, on small test sketches. They describe
those sketches on that day; they are not a promise about your firmware.

| Board family                           | Firmware that sleeps in `delay()` | Firmware that never sleeps |
| -------------------------------------- | --------------------------------- | -------------------------- |
| Arduino Uno (AVR)                      | 0.85 to 0.9                       | not measured               |
| ESP32                                  | 1.0                               | 0.8 to 0.9                 |
| ESP32-S3                               | 1.0                               | 0.9 to 1.0                 |
| ESP32-C3, ESP32-C6                     | 1.0                               | not measured               |
| ESP32-C5, ESP32-P4                     | 1.0                               | not measured               |
| Raspberry Pi Pico (RP2040)             | 1.0                               | 0.1                        |
| RP2350 boards                          | 1.8 to 7.7                        | 0.04 to 0.08               |
| XIAO nRF52840                          | 1.0                               | 0.2                        |
| XIAO SAMD21                            | not measured                      | 1.0                        |
| STM32 boards                           | 1.0                               | 1.0                        |
| BBC micro:bit V2 (MicroPython)         | 0.9                               | 0.5                        |

The micro:bit row was measured on 2026-11-23, and the STM32 one on 2026-12-23
on a Blue Pill (72 MHz) and a black F407VE (168 MHz). The other XIAO ARM boards
(MG24, nRF54L15, RA4M1) have no measurement of this kind yet.

What the numbers mean for a test:

- **Starting costs wall time, not minutes.** Loading the page and the
  firmware took 3 to 4 seconds, and the first simulated second another 3 to 8
  while the chip boots. A 10 s budget on firmware that sleeps took 13 to 18
  seconds of wall clock in all.
- **A sleeping RP2350 runs ahead of real time**, because the simulator skips
  the time the chip spends asleep.
- **A Pico sketch that never sleeps runs at a tenth of real time.** A 10 s
  budget then takes about two minutes, well under its wall limit of 7 min
  10 s, and a 45 s budget about eight. On an RP2350 at 0.04, a 45 s budget
  takes about twenty minutes.
- **Two runs at once are slower than one.** On Pro, two jobs share the
  runner; the same firmware measured 15 to 20 % slower and booted 4 to 6
  seconds later with half the processor time.

## What makes firmware slow in simulation

On a real chip a busy loop costs nothing but power. In a simulator every
instruction the chip executes is work, and the time the chip sleeps is the
only time the simulator can skip.

- **A `loop()` that never waits.** Polling `millis()` in a tight loop,
  `while (!flag) {}`, a state machine with no delay. This is the common case,
  and the one the Pico, RP2350 and nRF52840 rows above measure.
- **Busy-wait delays.** `delayMicroseconds()` in a loop (a stepper driver
  pulsing every 800 microseconds, bit-banged protocols) keeps the processor
  running for the whole wait.
- **Heavy drawing.** Redrawing a full display every frame, software
  rendering, large SPI transfers in a loop.
- **Many blocking bus reads.** A sketch that spends most of its time inside
  I2C or SPI transactions.
- **Waiting for something CI does not have.** A loop that retries a
  network request for ever before it prints anything is both busy and
  silent: see [what a CI run does not have](#what-a-ci-run-does-not-have).

## What to change

In the test:

- **Print the line you wait for early,** and wait for that line. A test that
  passes on `--expect-text` or a `wait-serial` step ends the moment the text
  arrives; the budget is only what it may take at most.
- **Keep the budget near what the test needs.** The budget sets the wall
  limit: `--timeout 10000` can hold a runner for 7 minutes at worst,
  `--timeout 300000` for 30 or 60.
- **Read what the firmware prints** before you raise a budget:
  `velxio-cli run --timeout 5000 --timeout-exit-code 0 .` runs five simulated
  seconds and shows the serial output.

In the firmware:

- **Let the loop sleep.** A `delay(1)` at the end of `loop()`, or
  `vTaskDelay(1)` in a task that polls, is enough for the simulator to skip
  the idle time. On an ESP32 the editor's own build already yields once per
  `loop()`; a build from your own toolchain does not.
- **Replace polling with waiting** where the API offers it: a timer, an
  interrupt, a blocking read with a timeout.
- **Give the CI build a way to skip what it cannot do,** for instance a
  build flag that skips the network or shortens a calibration loop.

If a run is slow and none of this explains it, send the run id (it is on the
last line and at [/account/ci](https://velxio.dev/account/ci)) to
info@velxio.dev.

## A board that restarts

`ESP.restart()`, a wake from deep sleep, a watchdog reset or a panic make the
chip boot again. The run goes on and its simulated clock keeps counting from
where it was: time is not reset, the budget is not refilled, and the run
carries a `board_restarted` warning. A firmware that restarts in a
loop therefore ends on its budget (exit 42), or passes or fails on what it
printed, like any other run.

## What a CI run does not have

- **A network.** No board in CI has one. The radio may still join the
  simulated access point and report "connected", but nothing the firmware
  sends arrives and every request fails. A run on a board with a radio
  carries a `no_network` warning from the start, and a second one the first
  time the firmware sends something. A firmware that waits for an answer
  from the network before its first print stays silent until the budget
  runs out.
- **A person.** Nobody presses a button or turns a knob. A
  [scenario](/docs/ci/scenarios/) does it with `set-control` and
  `write-serial`.
- **Bluetooth, an SD card, sound, a camera picture.** There is no phone to
  pair with, no card in the slot, no speaker or microphone, and no picture
  in front of the camera (a board with a camera carries a
  [`no_camera`](/docs/ci/troubleshooting/#no_camera) warning). Do not make a
  test depend on them.
- **The 3D World** of an editor project (a project that has one carries a
  [`world_not_simulated`](/docs/ci/troubleshooting/#world_not_simulated)
  warning), and custom chips (`[[chip]]`).
- **Screenshot comparison.** `take-screenshot` saves the picture;
  `compare-with` is not compared yet.

## Related

- [Exit codes](/docs/ci/exit-codes/): 42 against 43, and what each ending
  costs.
- [Troubleshooting](/docs/ci/troubleshooting/#wall_limit): the `wall_limit`
  entry.
- [Which file do I give CI](/docs/ci/firmware/): builds that print nothing.
