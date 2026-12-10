---
title: velxio-cli releases
description: The latest velxio-cli release, what changed in each version, and what to do when you upgrade.
sidebar:
  order: 8
  label: Releases
---

**The latest release is velxio-cli 0.2.4.** `velxio-cli version` prints the
one you have; [install it again](/docs/ci/install/#upgrade-or-pin-a-version)
to get the latest.

The full text of every release, with its binaries and checksums, is on
[GitHub](https://github.com/velxio/velxio-cli/releases). A published release
is never rebuilt: a fault in one is fixed by the next version.

## 0.2.4

**Boards.**

- `run`, `lint` and `init` ask the server's board list before they refuse a
  board the built-in list does not run. A board that is ready on the server
  is checked and sent; one that is planned is refused with the server's
  reason. So a board added to [the board table](/docs/ci/boards/) needs no
  new CLI. `lint --offline` never asks.
- ESP32-C5 boards (`esp-sensairshuttle`) take firmware.
- A board on a chip this build does not know is refused with
  `unknown_esp_target` and "upgrade the CLI".

**Endings and the connection.**

- A run that reaches the wall-clock limit ends with `LIMIT (wall_limit)` and
  [exit code 43](/docs/ci/exit-codes/). `--timeout-exit-code` does not
  change it.
- The CLI gives up after 20 seconds, with exit 5, when a server accepts the
  connection and never answers.
- A run that ends without a status exits 5.

**Output.**

- `-q` keeps the final verdict line (PASS, FAIL, TIMEOUT, LIMIT or ERROR,
  with the run URL) on stderr; stdout still carries only serial output.
- Hints print full URLs.
- When the plan has no CI, the message names the plans that include it: No
  AI, Maker or Pro.

**Project files.**

- `velxio.toml`, `wokwi.toml`, `diagram.json`, `.vlx` and scenario files
  saved with a byte order mark, or as UTF-16 with one (Notepad, Windows
  PowerShell 5.1), parse.
- A path written with backslashes inside double quotes
  (`"build\firmware.hex"`) is refused with "use forward slashes or single
  quotes".
- A `.vlx` project with more than one board is refused at lint and run
  (exit 2, `multi_board`).
- A `velxio.toml` whose `board` is not the first board of its Wokwi diagram
  is refused: only the first board of a Wokwi diagram is simulated.
- An unknown table in `velxio.toml`, or a key written above `[velxio]`, is
  named in a warning.

## 0.2.3

**Security: velxio-cli no longer reads `.env` or `bunfig.toml` from the
directory you run it in.** 0.2.2 and earlier did, so a project you ran the
CLI in could send your token to another server, overwrite a file of yours,
or run its own code inside velxio-cli. What to do is on the install page:
[Use 0.2.3 or later](/docs/ci/install/#use-023-or-later).

Also in this release:

- The built-in board list (used by `lint`, `init` and `boards --offline`) is
  the server's list on the day of the release.
- Releases are built once, tested on Linux (x64 and arm64), macOS (Apple
  silicon and Intel) and Windows (x64) before they are published, and carry
  a build provenance attestation.

## Earlier versions

0.2.2 and earlier are on the
[GitHub releases page](https://github.com/velxio/velxio-cli/releases). Do
not use them: see [Use 0.2.3 or later](/docs/ci/install/#use-023-or-later).
