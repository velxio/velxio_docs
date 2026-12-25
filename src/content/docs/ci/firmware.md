---
title: Which file do I give CI
description: The firmware file each toolchain leaves for each board family, the exact build command and output path, the builds that run and print nothing, and how a project made in the Velxio editor reaches CI.
sidebar:
  order: 3.5
---

Velxio CI never compiles. It boots the firmware image you give it, on the
board named in `velxio.toml`. This page says which file that is for your
toolchain, and what to check when a firmware that works on your desk prints
nothing here.

Two things to know first:

- **Keep the build folder whole.** For an ESP32 the CLI needs the bootloader
  and the partition table that sit beside the application. Point `firmware`
  at the file inside the build output; do not copy one file out of it.
- **`velxio-cli lint .` reads the file** and tells you, with no token and no
  network, when it is not one the board takes.

## The short table

| Board family | Toolchain | Give CI |
| ------------ | --------- | ------- |
| Arduino Uno, Nano, Mega, ATtiny85 | arduino-cli, Arduino IDE | `build/<sketch>.ino.hex` |
| | PlatformIO | `.pio/build/<env>/firmware.hex` |
| ESP32, all chips | arduino-cli, Arduino IDE | `build/<sketch>.ino.bin`, with its `.bootloader.bin` and `.partitions.bin` beside it |
| | PlatformIO | `.pio/build/<env>/firmware.bin`, with `bootloader.bin` and `partitions.bin` beside it |
| | ESP-IDF | `flasher_args = "build/flasher_args.json"` |
| Raspberry Pi Pico and the RP2040, RP2350 boards | arduino-pico, Pico SDK, PlatformIO | the `.uf2`, the `.bin` or the `.elf` |
| XIAO nRF52840, SAMD21, RA4M1, MG24, nRF54L15 | arduino-cli, Arduino IDE | `build/<sketch>.ino.hex` |
| STM32: Blue Pill, Black Pill, Nucleo-64, Discovery and the other F1, F2 and F4 boards | arduino-cli, Arduino IDE | `build/<sketch>.ino.bin` or `build/<sketch>.ino.hex` |
| | PlatformIO | `.pio/build/<env>/firmware.bin` |
| | STM32CubeIDE | the `.bin` or the `.hex`, once the project writes one |
| BBC micro:bit V2 | python.microbit.org | the `.hex` it saves |

## Arduino AVR

```bash
arduino-cli core install arduino:avr
arduino-cli compile -b arduino:avr:uno --output-dir build sketch
```

```toml
[velxio]
version = 1
board = "arduino-uno"
firmware = "build/sketch.ino.hex"
```

The file is named after the sketch folder: a sketch in `blink/` leaves
`build/blink.ino.hex`. Use that one, not `blink.ino.with_bootloader.hex`.
The Arduino IDE writes the same file with **Sketch, Export Compiled Binary**,
into a `build/` folder inside the sketch. PlatformIO writes
`.pio/build/<env>/firmware.hex`. An AVR `.elf` works too: the CLI converts
it.

The board option is `arduino:avr:nano` for the Nano and `arduino:avr:mega`
for the Mega.

The **ATtiny85** has no hardware serial port, so there is no text to wait
for. Test it with `expect-pin` steps in a
[scenario](/docs/ci/scenarios/).

## ESP32

Every ESP32 board takes a **merged flash image**: bootloader, partition
table and application in one file. You do not have to make it yourself. The
CLI builds it from what your toolchain left, as long as the pieces are still
next to each other.

**arduino-cli and the Arduino IDE**

```bash
arduino-cli core install esp32:esp32
arduino-cli compile -b esp32:esp32:esp32s3 --output-dir build sketch
```

```toml
[velxio]
version = 1
board = "esp32-s3"
firmware = "build/sketch.ino.bin"
```

The CLI merges `sketch.ino.bin` with `sketch.ino.bootloader.bin` and
`sketch.ino.partitions.bin` from the same folder. If your core also wrote
`sketch.ino.merged.bin`, you can point `firmware` at that instead.

**PlatformIO**

```toml
firmware = ".pio/build/esp32dev/firmware.bin"
```

with `bootloader.bin` and `partitions.bin` beside it, where PlatformIO puts
them.

**ESP-IDF**

```toml
flasher_args = "build/flasher_args.json"
```

`idf.py build` writes that file; it lists every piece and its offset, and
the CLI follows it. `firmware = "build/<app>.bin"` works as well (the CLI
finds `bootloader/bootloader.bin` and
`partition_table/partition-table.bin`), and so does the output of
`idf.py merge-bin`.

What is refused, and why:

- **An application `.bin` alone,** copied out of its build folder: it has no
  bootloader and no partition table. The CLI says so and names
  `esptool.py merge_bin`.
- **An ESP32 `.elf`.** The CLI converts an ELF for the AVR, RP2040, RP2350
  and XIAO ARM boards only. If you come from Wokwi and pass `elf:` to the
  action, pass the `.bin` through `firmware:` instead.
- **An image for another chip:** an ESP32-C3 build on an `esp32-s3` board is
  `firmware_format_mismatch`.
- **A partition table that is not at 0x8000.** The default of every
  toolchain is; a custom offset is refused today.

Choose the board option that matches the Velxio kind: `esp32:esp32:esp32`
for `esp32`, `esp32s3` for `esp32-s3`, `esp32c3` for `esp32-c3`, `esp32c6`
for `esp32-c6`. The ESP32-C5 (`esp-sensairshuttle`) needs velxio-cli 0.2.4
or later.

## Raspberry Pi Pico, RP2040 and RP2350

```bash
arduino-cli core install rp2040:rp2040 \
  --additional-urls https://github.com/earlephilhower/arduino-pico/releases/download/global/package_rp2040_index.json
arduino-cli compile -b rp2040:rp2040:rpipico --output-dir build sketch
```

```toml
[velxio]
version = 1
board = "raspberry-pi-pico"
firmware = "build/sketch.ino.uf2"
```

The `.uf2`, the `.bin` and the `.elf` are all accepted, from arduino-pico,
the Pico SDK or PlatformIO.

**Plain `Serial` is read.** With arduino-pico, `Serial` is the USB console,
and CI reads it on the RP2040 boards (`raspberry-pi-pico`, `pi-pico-w`,
`xiao-rp2040`): a sketch that prints on `Serial` shows its output as it is,
with no change for CI. `Serial1`, the UART, works too, and so does UART
stdio of the Pico SDK (`pico_enable_stdio_uart(<target> 1)`).

What a sketch prints on `Serial` before the USB port is open is dropped by
the board itself, as on a real Pico with no terminal attached. CI opens the
port a few milliseconds after the USB starts, so a line printed at the very
start of `setup()` can be lost. If the first line matters (a `READY` that
`--expect-text` waits for, for instance), wait for the port first:

```cpp
void setup() {
  Serial.begin(115200);
  while (!Serial && millis() < 3000) {}  // the port opens; on a board with no terminal, go on after 3 s
  Serial.println("READY");
}
```

On the RP2350 boards the USB output of an arduino-pico build is shown too.
There, text sent with `write-serial` reaches the UART only, so a sketch that
reads its input from USB `Serial` does not see it.

A Pico sketch whose `loop()` never waits runs at about a tenth of real time
in simulation: see [How long a run takes](/docs/ci/speed/).

## XIAO ARM boards

```bash
arduino-cli compile -b Seeeduino:nrf52:xiaonRF52840Sense --output-dir build sketch
```

```toml
[velxio]
version = 1
board = "xiao-nrf52840-sense"
firmware = "build/sketch.ino.hex"
```

These boards take the Intel HEX. The `.elf` works too: the CLI converts it
to Intel HEX. A raw `.bin` is refused, and a `.uf2` is accepted for the
nRF52840 only.

## STM32 boards

```bash
arduino-cli core install STMicroelectronics:stm32 \
  --additional-urls https://github.com/stm32duino/BoardManagerFiles/raw/main/package_stmicroelectronics_index.json
arduino-cli compile -b STMicroelectronics:stm32:GenF1:pnum=BLUEPILL_F103C8 --output-dir build sketch
```

```toml
[velxio]
version = 1
board = "stm32-bluepill"
firmware = "build/sketch.ino.bin"
```

These boards take the `.bin`, which is what the flash holds from `0x08000000`
on, or the `.hex`. An `.elf` is refused for now: make the `.bin` of it with
`arm-none-eabi-objcopy -O binary firmware.elf firmware.bin`. In STM32CubeIDE,
**Project, Properties, C/C++ Build, Settings, MCU Post build outputs** has the
two boxes that write a `.bin` and a `.hex` with every build.

**The program has to start at `0x08000000`.** One that was linked to run
behind a bootloader is refused before the run starts, with
`firmware_format_mismatch`: build it without the bootloader's offset. So is
one built for a chip with more RAM than the board's, because its stack starts
where this chip has none, and a `.hex` that also writes the option bytes: CI
writes the flash only.

**CI reads the UART that `Serial` is on.** Which one that is depends on the
board:

| Boards | `Serial` |
| ------ | -------- |
| Blue Pill, Black Pill, Maple Mini, black F407VE and F407VG | USART1 |
| Nucleo-64, STM32F4 Discovery | USART2 |
| Feather STM32F405 | USART3 |
| Olimex H405, Netduino 2, Netduino Plus 2 | UART4 |

A program that opens USART1 and not the board's own is read on USART1.

On every board here but the Nucleos CI reads the USB port too: a build with
**USB support: CDC** (`usb=CDCgen`) prints `Serial` there, and from its first
text on CI reads the USB port in place of the UART. What it prints before the
port is open, about 0.15 s after the start of `setup()`, is lost, as on the real
board: wait with `while (!Serial && millis() < 3000) {}`. A Nucleo has no
connector for the chip's own USB: leave USB support at None there, the default.

**A fault ends the run.** When the program faults, the log names the cause and
the address at once. The run ends as
[`guest_crash`](/docs/ci/troubleshooting/#guest_crash) if the firmware has not
come out of the fault two simulated seconds later: a handler that prints a
report and resets the chip has that time, and a watchdog that is running is
left to do its work.

## BBC micro:bit V2

The firmware is a **MicroPython `.hex`**, the file
[python.microbit.org](https://python.microbit.org) saves: it carries the
interpreter and your `main.py` together, and `main.py` is what runs. The
Universal Hex that site writes (V1 and V2 in one file) needs velxio-cli
0.2.2 or later.

```toml
[velxio]
version = 1
board = "microbit-v2"
firmware = "microbit-program.hex"
```

A **MakeCode** hex, or any other CODAL C++ program, is not supported: the
run is refused with `feature_unsupported` and says so. `--allow-unsupported`
runs it anyway, and it may stay silent or run only in part.

## MicroPython

CI runs a firmware image. A micro:bit MicroPython `.hex` is one, because it
holds the interpreter and the program together. A `main.py` for a Pico or an
ESP32 is not, yet: `language = "micropython"` in `velxio.toml` is refused
with exit 2 on every board, the micro:bit included (leave the key out and
give the `.hex`). CircuitPython is not supported.

## When a correct firmware prints nothing

A run that ends `TIMEOUT` with no serial output at all is nearly always one
of these. None of them is a fault of the firmware on real hardware.

| What | Boards | What to do |
| ---- | ------ | ---------- |
| The console is on USB-Serial-JTAG ("USB CDC On Boot" in Arduino, `CONFIG_ESP_CONSOLE_USB_SERIAL_JTAG` in ESP-IDF) | `esp32-c3`, `aitewinrobot-esp32c3-supermini`, `esp-sensairshuttle` | Build with the console on UART0 (USB CDC On Boot disabled). On `xiao-esp32-c3` and `esp32-c3-lcdkit`, and on the S3, C6 and P4 boards, the USB-Serial-JTAG console is shown. |
| The console is the TinyUSB (USB-OTG) port | ESP32-S3 boards, the stock `arduino-nano-esp32` definition | Select the "Hardware CDC and JTAG" USB mode, or print on UART0. |
| The image declares more flash than the simulated board has | ESP32-C3, C5 and C6 (4 MB) | Build with a flash size of 4 MB. The run starts with a [`flash_size`](/docs/ci/troubleshooting/#flash_size) warning, and then NVS, Preferences and WiFi can fail. The other ESP32 boards have the flash that their image was built for. |
| The image is built for a newer chip revision | ESP32-P4 | The simulated P4 is revision 0: build with `CONFIG_ESP32P4_SELECTS_REV_LESS_V3=y`. |
| The firmware waits for the network before its first print | every board with a radio | CI has no network: a connection may never complete, and a request never gets an answer. Print first, or skip the network in the CI build. |
| The first line comes later than the budget | ESP32 | An ESP32 spends its first simulated second in the bootloader, and several with a large application. Give `--timeout` a few seconds of room. |
| `Serial` is the USB port ("USB support: CDC" in Arduino, `usb=CDCgen`) | the three STM32 Nucleos, which have no connector for it | Build with USB support set to None: `Serial` is then the board's UART. |
| The board has no serial port | ATtiny85 | Check pins with `expect-pin`. |

The baud rate is not on this list: CI reads the bytes the firmware writes,
whatever speed it set.

## The build the editor runs is not always the build you make

The Velxio editor compiles your sketch for the simulator, and on two
families that build differs from what your own toolchain produces:

| Family | The editor's build | Your toolchain's build |
| ------ | ------------------ | ---------------------- |
| RP2040, RP2350 | `Serial` is mapped to the UART; the RP2350 is built as RISC-V | `Serial` is USB; the RP2350 default is ARM |
| ESP32 (Arduino) | the loop task sleeps one tick after every `loop()`; WiFi network names are rewritten for the simulated access point | `loop()` runs back to back; your own network names |
| ESP32-P4 | built for chip revision 0 | the SDK default |

On AVR and STM32 boards the two are the same program. So "it runs in the editor" tells
you the circuit and the code are right; it does not tell you that the file
you built at home prints on the port CI reads. The table above is the list
of differences to check.

## From the Velxio editor

A project that lives in the editor has a circuit and source files, and the
editor has already compiled it. **Export for CI** hands you exactly that
build.

1. Open the project, press **Run** once and check the serial monitor shows
   what you expect. If you skip this, the dialog compiles the sketch for the
   simulator when you download, and the test only lets the board run for a
   second: there is no line yet to wait for.
2. In the serial monitor's header, press **Export for CI**. The dialog names
   the board, says whether it reuses the last build or compiles, proposes the
   first line the sketch printed as the text to wait for (edit it if you want
   another) and a budget of 15 simulated seconds, and downloads a `.zip`.
3. Unpack it. It holds everything a run needs:

   ```
   <project>/
     velxio.toml
     project.vlx
     firmware/<board>.hex | .bin | .merged.bin
     test.yaml
     .github/workflows/velxio-ci.yml
     README.md
   ```

4. In that folder, sign in once and run the test with the budget you chose
   (the dialog and the README show the exact line):

   ```bash
   velxio-cli login
   velxio-cli run --timeout 15000
   ```

   `velxio-cli lint .` checks the folder without a token and without a run.

5. For GitHub Actions, push the folder as a repository (or copy it into
   one; the README inside says what to move), and store a token as the
   repository secret `VELXIO_CLI_TOKEN`.

The firmware in the archive is the build the editor's simulator ran, not a
file to flash onto hardware. Export again after you change the sketch.

Export works for a project with **one board** that CI runs. A project with
two or more boards, a Raspberry Pi or UNIHIKER project and a MicroPython
project on a board other than the micro:bit are refused by the dialog, with
the reason. Every signed-in account can export; running the archive needs a
plan with CI minutes (No AI, Maker or Pro).

### By hand

If you would rather build the firmware yourself:

1. **File, Export project (.vlx)** saves the circuit and the sources.
2. Build the sketch with your own toolchain, as described above for your
   board, and read
   [the differences](#the-build-the-editor-runs-is-not-always-the-build-you-make).
3. Put the `.vlx`, the firmware and a `velxio.toml` in one folder:

   ```toml
   [velxio]
   version = 1
   board = "arduino-uno"
   project = "my-project.vlx"
   firmware = "build/sketch.ino.hex"
   ```

4. `velxio-cli lint .`, then
   `velxio-cli run --expect-text "<a line your sketch prints>" .`

## What CI does not simulate

No network, no Bluetooth, no SD card, no sound, no camera picture, no 3D
World and no custom chips. The list, with what each means for a test, is in
[How long a run takes](/docs/ci/speed/#what-a-ci-run-does-not-have).

The Raspberry Pi and UNIHIKER boards run in the editor but not in CI yet: a
run on one is refused before it starts, with what the board waits for.
