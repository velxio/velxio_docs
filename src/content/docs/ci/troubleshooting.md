---
title: Troubleshooting
description: One entry per reason code of Velxio CI - what happened, whether it was billed, whether running it again helps, and what to change.
sidebar:
  order: 6.6
---

A run that fails, errs or hits its limit carries a **reason code** on its
last line, and so does every refusal (a `PASS` and a `TIMEOUT` carry none,
and an expired sign-in is said in a sentence). Each code has an entry here
under the same name, so
`https://velxio.dev/docs/ci/troubleshooting/#wall_limit` is the entry for
`wall_limit`.

```
FAIL (expect_pin_mismatch) in 0.60 s simulated (2.9 s wall) · billed 1 s · exit 1
rejected (firmware_format_mismatch): `esp32-s3` takes esp-merged, not `hex`.
```

Before anything else:

- `velxio-cli lint .` finds most configuration problems with no token and no
  network.
- `velxio-cli run --timeout 5000 --timeout-exit-code 0 .` runs five
  simulated seconds with no expectation and shows what the firmware prints.
- Every run, with its reason and its numbers, is at
  [velxio.dev/account/ci](https://velxio.dev/account/ci).

When an entry says "write to us", the address is info@velxio.dev and the
thing to send is the run id (`r_` and twelve characters, on the last line).

## The run gave a verdict

Billed for the simulated seconds that elapsed, rounded up.

### plan_complete

Passed, exit 0. Every step of the scenario passed. Nothing to do.

### expect_text

Passed, exit 0. The firmware printed the text `--expect-text` (or the last
`wait-serial` step) waits for. Nothing to do.

### screenshots_done

Passed, exit 0. Every screenshot the run asked for was taken. Nothing to do.

### fail_text

Failed, exit 1. The firmware printed the text given to `--fail-text`. Read
the serial output above the verdict: the firmware reported the failure
itself. Running it again gives the same result.

### expect_pin_mismatch

Failed, exit 1. An `expect-pin` step read a pin that was not at the level
the scenario expects. Check the wiring in the diagram and the moment the
step reads the pin: a `delay` or a `wait-serial` before it gives the
firmware time to set the pin. All timing is simulated time, so the result
does not change from one run to the next.

### pin_not_connected

Failed, exit 1. An `expect-pin` step names a pin of a part that no wire
connects to a board pin. Wire that pin in the diagram, or read a pin that is
wired.

### pin_unknown

Failed, exit 1. An `expect-pin` step names a pin the part does not have. Use
a pin name of that part as `diagram.json` spells it.

### control_unknown

Failed, exit 1. A `set-control` step names a control the part does not have.
The message lists the controls that part answers to.

### step_failed

Failed, exit 1. A step of the scenario could not be carried out: the message
names the step and why (a part that is not in the circuit, a value a control
does not take). Fix the scenario or the diagram.

### screenshot_mismatch

Reserved. Screenshot comparison is not implemented yet, so no run ends with
this reason today: a `compare-with` saves the picture and warns.

### guest_crash

Failed, exit 1. The firmware crashed and the simulator reported it. Read the
crash message in the serial output; the same build crashes the same way.

On an STM32 it is a HardFault, or another fault, that the firmware did not come
out of. The log has a line with the cause and the address of the instruction
from the moment it happened; the run ends two simulated seconds later, or at
once when the core locks up. `arm-none-eabi-addr2line -e firmware.elf <address>`
names the line of your code.

### budget_reached

Timeout, exit 42 (or your `--timeout-exit-code`). The run used its whole
budget of simulated time before the expectation was met. Billed: the budget.

- The message names the step that was still waiting, for example
  `Stopped at step 2 of 5, wait-serial "READY"`. Look at that step first.
- If the expected text never appears, run without an expectation and read
  what the firmware prints. A firmware that prints nothing at all is usually
  printing to a port CI does not read: see
  [when a correct firmware prints nothing](/docs/ci/firmware/#when-a-correct-firmware-prints-nothing).
- If the firmware needs more simulated time (a slow boot, a long
  calibration), raise `--timeout`.
- If a `timeout_clamped` warning came first, the budget was cut to what your
  plan or your remaining minutes allow.

## The wall limit

### wall_limit

Status `limit`, exit 43. **Not billed.** The run was still going when it
reached the longest wall time a run may take: 30 seconds plus 40 times its
`--timeout`, at most 30 minutes on No AI and Maker and 60 minutes on Pro.

Your test did not fail, and nothing broke on our side: the firmware
simulates too slowly for its budget to fit. **Running it again as it is
gives the same result** and holds a runner for as long again. Shorten what
the scenario needs, or change the firmware loop that never sleeps:
[How long a run takes](/docs/ci/speed/) says what makes a simulation slow and
what to change.

The run warned about this long before the end: as soon as the measured speed
showed the budget would not fit, it printed a warning, and a Ctrl-C after
that warning is not billed either.

### wall_cap

The name this ending had before `wall_limit`. A run reported as
`error / wall_cap`, exit 5, is the same thing: read
[wall_limit](#wall_limit). Not billed.

## You stopped it

### user

Cancelled, exit 130. You pressed Ctrl-C. Billed for the simulated seconds up
to that moment, and nothing at all if the run had already printed the
warning that its budget would not fit under the wall limit.

### client_disconnected

Cancelled. The CLI went away before the run started: the job was killed, the
machine lost its network, or your CI system's own timeout fired. Nothing ran
and nothing is billed, and a place the run held in the line is freed.

If the CLI goes away while the run is running (a killed terminal, a CI job's
timeout, a CLI that stopped reading), the run is not cancelled: it goes on
until it ends, and is billed as that ending, or until you start another run
on the same account, which takes its place ([`superseded`](#superseded)).
Its result is on [velxio.dev/account/ci](https://velxio.dev/account/ci). The
CLI itself exits 5 either way. Check the job timeout of your CI system
against [how long the run may take](/docs/ci/speed/), then run it again.

### superseded

Cancelled. The CLI of this run had gone away while it was running (a killed
terminal, a CI job's timeout), and a newer run of the same account needed
its place: on a plan that runs one job at a time, the newer run would
otherwise have waited for it. The run was stopped and billed for the
simulated seconds it ran. Nothing to do: the newer run has the result. A run
whose CLI is still connected is never stopped this way.

## A fault on our side

Exit 5, and **never billed**. These runs gave no verdict about your
firmware.

### engine_stalled

The simulated clock stopped: it advanced less than a tenth of a second
during ten seconds of wall clock. That is a fault of the simulator, not a
slow firmware (slow firmware keeps its clock moving and is never ended this
way). Run it again. If it stops at the same point, write to us with the run
id.

### engine_failed

The engine that simulates the board failed: the firmware used something that
the simulator does not have, and the message names it. That is a fault of the
simulator, not of your test, and the run is not billed. Running it again
usually gives the same result: write to us with the run id.

### renderer_crash

The browser that runs the simulation crashed. Run it again; if it happens
twice, write to us with the run id.

### page_load_failed

The simulator page did not load on the runner. Nothing ran. Run it again; if
it happens twice, write to us with the run id.

### load_failed

The board did not start. Nothing ran. Read the message: it starts with the
cause when the simulator could name one.

- `firmware_format_mismatch: ...` or `unknown_board_type: ...`: the image is
  not one this board boots (a hex built for a micro:bit V1 on a V2 board,
  for example). Fix the file:
  [Which file do I give CI](/docs/ci/firmware/).
- `board_not_launched: ...`: the board is not available to run yet.
- `no_sim_clock: ...`: the board has no simulated clock CI can time.
- "the board did not start within ...": the firmware was loaded and the chip
  never began to run. Run it again; if it repeats with a firmware that runs
  in the editor, write to us with the run id.

### runner_lost

The runner was stopped while your run was in progress (a restart on our
side). Run it again.

### server_restart

Velxio CI restarted for an update while your run was in progress. Before an
update the service waits for the runs in flight; this is the ending of one
that was still going when the wait was over. Run it again in about three
minutes.

### no_runner

No runner took the run in time: they were busy for the whole wait, or none
was connected. Nothing ran. Run it again in a few minutes.

### heartbeat

Status `lost`. We lost contact with the runner in the middle of the run. Run
it again.

### api_restart

Status `lost`. The service restarted while the run was in progress, and the
CLI usually sees its connection drop instead of a last line. Run it again in
about three minutes.

### server_error

Something failed on our side, as an ending or as a refusal before the run.
Run it again; if it happens twice, write to us with the run id or the
message.

## The run was refused: the project (exit 2)

Nothing ran and nothing was billed. Running it again without a change gives
the same refusal.

A refusal can also come after the run was accepted, when the runner loads
the firmware: `firmware_format_mismatch`, `board_not_launched`,
`unknown_board_type` and `no_sim_clock`. The CLI gets the same refusal and
exits 2, nothing is billed, and the run is listed on
[velxio.dev/account/ci](https://velxio.dev/account/ci) with the status
`rejected` and the code. A file that does not arrive intact during the
upload (`blob_missing`, `blob_sha_mismatch`, a size over the limit) and a
place in the line that ends in `concurrency` or `server_restarting` close
the run as `rejected` too, with their own exit code.

### unknown_board_type

The board is not one Velxio knows. Check the name: `velxio-cli boards` lists
the kinds CI runs and the `diagram.json` types each one answers to.

### board_not_supported_in_ci

Velxio simulates this board in the editor, or knows it as a Wokwi type, but
CI does not run it yet. The message says what the board waits for and, when
one exists, names a board that does run. No other board is substituted for
you.

### board_not_launched

The board exists but is not available to run yet. Use a board that
`velxio-cli boards` lists as ready.

### unsupported_part

The diagram has a part CI cannot simulate; the message lists the part ids.
Remove or replace them.

### firmware_format_mismatch

The firmware file is not in the format this board takes: an Intel HEX for an
ESP32, an ESP32-C3 image on an `esp32-s3` board, an application `.bin`
without its bootloader, an STM32 program linked to run behind a bootloader or
built for a larger chip, an empty file. The message names what the board
takes. Which file each toolchain leaves, and which one to give:
[Which file do I give CI](/docs/ci/firmware/).

### firmware_too_large

The firmware is over 16 MiB, or longer than the flash CI simulates on that
board (the message names the board and its size; the
[board list](/docs/ci/boards/) gives each one). Check that the path names the
firmware image and not another build output, and build it for the board's chip
and flash size.

### bundle_too_large

The uploaded files are over 20 MiB in all, or the project description is
over its own limit. Remove what the run does not need.

### blob_missing

A file the run needs was not sent: a board without its firmware, for
instance. Check that every board has one; if it does, update velxio-cli, and
if it is current, write to us with the message.

### blob_sha_mismatch

A file arrived damaged, or changed while it was being uploaded (a build
still writing it). Run it again once the build has finished.

### scenario_invalid

A step of the scenario is unknown, lacks a field or cannot be parsed. The
message names it. `velxio-cli lint .` checks the scenario without a run. See
[Scenarios](/docs/ci/scenarios/).

### scenario_part_missing

A step names a `part-id` the circuit does not have. Use the ids of
`diagram.json`.

### feature_unsupported

The run asks for something CI does not do. The message names it:

- a micro:bit `.hex` that is not a MicroPython program (MakeCode and CODAL
  hex files are not supported; `--allow-unsupported` runs it anyway, and it
  may stay silent or run only in part);
- `language = "micropython"` in `velxio.toml` (CI takes a firmware image,
  not a `main.py`; see
  [MicroPython](/docs/ci/firmware/#micropython));
- a custom chip (`[[chip]]`), or a touch step in a scenario.

### no_sim_clock

The board has no simulated clock CI can read, so the run could not be timed
or billed by simulated time. Use a board that `velxio-cli boards` lists as
ready.

### too_many_parts

The circuit is over 300 parts, 2,000 wires or 8 boards. Reduce the diagram
to what the test needs.

### bad_request

The server did not understand the request. Update velxio-cli; if it is
current, write to us with the message.

## The run was refused: the account (exit 3 and 4)

Nothing ran and nothing was billed.

### bad_token

Exit 3. The token is missing, malformed, unknown, revoked or expired. Run
`velxio-cli login`, or set `VELXIO_CLI_TOKEN` to a token from
[the account page](https://velxio.dev/account/ci). In GitHub Actions a pull
request from a fork does not receive secrets, so the token is empty there.

### local_token_expired

Exit 3. A `velxio-cli login` sign-in lasts 90 days, and a password change
ends it. Run `velxio-cli login` again. Tokens made with `login --ci` or on
the account page last a year and are not affected.

### plan_not_entitled

Exit 3. The account has no active plan with CI minutes. CI comes with No AI,
Maker and Pro: [pricing](https://velxio.dev/pricing?from=ci). velxio-cli
0.2.3 and earlier print "Maker plan or above" here; No AI includes CI too.
After you subscribe, run the command again; if `velxio-cli login` had
stopped because of the plan, run `velxio-cli login` again first.

### quota_exhausted

Exit 4. One of two things, and the message says which:

- **No CI minutes left this month.** They reset on the first of the month,
  UTC; the message carries the date. A larger plan has more.
- **The allowance of unbilled runner time is used up.** Runs that end at the
  wall limit or on our side are not billed, nor is a firmware the runner
  refused while loading it, and each plan allows 10 hours (No AI, Maker) or
  40 hours (Pro) of runner time a month for them. Your
  minutes are untouched. This almost always means one test reaches the wall
  limit again and again: fix that test
  ([How long a run takes](/docs/ci/speed/)), and write to us with a run id
  so we can look at it with you.

### concurrency

Exit 4. Your plan runs one job at a time (No AI, Maker) or two (Pro). One
more job is not refused: it waits for a slot, up to 10 minutes. You get this
code only when four of your jobs are already waiting, or when your own
earlier job was still running after the 10 minutes. From version 0.2.5 the
CLI does not stop there: it says that it is waiting and tries again for up to
30 minutes (`--queue-timeout <seconds>`; 0 fails at once). On an older CLI,
wait for a job to finish, or stop one with Ctrl-C in its terminal, and run
again. An earlier
job whose terminal was killed does not hold you up: it goes on until it ends
or until you start another run, which then takes its place
([`superseded`](#superseded)). In a GitHub Actions matrix, set
`max-parallel` so the legs do not pile up: see
[GitHub Actions](/docs/ci/github-action/#several-boards-at-once).

## The run was refused: the service (exit 5)

Nothing ran and nothing was billed. These pass on their own.

### server_restarting

Velxio CI is being updated and takes no new runs for about three minutes,
while the runs in flight finish. Run it again after that: the refusal
carries `retry_after: 180` (seconds).

### rate_limited

Too many requests in a short time: more than 20 runs a minute or 200 an hour
on one token, too many connections from one address, or the service as a
whole is too busy to queue another run. Wait the time the message names (a
minute, when it names none), then run again.

### too_many_sockets

This token has more connections open than the jobs its account may have
running and waiting. Wait for the other jobs that use the token to finish.

### ci_disabled

Velxio CI is switched off on this server. On velxio.dev that only happens
during maintenance: run again later.

## Warnings

A warning does not end a run or change its exit code. It is printed as
`warning: ...` with its code.

### slow_run

At the speed measured so far, the run will reach its
[wall limit](#wall_limit) before its budget is used. It goes on, and it may
still pass if the scenario finishes first. If you already know it will not,
press Ctrl-C: a cancel after this warning is not billed.
[How long a run takes](/docs/ci/speed/) says what makes a simulation slow.

### board_restarted

The board booted again in the middle of the run: `ESP.restart()`, a wake
from deep sleep, a watchdog reset or a panic. The run goes on and its
simulated clock keeps counting from where it was, so the budget is not
refilled. A firmware that restarts again and again is usually crashing: read
the serial output just before each restart.

### no_network

CI runs have no network, on every board. The warning comes once when a run
starts on a board with a radio, and once more the first time the firmware
sends something: that data was dropped. WiFi may report "connected", and
every request fails. Firmware that waits for an answer from the network
before it does anything else will sit there until the budget runs out: give
the CI build a path that does not need the network.

### usb_console

CI used to send this warning when the firmware for an RP2040 board printed
only on its USB port, which CI did not read then. On `raspberry-pi-pico`,
`pi-pico-w` and `xiao-rp2040` it reads the USB console now, as well as UART0
and UART1, and the warning is no longer sent: what the firmware prints with
plain `Serial` arrives, except what it prints before the USB port is open.
See
[Raspberry Pi Pico, RP2040 and RP2350](/docs/ci/firmware/#raspberry-pi-pico-rp2040-and-rp2350).

### silent_run

The run reached its budget or its wall limit and the board printed nothing, or
nothing after the boot banner of the ESP32 ROM. The warning comes right before
the result and says what CI reads on that board: on some boards the vendor's
default build prints on a USB port that CI does not show (the ESP32-C3
SuperMini, the Arduino Nano ESP32), and the ATtiny85 has no
serial port at all. The result, its exit code and what is billed are the same
as without the warning.
[When a correct firmware prints nothing](/docs/ci/firmware/#when-a-correct-firmware-prints-nothing)
lists the causes and what to change.

### early_lost

The run ended waiting for serial text on a board whose USB console loses its
first lines: the Raspberry Pi Pico and the other RP2040 and RP2350 boards,
the XIAO boards with a USB console, and the STM32 boards but the Nucleos when
`Serial` is their USB port. CI opens the USB port a few milliseconds after the
firmware starts its USB (about 150 ms on an STM32), as a terminal on your
computer would, and what the firmware prints before that is dropped by the
board itself, as on a real board with no terminal attached. A sketch that
prints `READY` at the very start of `setup()` never shows it. Wait for the port
before the first line:

```cpp
while (!Serial && millis() < 3000) {}
```

or print the line on `Serial1`, which CI reads too. The result, its exit
code and what is billed are the same as without the warning.

### timeout_clamped

`--timeout` was above what the run may have, and was cut: to the longest run
of your plan (5 simulated minutes on No AI and Maker, 10 on Pro), or to the
CI minutes you have left this month. The message says which, and the budget
the run got.

### feature_ignored

Something in the project is accepted but not simulated in CI: a
`compare-with` on a screenshot step. The run goes on without it.

### feature_unsupported (a warning)

With `--allow-unsupported`, a run that would have been refused with
[`feature_unsupported`](#feature_unsupported) goes ahead and carries this
warning instead. Today that is a micro:bit `.hex` that is not a MicroPython
program (MakeCode, CODAL): it may stay silent or run only in part, and the
run ends and is billed like any other.

### flash_size

The image was built for more flash than CI simulates on this board: its
header declares a larger flash than the board's size on the
[board list](/docs/ci/boards/). The ESP32-C3, C5 and C6 boards have a fixed
flash there, so firmware that checks the flash size or keeps data past it
(NVS, Preferences, saved WiFi settings, a filesystem) can fail at boot. The
run goes on. Build with the flash size set to what the message names, or
less. A file longer than the board's flash is refused instead, with
[`firmware_too_large`](#firmware_too_large).

### no_camera

The board has a camera, and CI does not simulate it: the camera driver may
start, but no frame arrives, so a capture waits or fails. Do not make the
scenario wait for a picture. The boards are the ESP32-CAM, the ESP32-S3-EYE,
the XIAO ESP32S3 Sense, the DFRobot FireBeetle 2 ESP32-S3, the DFRobot Romeo
ESP32-S3 and the UNIHIKER K10.

### wire_no_pin

A wire ends at a pin that its part does not have, usually a typo such as
`uno:22` or `led1:X`. The run goes on without that wire, so the part it was
meant for stays off or a read never changes. The message names each end.
Correct it in `diagram.json`; the pin names of every part are in the
[parts reference](/docs/parts/overview/).

### world_not_simulated

The project has a World (`world.html`), and CI does not simulate it. The
firmware runs with no world around it, and the sensors the World feeds stay
at rest. Test what the firmware does on its own.

### cli_outdated

The velxio-cli that started the run is older than the oldest release the
service supports. It still runs. Install the current one with the line for
your system on [Install velxio-cli](/docs/ci/install/).

### serial_truncated

The firmware printed more than 4 MiB of serial output in one run. The rest
is not sent to the CLI; the run keeps matching it, so `wait-serial`,
`--expect-text` and `--fail-text` still work.

### serial_dropped

The CLI could not keep up with the serial output and some of it was not
shown (a slow connection, a terminal that blocks). Expectations are checked
on the runner and are not affected.
