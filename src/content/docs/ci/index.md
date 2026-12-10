---
title: Velxio CI
description: Run your firmware on a simulated board from a terminal or a CI job, and fail the build when the firmware misbehaves.
sidebar:
  order: 1
  badge:
    text: Paid
    variant: tip
---

Velxio CI runs a project of yours on our simulator from outside the browser:
your terminal, a GitHub Actions job, any CI that can run a binary. The board
boots your real compiled firmware, the serial output streams back, and the
command exits non-zero when something you asked for did not happen.

```bash
curl -fsSL https://velxio.dev/ci/install.sh | sh
velxio-cli login                           # approve in the browser, once
cd firmware/blink
velxio-cli run --expect-text "Hello, world!" --timeout 10000 .
```

```
velxio-cli 0.2.3 · plan pro · 1998.3 of 2000 min left (resets 2026-10-01)
project blink (esp32-s3, 4 parts) · firmware build/blink.bin (ESP32 image, 912 KB)
run r_9f3c2a1b7e4d queued · budget 10.0 s simulated
Hello, world!
ok   wait-serial "Hello, world!" at 0.412 s
PASS in 0.41 s simulated (3.2 s wall) · billed 1 s · exit 0
```

## What it is for

- **Catch a firmware regression before hardware does.** A test that boots the
  binary and waits for a line of serial is one command; a test that presses a
  button, sets a sensor and checks a pin is a short YAML file.
- **Test what you cannot keep on a desk.** Boards from an Arduino Uno to an
  ESP32-P4, with no lab and no flashing. The
  [board table](/docs/ci/boards/) is the list.
- **Keep the toolchain you have.** Compile with arduino-cli, ESP-IDF,
  PlatformIO or cargo in an earlier step; Velxio only runs what came out.

## What it costs

CI is billed in **simulated minutes**: the time the guest firmware believes
has passed, not how long our servers took. A 10-second test costs 10 seconds
on every board, whether the emulator ran it faster or slower than real time.

| Plan  | CI minutes per month | Jobs at once | Longest budget (simulated) | Longest wall time of one run |
| ----- | -------------------- | ------------ | -------------------------- | ---------------------------- |
| Free  | none                 | none         | none                       | none                         |
| No AI | 200                  | 1            | 5 min                      | 30 min                       |
| Maker | 200                  | 1            | 5 min                      | 30 min                       |
| Pro   | 2,000                | 2            | 10 min                     | 60 min                       |

CI comes with every paid plan: No AI, Maker and Pro.

- **Jobs at once.** One more job than your plan runs does not fail: it waits
  for a slot, up to 10 minutes, and the CLI shows its place in the line.
- **The budget** is `--timeout`, in simulated time. It is what you are
  billed for at most.
- **The wall time** is how long you wait. A run may take 30 seconds plus 40
  times its budget, and never more than the plan's longest wall time. Most
  runs take seconds; firmware that never sleeps can be slow in simulation.
  A run that reaches the limit ends with exit 43 and is not billed. See
  [How long a run takes](/docs/ci/speed/).

A run that never starts (an unknown board, a firmware that does not match the
board, a rejected scenario) costs nothing, and neither does a run that ends
on our side (a stall, a crash, a lost runner, a restart). Minutes reset on
the first of the month, UTC. Your balance, your run history and your tokens
live at [/account/ci](https://velxio.dev/account/ci):

![The CI account page: minutes used this month, the tokens that exist with when each was last used, and a table of recent runs with their status, simulated and billed seconds and exit code](../../../assets/docs/ci/account.png)

## What a CI run does not have

A CI run is offline and unattended: the simulated board has no network, and
nobody presses its buttons (a scenario does). The full list is in
[How long a run takes](/docs/ci/speed/#what-a-ci-run-does-not-have).

## How a project describes itself

Two files in the directory you point the CLI at:

- `velxio.toml`: the board and the firmware. A Wokwi `wokwi.toml` works too.
- `diagram.json`: the circuit. Wokwi's format, so an existing diagram runs
  unchanged.

Add `scenario.yaml` when a serial check is not enough: it can wait for text,
send text, wait on the simulated clock, check a pin and set a control on a
part. See [Scenarios](/docs/ci/scenarios/).

## Next

- [Quickstart](/docs/ci/quickstart/): a first passing run in five minutes.
- [Install velxio-cli](/docs/ci/install/): each system, the `PATH`, and what
  to click when an unsigned binary is blocked.
- [velxio.toml](/docs/ci/velxio-toml/): every key, and how paths resolve.
- [Which file do I give CI](/docs/ci/firmware/): the firmware each toolchain
  leaves, and how a project made in the editor gets here.
- [Boards in CI](/docs/ci/boards/): every board, what CI reads of it and
  its limits.
- [Scenarios](/docs/ci/scenarios/): the steps and what they mean.
- [GitHub Actions](/docs/ci/github-action/): the action and its inputs.
- [Exit codes](/docs/ci/exit-codes/): what each one means for your job.
- [How long a run takes](/docs/ci/speed/): the wall limit and measured speeds.
- [Troubleshooting](/docs/ci/troubleshooting/): one entry per reason code.
- [Coming from Wokwi CI](/docs/ci/migrating-from-wokwi/): what changes.
- [Releases](/docs/ci/changelog/): the latest velxio-cli and what changed.
