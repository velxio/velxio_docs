---
title: CI quickstart
description: From nothing to a passing run on a simulated Arduino Uno, then your own firmware. Install the CLI, sign in, run an example, write two files.
sidebar:
  order: 2
---

You need two things:

- **A Velxio account on a plan with CI minutes: No AI, Maker or Pro.** The
  free plan has none. [Pricing](https://velxio.dev/pricing?from=ci).
- **A compiled firmware.** The simulator never compiles anything here: it
  boots the file your toolchain produced. The first run below uses one that
  is already built, so you can start without a toolchain. If your project
  lives in the Velxio editor, [the editor exports one](#from-the-velxio-editor).

A CI run is offline: the simulated board has no network.

## 1. Install the CLI

**macOS and Linux**

```bash
curl -fsSL https://velxio.dev/ci/install.sh | sh
```

It installs a single binary in `~/.velxio/bin`. When `~/.local/bin`, `~/bin`
or `/usr/local/bin` is on your `PATH`, it links the command from there and it
works at once; otherwise the installer prints the one line that adds
`~/.velxio/bin` to your `PATH`:

```bash
export PATH="$HOME/.velxio/bin:$PATH"
```

**Windows (PowerShell)**

```powershell
irm https://velxio.dev/ci/install.ps1 | iex
```

It installs `velxio-cli.exe` in `%USERPROFILE%\.velxio\bin` and adds that
folder to your `PATH`, in the window you ran it in too.

Check it, in the same terminal:

```bash
velxio-cli version
```

[Install velxio-cli](/docs/ci/install/) has the details for each system:
what to click when Windows or macOS blocks a binary you downloaded yourself,
how to keep the `PATH` change on Linux, how to upgrade or pin a version.
[Releases](/docs/ci/changelog/) names the latest one.

:::caution
**Use 0.2.3 or later.** velxio-cli 0.2.2 and earlier read `.env` and
`bunfig.toml` from the directory you start them in, so a project you did
not write could send your token to another server or run its own code.
0.2.3 reads neither file: install it again with the line above and check
that `velxio-cli version` prints 0.2.3 or later. Until you do, start the CLI from a
directory you trust and name the project as an argument
(`cd ~ && velxio-cli run path/to/project`). If you ran an older version
inside a cloned or shared project, open
[your CI tokens](https://velxio.dev/account/ci), look at each token's last
use and address, and revoke any you do not recognize.
[The advisory](https://github.com/velxio/velxio-cli/security/advisories/GHSA-wrmf-7797-gh5q)
has the details.
:::

## 2. Sign in

```bash
velxio-cli login
```

It prints a short code, opens your browser and waits. The page asks for the
last four characters of the code your terminal shows, so only someone who can
see your terminal can approve it. Approve the request and the CLI stores what
it is given, so you never handle a token on your own machine.

```
code     7XJ6-33M5
approve  https://velxio.dev/account/ci/device?code=7XJ6
waiting for approval of 7XJ6-33M5 (the code expires in 10 min)
signed in as velxio-cli on laptop
```

The page shows what is asking, from which machine and for what, before you
approve anything:

![The browser page that approves a CLI sign-in: it names the tool, the machine it runs on and what it is asking for, with Approve and Deny buttons](../../../assets/docs/ci/device-approve.png)

A CI job has no browser, so it carries one secret instead. The same flow
mints it, named after the repository that will hold it:

```bash
velxio-cli login --ci --name "my-firmware"
```

That one prints the token once. Store it as a repository secret (in GitHub:
Settings, Secrets and variables, Actions) and never in the repository itself.
Both kinds appear at [velxio.dev/account/ci](https://velxio.dev/account/ci),
where you can revoke either. A `velxio-cli login` sign-in lasts 90 days, then
the CLI asks you to run `velxio-cli login` again; a `--ci` token, or one made
on the account page, lasts a year. Changing your password ends every 90-day
sign-in and leaves the CI tokens as they are.

## 3. A first run, on an Arduino Uno

The [examples repository](https://github.com/velxio/velxio-ci-examples)
holds small projects with their firmware already compiled. `blink-uno` is an
Uno that prints `READY` and blinks pin 13:

```bash
git clone https://github.com/velxio/velxio-ci-examples
cd velxio-ci-examples/blink-uno
velxio-cli run --scenario test.yaml .
```

The board boots, the serial output appears as it happens, each step of the
scenario is reported, and the last line is the verdict:

```
ok   wait-serial "READY" at 0.130 s
ok   delay 600 ms at 0.730 s
ok   expect-pin uno:13 expected 1 at 0.730 s
...
PASS in 1.33 s simulated (4.4 s wall) · billed 2 s · exit 0
```

**How long it takes.** A run like this one is done in 5 to 15 seconds of
wall clock, most of it starting the simulator. You are billed for the
simulated time only, rounded up to whole seconds. A run that goes on prints
a progress line every 15 seconds; see
[How long a run takes](/docs/ci/speed/).

## 4. Your own project

Two files next to your firmware. `velxio-cli init` writes a starting pair
for an Arduino Uno (`velxio-cli init --board esp32-s3` for another board),
or write them by hand:

```toml
# velxio.toml
[velxio]
version = 1
board = "arduino-uno"
firmware = "build/blink.ino.hex"
```

`firmware` is the file your build produced, relative to `velxio.toml`. With
arduino-cli and a sketch in `blink/`, that is:

```bash
arduino-cli compile -b arduino:avr:uno --output-dir build blink
# writes build/blink.ino.hex
```

For an ESP32, a Pico, an STM32, a XIAO or a micro:bit, the file to give and the
build command are in [Which file do I give CI](/docs/ci/firmware/). Read it before
your first ESP32 run: on some of those boards a firmware that works on your
desk can run here and print nothing, for reasons that page lists.

`diagram.json` is the circuit, in Wokwi's format, so an existing diagram
works as it is:

```json
{
  "version": 1,
  "author": "Velxio",
  "editor": "wokwi",
  "parts": [
    { "type": "wokwi-arduino-uno", "id": "uno", "top": 0, "left": 0, "attrs": {} },
    { "type": "wokwi-resistor", "id": "r1", "top": 120, "left": 180, "attrs": { "value": "220" } },
    { "type": "wokwi-led", "id": "led1", "top": 120, "left": 260, "attrs": { "color": "red" } }
  ],
  "connections": [
    ["uno:13", "r1:1", "green", ["v0"]],
    ["r1:2", "led1:A", "green", ["v0"]],
    ["led1:C", "uno:GND.1", "black", ["v0"]]
  ]
}
```

Check the two files before you spend a run:

```bash
velxio-cli lint .
```

### A pass needs something to wait for

A run passes when what you asked for happened. Ask for it in one of two
ways:

```bash
# the run passes as soon as this text appears on the serial port
velxio-cli run --expect-text "READY" --timeout 10000 .

# or: a scenario, when one line of serial is not enough
velxio-cli run --scenario test.yaml --timeout 10000 .
```

`--timeout` is the budget, in simulated milliseconds: the most simulated
time the run may use. With `--expect-text` the command exits 0 the moment
the text shows up, and 42 when the budget runs out without it.

**Without `--expect-text` and without a scenario there is nothing to pass:**
the firmware runs for the whole budget and the command exits 42. That is
useful to read what a firmware prints
(`velxio-cli run --timeout 5000 --timeout-exit-code 0 .`), and it is not a
test.

A [scenario](/docs/ci/scenarios/) can also press a button, set a sensor and
check a pin.

## From the Velxio editor

If the project was made in the Velxio editor, you do not need a toolchain.
Run it once in the editor, then press **Export for CI** in the header of the
serial monitor. It downloads a `.zip` with the `velxio.toml`, the circuit,
the firmware the editor's simulator ran, a `test.yaml` that waits for the
first line your sketch printed, and a GitHub Actions workflow. Unpack it, and
in that folder sign in once and run the test with the budget the dialog
showed (15 simulated seconds unless you changed it):

```bash
velxio-cli login
velxio-cli run --timeout 15000
```

Details and limits: [From the Velxio editor](/docs/ci/firmware/#from-the-velxio-editor).

## 5. Put it in CI

```yaml
- name: Test with Velxio
  uses: velxio/velxio-ci-action@v1
  with:
    token: ${{ secrets.VELXIO_CLI_TOKEN }}
    path: firmware/blink
    timeout: 10000
    expect_text: "READY"
```

Compile in an earlier step; this one only runs what you built. The whole
workflow is in [GitHub Actions](/docs/ci/github-action/).

## When it does not work

A run that fails, errs or hits its limit names a reason code on its last
line, and so does every refusal; a `PASS` and a `TIMEOUT` name none, and an
expired sign-in says so in a sentence. Each code has an entry in
[Troubleshooting](/docs/ci/troubleshooting/).

- **`exit 2` before anything ran.** A configuration problem: the board is not
  one Velxio CI runs, the firmware does not match the board, or the scenario
  has a step naming a part your diagram does not have. Nothing was billed.
  `velxio-cli lint .` finds most of these with no token and no network.
- **`exit 3`.** The token is missing, revoked, expired or belongs to a plan
  without CI. CI comes with No AI, Maker and Pro. (velxio-cli 0.2.3 and
  earlier say "Maker plan or above" here; No AI is included.)
- **`exit 4`.** No minutes left this month; the message carries the reset
  date. A second job on a plan that runs one at a time is not an error: it
  waits for the first to finish, up to 10 minutes.
- **`exit 5`.** Something went wrong on our side: the run gave no verdict
  about your firmware, and it was not billed. Run it again once. If the
  message says the service is restarting for an update, wait about three
  minutes first. If it happens twice, the reason code has an entry in
  [Troubleshooting](/docs/ci/troubleshooting/), and we want the run id. A
  connection that dropped on your side (the network, or a job timeout of
  your CI system) also exits 5. A run that had not started is cancelled and
  not billed; a run that was running goes on until it ends on our side, and
  is billed as that ending, or until you start another run, which takes its
  place. Its result is on
  [velxio.dev/account/ci](https://velxio.dev/account/ci).
- **`exit 42`: the text never arrives.** Run without any expectation
  (`velxio-cli run --timeout 5000 --timeout-exit-code 0 .`) to read what the
  firmware actually prints. If it prints nothing at all, see
  [when a correct firmware prints nothing](/docs/ci/firmware/#when-a-correct-firmware-prints-nothing).
  Raise `--timeout` only when the firmware needs more simulated time.
- **`exit 43`: the run reached its wall limit.** The firmware simulates too
  slowly for its budget to fit in the time a run may take. Nothing was
  billed, and running it again as it is gives the same result:
  [How long a run takes](/docs/ci/speed/) says what to change.
