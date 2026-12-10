---
title: Install velxio-cli
description: Install the Velxio CI command line on Windows, macOS and Linux, what the installer does to your PATH, what to click when the system blocks an unsigned binary, and how to upgrade or pin a version.
sidebar:
  order: 2.3
---

`velxio-cli` is one binary with nothing to install beside it. The installer
downloads it from the
[releases page](https://github.com/velxio/velxio-cli/releases), checks it
against the release's `SHA256SUMS` and puts it where your terminal finds it.

| System  | Builds                  |
| ------- | ----------------------- |
| Windows | x64                     |
| macOS   | Apple silicon and Intel |
| Linux   | x64 and arm64           |

The latest release is named on the [releases page of these docs](/docs/ci/changelog/).

## Windows

In PowerShell:

```powershell
irm https://velxio.dev/ci/install.ps1 | iex
velxio-cli version
```

The installer puts `velxio-cli.exe` in `%USERPROFILE%\.velxio\bin` and adds
that folder to your user `PATH`, and to the window you ran it in. So
`velxio-cli version` works on the next line, in the same window, and in
every terminal you open afterwards. A terminal that was already open before
the install does not see the change: close it and open a new one.

It needs no administrator rights, and it leaves the settings of your
PowerShell session as they were.
To install without touching any `PATH`, set `$env:VELXIO_CLI_NO_MODIFY_PATH = '1'`
before the line.

### If Windows blocks it

The binaries are not signed. Installed with the line above, the file is
downloaded by PowerShell, which does not mark it as coming from the
internet, so it normally starts with no prompt.

A `.zip` or `.exe` you download with a browser is marked, and the first
start shows **Windows protected your PC** (Microsoft Defender SmartScreen):

1. Click **More info**.
2. Check that the app is `velxio-cli.exe`, then click **Run anyway**.

To remove the mark before you start it, unblock the file once:

```powershell
Unblock-File .\velxio-cli.exe
```

Check what you downloaded against the `SHA256SUMS` file of the same release
first:

```powershell
(Get-FileHash -Algorithm SHA256 .\velxio-cli_v0.2.4_Windows_64bit.zip).Hash
```

## macOS

```bash
curl -fsSL https://velxio.dev/ci/install.sh | sh
velxio-cli version
```

The installer is the same script as on Linux, and it treats your `PATH` the
same way: see [Linux](#linux) for where the binary goes.

### If macOS blocks it

The binaries are not signed with an Apple Developer ID. Installed with the
line above, the file is downloaded by `curl`, which does not put it in
quarantine, so Gatekeeper does not stop it.

A binary you download with a browser is quarantined, and the first start
shows **"velxio-cli" Not Opened: Apple could not verify "velxio-cli" is free
of malware** (the wording varies with the macOS version). Click **Done**,
not Move to Trash, then either:

- open **System Settings**, **Privacy & Security**, scroll to the line about
  `velxio-cli`, click **Open Anyway** and confirm; or
- take the quarantine mark off in a terminal:

  ```bash
  xattr -d com.apple.quarantine ./velxio-cli
  chmod +x ./velxio-cli
  ```

Check what you downloaded against the `SHA256SUMS` file of the same release
first: `shasum -a 256 <file>`.

## Linux

```bash
curl -fsSL https://velxio.dev/ci/install.sh | sh
velxio-cli version
```

The binary always goes to `~/.velxio/bin`, so a pipeline can call
`~/.velxio/bin/velxio-cli` without touching `PATH`. What else happens depends
on your `PATH`:

- **`~/.local/bin`, `~/bin` or `/usr/local/bin` is on your `PATH`** and you
  can write to it (`~/.local/bin` is, on most desktop distributions once the
  folder exists): the installer links `velxio-cli` from the first of them,
  and `velxio-cli version` works at once.
- **Otherwise** the installer prints the one line that adds `~/.velxio/bin`
  to the `PATH` of this terminal:

  ```bash
  export PATH="$HOME/.velxio/bin:$PATH"
  ```

  Run it, and `velxio-cli version` works. A new terminal will not have it
  unless you ask the installer to write the line into your shell's startup
  file:

  ```bash
  curl -fsSL https://velxio.dev/ci/install.sh | sh -s -- --modify-path
  ```

The installer never edits a startup file without `--modify-path`.

In a CI job, add the folder to the job's path instead, or use the
[GitHub Action](/docs/ci/github-action/), which installs the CLI for you.

## Upgrade, or pin a version

Run the install line again: it replaces the binary with the latest release.
`velxio-cli version` prints what you have.

To install one version, name it:

```bash
curl -fsSL https://velxio.dev/ci/install.sh | VELXIO_CLI_VERSION=v0.2.4 sh
```

```powershell
$env:VELXIO_CLI_VERSION = 'v0.2.4'; irm https://velxio.dev/ci/install.ps1 | iex
```

`VELXIO_CLI_BIN_DIR` names another folder to install into, on every system.

## Check a download yourself

Every release carries a `SHA256SUMS` file, which the installers check, and
a build provenance attestation:

```bash
gh attestation verify velxio-cli_v0.2.4_Linux_64bit --repo velxio/velxio-cli
```

## Use 0.2.3 or later

**velxio-cli 0.2.2 and earlier read `.env` and `bunfig.toml` from the
directory you start them in.** A project you did not write could use that to
send your token to another server, or to run its own code inside the CLI.
0.2.3 and later read neither file.

- Install again with the line for your system, and check that
  `velxio-cli version` prints 0.2.3 or later.
- If you kept `VELXIO_CLI_TOKEN` in a `.env` file, it is no longer picked
  up: export it in your shell, or set it as a secret of your CI job.
- If you ran an older version inside a cloned or shared project, open
  [your CI tokens](https://velxio.dev/account/ci), look at each token's last
  use and address, and revoke any you do not recognize.
- Until you upgrade, start the CLI from a directory you trust and name the
  project as an argument: `cd ~ && velxio-cli run path/to/project`.

[The advisory](https://github.com/velxio/velxio-cli/security/advisories/GHSA-wrmf-7797-gh5q)
has the details.

## Next

[Sign in and run a first test](/docs/ci/quickstart/#2-sign-in).
