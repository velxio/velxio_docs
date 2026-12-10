---
title: velxio.toml
description: The project file Velxio CI reads - board, firmware, circuit and scenario - with the boards CI runs today and how every path resolves.
sidebar:
  order: 3
---

`velxio.toml` tells the CLI what to run: which board, which compiled
firmware, which circuit, and which scenario. It sits in the directory you
point the CLI at. Every path in it is relative to the file itself, and
forward slashes work on every OS.

```toml
[velxio]
version = 1                      # required
board = "esp32-s3"               # Velxio board kind
firmware = "build/app.bin"       # .hex | .bin | .uf2 | merged ESP32 image
diagram = "diagram.json"         # Wokwi-format circuit (the default when present)
scenario = "test.yaml"           # default scenario; --scenario overrides it
```

`velxio-cli init --board arduino-uno` writes a starting `velxio.toml` and a
`diagram.json` with one board in it.

## Keys

| key            | meaning                                                                                                                                      |
| -------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `version`      | must be `1`.                                                                                                                                 |
| `board`        | the Velxio board kind (table below). Optional when the diagram or the `.vlx` already names the board; when both are present they must agree. |
| `firmware`     | the compiled image: `.hex`, `.bin`, `.uf2`, or a merged ESP32 flash image. [Which file each toolchain leaves](/docs/ci/firmware/).           |
| `flasher_args` | an ESP-IDF `build/flasher_args.json` instead of `firmware`. The two are mutually exclusive.                                                  |
| `elf`          | an ELF used when `firmware` is absent. Converted for AVR and RP2040 boards.                                                                  |
| `diagram`      | the circuit, in Wokwi's `diagram.json` format.                                                                                               |
| `project`      | a Velxio `.vlx` project export. Wins over `diagram`.                                                                                         |
| `scenario`     | the scenario YAML to run by default. See [Scenarios](/docs/ci/scenarios/).                                                                   |
| `language`     | `arduino`, or leave it out. `micropython` is refused with exit 2 on every board: CI takes a firmware image, not a `main.py`. A micro:bit MicroPython `.hex` is such an image and needs no `language` key. See [MicroPython](/docs/ci/firmware/#micropython). |

Nothing is ignored in silence. A key the CLI does not know is a warning; a
feature that is not built yet fails the run with `feature_unsupported`
instead of quietly running a different project than the one you wrote.
`[[chip]]` (custom chips) is one of those: it is refused today, with the
source file named.

## Boards CI runs today

The server decides, not the CLI. [Boards in CI](/docs/ci/boards/) lists
every kind with its `diagram.json` type and the firmware it takes, what CI
reads of its serial output and its known limits, and the boards that are
planned with what each waits for.

`board` takes the kind, for example `board = "esp32-c6"`. In a
`diagram.json` any kind can be written `board-velxio-<kind>`, for example
`board-velxio-esp32-c6`; the boards with no Wokwi type of their own have no
other spelling.

`velxio-cli boards` prints the live list with each board's status, its
`diagram.json` types and the firmware formats it accepts.

On the micro:bit boards the firmware is a MicroPython `.hex`, the kind
python.microbit.org saves: its own `main.py` is what runs. That file is a
Universal Hex (V1 and V2 in one), which `velxio-cli` takes since 0.2.2; a
plain Intel HEX for the V2 works too. A MakeCode or CODAL `.hex` is not
supported and is refused with `feature_unsupported`.

:::caution
A board that runs in the editor and is not `ready` in CI is refused before
the run starts, with `board_not_supported_in_ci` and what the board waits
for. Nothing is billed, and no nearby board is silently substituted.
:::

No board has a network in CI. On the boards with a radio (the ESP32 family,
the Pico W and the other boards with WiFi) nothing the firmware sends
arrives, even when WiFi reports "connected", and the run carries a
`no_network` warning.

## How paths resolve

- **Config file:** `velxio.toml`, then `wokwi.toml`, then exactly one
  `*.vlx` in the directory. None of them is exit 2.
- **Circuit:** `--project-file`, then `[velxio] project`, then
  `--diagram-file`, then `[velxio] diagram`, then `diagram.json` next to
  the config file.
- **Firmware:** `--firmware`, then `--elf`, then `[velxio] firmware` or
  `flasher_args`, then `[velxio] elf`, then `[wokwi] firmware`, then
  `[wokwi] elf`.
- **Board:** `[velxio] board`, then the board part of the diagram (or the
  active board of the `.vlx`).

Relative paths given on the command line resolve against the project
directory, not against your shell's working directory.

## diagram.json

Wokwi's format, read as it is: `version: 1`, `parts` of
`{id, type, left, top, attrs, rotate, hide}` and `connections` of
`[from, to, color, path]`. The part ids in the diagram are the ids your
scenario steps use.

```json
{
  "version": 1,
  "parts": [
    {
      "type": "wokwi-arduino-uno",
      "id": "uno",
      "top": 0,
      "left": 0,
      "attrs": {}
    },
    {
      "type": "wokwi-resistor",
      "id": "r1",
      "top": -40,
      "left": 300,
      "attrs": { "value": "220" }
    },
    {
      "type": "wokwi-led",
      "id": "led1",
      "top": -100,
      "left": 420,
      "attrs": { "color": "red" }
    }
  ],
  "connections": [
    ["uno:13", "r1:1", "green", ["v0"]],
    ["r1:2", "led1:A", "green", ["v0"]],
    ["led1:C", "uno:GND.1", "black", ["v0"]]
  ]
}
```

Parts are the `wokwi-*` elements (`wokwi-led`, `wokwi-pushbutton`,
`wokwi-dht22`, and so on). A part type the CLI does not recognise is a
warning, not an error: the server decides, and parts it cannot simulate are
reported by id rather than dropped in silence.

## .vlx

A project exported from the Velxio editor (`format: "velxio-project"`,
`version: 1`) can be the circuit instead of a diagram. Put the single
`.vlx` in the directory, or name it with `project =` or `--project-file`.
The primary board of the export is the board of the run; the firmware still
comes from the toml or from `--firmware`.

## Limits

| what                       | cap                                                                                                |
| -------------------------- | -------------------------------------------------------------------------------------------------- |
| firmware per board         | 16 MiB                                                                                             |
| all uploaded files per run | 20 MiB                                                                                             |
| circuit                    | 300 parts, 2,000 wires                                                                             |
| scenario                   | 200 steps, 20 screenshots, 512 bytes per `wait-serial` text                                        |
| `--timeout`                | your plan's ceiling (5 min on No AI and Maker, 10 min on Pro), and never more than the minutes you have left |

A `--timeout` above the ceiling is not an error: it is clamped, and the run
reports a `timeout_clamped` warning with the budget it actually got.

`--timeout` is simulated time. The wall time of a run has its own limit: 30
seconds plus 40 times the budget, at most 30 minutes on No AI and Maker and
60 minutes on Pro. See [How long a run takes](/docs/ci/speed/).

## Check it before you spend minutes

```bash
velxio-cli lint .
```

`lint` needs no token and no network. It parses the toml, resolves every
path, checks the files exist and fit the caps, checks part ids are unique
and connections name existing parts, checks the board is one CI runs, checks
the firmware format matches the board family, and checks every scenario step
is known, has its fields, names existing parts and parses its durations.
Most `exit 2` failures are cheaper to find here.
