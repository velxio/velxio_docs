---
title: Exit codes
description: What velxio-cli returns to your job, what each code means, and what it costs in minutes.
sidebar:
  order: 6
---

The exit code is the contract between Velxio CI and your job. It is stable;
scripts may rely on it.

| code  | meaning |
| ----- | ------- |
| `0`   | **Passed.** `--expect-text` matched, the scenario finished, or the only thing asked for was a screenshot and it was taken. |
| `1`   | **Failed.** `--fail-text` appeared, an `expect-pin` did not match, a step failed, or the guest crashed. |
| `2`   | **Config.** A usage or lint error, or the server refused the run before it started. Nothing was billed. |
| `3`   | **Auth.** The token is missing, malformed, unknown, revoked or expired; or the plan is not entitled to CI. |
| `4`   | **Quota.** No CI minutes left this month, the month's allowance of unbilled runner time is used up, or too many of your jobs are already waiting. Nothing was billed. |
| `5`   | **A fault on our side, or a lost connection.** The simulator stopped, the browser that runs it crashed, the runner was lost, the service restarted or was too busy, the board never started, or the connection dropped. An ending on our side is never billed; most of these are worth one more try. |
| `42`  | **The budget ran out.** The simulated-time budget was reached before the expectation was met. Change it with `--timeout-exit-code`. |
| `43`  | **The wall limit.** The run was still going when it reached the longest wall time a run may take. Not a failed test, not a fault of the service, and not billed. See [How long a run takes](/docs/ci/speed/). |
| `130` | **Ctrl-C.** The CLI cancels the run, waits up to 5 s for the final report and exits. |

`--timeout-exit-code 0` turns the budget into a normal ending, which is how
you say "run for N simulated seconds and give me the serial":

```bash
velxio-cli run --timeout 5000 --timeout-exit-code 0 --serial-log-file serial.log .
```

### 5 is not "try again for ever"

Exit 5 means the run gave no verdict about your firmware and the cause was
not your test: something on our side, or the connection between the CLI and
the service. One retry is reasonable for every reason under it. What it
does not mean is "retry until green": a run that ends 5 twice in the same
place is something to send us (the run id is on the last line). Each reason
has its own entry in [Troubleshooting](/docs/ci/troubleshooting/), with
whether a retry helps.

A refusal that carries a wait says so: `server_restarting` (an update is
being installed, run again in about three minutes) and `rate_limited`.

### 42 and 43 are the two ways of running out of time

- **42** is simulated time: your firmware ran for the whole `--timeout` and
  the expectation never came. It is billed, like any run that finished.
- **43** is wall time: the simulation of your firmware was so slow that the
  budget did not fit in the longest time a run may hold a runner (30 seconds
  plus 40 times the `--timeout`, at most 30 minutes on No AI and Maker and
  60 on Pro). It is not billed.

`--timeout-exit-code` changes 42 only. A run cut at the wall limit never
turns green through it, because it did not run the simulated seconds you
asked for.

## Status and reason

The last line of a run names both:

```
FAIL (expect_pin_mismatch) in 0.60 s simulated (2.9 s wall) · billed 1 s · exit 1
```

| status      | reasons |
| ----------- | ------- |
| `passed`    | `plan_complete`, `expect_text`, `screenshots_done` |
| `failed`    | `fail_text`, `expect_pin_mismatch`, `pin_not_connected`, `pin_unknown`, `control_unknown`, `step_failed`, `screenshot_mismatch`, `guest_crash` |
| `timeout`   | `budget_reached` |
| `limit`     | `wall_limit` |
| `error`     | `engine_stalled`, `engine_failed`, `renderer_crash`, `page_load_failed`, `load_failed`, `runner_lost`, `no_runner`, `server_restart`, `server_error` |
| `cancelled` | `user`, `client_disconnected`, `superseded` |
| `lost`      | `heartbeat`, `api_restart` |
| `rejected`  | the refusal's code: `firmware_format_mismatch`, `board_not_launched`, `unknown_board_type`, `no_sim_clock`, or a refusal of the upload or of the line |

Every reason, and every refusal code below, has an entry of the same name in
[Troubleshooting](/docs/ci/troubleshooting/): what happened, whether it was
billed, whether running it again helps, and what to change.

The last line of a run at the wall limit starts with `LIMIT (wall_limit)`
on velxio-cli 0.2.4 and later. 0.2.3 and earlier do not know the `limit`
status: they print `ERROR (wall_limit)` with the same sentence and still
exit 43.

`screenshot_mismatch` is reserved: screenshot comparison is not implemented
yet, so a `compare-with` never fails a run today. See
[Scenarios](/docs/ci/scenarios/).

With `--json` every line is an object and the last one carries all of it:

```json
{
  "t": "end",
  "status": "failed",
  "reason": "expect_pin_mismatch",
  "exit_code": 1
}
```

In GitHub Actions the same values arrive as the `status` and `sim_time_ms`
outputs of the [action](/docs/ci/github-action/). `status` can be `limit`.

## Why a run was refused (exit 2)

These come back before anything is billed, each with the offending name in
the message. Most come before the run starts. Four can also come after it
was accepted, when the runner loads the firmware: `firmware_format_mismatch`,
`board_not_launched`, `unknown_board_type` and `no_sim_clock`. The CLI exits
2 all the same, nothing is billed, and the run is listed on
[velxio.dev/account/ci](https://velxio.dev/account/ci) as `rejected` with
the code.

| code                                                                          | what to fix                                                                                                                |
| ----------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| `unknown_board_type`                                                          | the board is not a Velxio kind or a board type CI knows. `velxio-cli boards`.                                              |
| `board_not_supported_in_ci`                                                   | Velxio has no CI simulation for that board yet; the message says what the board waits for. See the [board table](/docs/ci/boards/). |
| `board_not_launched`                                                          | the board exists but is not available to run.                                                                              |
| `unsupported_part`                                                            | a part in the diagram cannot be simulated; the ids are listed.                                                             |
| `firmware_format_mismatch`                                                    | the image is not for that chip - an ESP32-C3 image on an `esp32-s3` board, say.                                            |
| `firmware_too_large`, `bundle_too_large`, `blob_missing`, `blob_sha_mismatch` | over a size cap, or an upload that did not arrive intact.                                                                  |
| `scenario_invalid`                                                            | a step is unknown or a field is missing or unparseable.                                                                    |
| `scenario_part_missing`                                                       | a step names a `part-id` the circuit does not have.                                                                        |
| `feature_unsupported`                                                         | something CI does not do: `language = "micropython"`, a `[[chip]]`, a touch step, a MakeCode or CODAL `.hex` on a micro:bit. |
| `no_sim_clock`                                                                | that board has no readable simulated clock, so nothing could be billed by simulated time.                                  |
| `too_many_parts`, `bad_request`                                               | over the circuit limits, or a malformed request.                                                                           |

Exit 4 is `quota_exhausted` (the message carries the reset date) or
`concurrency`. Exit 5 is `rate_limited`, `ci_disabled`, `server_restarting`
or `server_error`.

A second job on a plan that runs one at a time is **not** refused: it waits
for the first to finish, up to 10 minutes, and the CLI shows its place in
the line. `concurrency` is only what you get when that line is already full
for your account, or when your own earlier job was still running after the
10 minutes. From version 0.2.5 the CLI waits and tries again before it gives
up, for `concurrency`, `rate_limited` and `server_restarting`: up to 30
minutes, or what `--queue-timeout <seconds>` says (0 fails at once).

Run `velxio-cli lint .` first: it catches most exit-2 causes locally, with
no token and no network.

## What each ending costs

Minutes are **simulated** time, rounded up to whole seconds, and never more
than the budget the run reserved. You pay for runs that gave you an answer;
nothing we end or lose is charged.

| ending | exit | billed |
| ------ | ---- | ------ |
| Refused before it started | 2, 3, 4, 5 | nothing: the run never reached a runner |
| Refused after it was accepted (`rejected`) | 2, 4, 5 | nothing |
| Waited for a runner and none came, or the board never started | 5 | nothing |
| `passed`, `failed` | 0, 1 | the simulated seconds that elapsed |
| `timeout` (the budget ran out) | 42 | the simulated seconds that elapsed, which is the budget |
| `limit` (the wall limit) | 43 | nothing |
| Ctrl-C | 130 | the simulated seconds up to the cancellation; nothing if the run had already warned that its budget would not fit |
| The CLI went away before the run started (a killed job, a dropped connection on your side) | 5 | nothing: the run is cancelled, `client_disconnected`, and its place in the line is freed |
| The CLI went away while the run was running | 5 | the run goes on until it ends on our side and is billed as that ending, or until you start another run on the account, which takes its place (`superseded`, billed the simulated seconds it ran); the result is on [velxio.dev/account/ci](https://velxio.dev/account/ci) |
| An ending on our side: the simulator stopped, a crash, a lost runner, a restart, a server error | 5 | nothing |

So that unbilled endings cannot be farmed, each plan has a monthly allowance
of **runner time** spent on runs that billed nothing and gave no verdict: 10
hours on No AI and Maker, 40 hours on Pro. A run at the wall limit, a stall,
a crash, a firmware the runner refused while loading it (`rejected`) and a
cancel after the slow-run warning count toward it, each for at
most the plan's longest wall time (30 or 60 minutes). A restart of ours
never counts. Past the allowance, new runs are refused with
`quota_exhausted` (exit 4) until the first of the next month, UTC; your CI
minutes are not touched.

Your balance and every run's status, simulated time, billed seconds and exit
code are at [velxio.dev/account/ci](https://velxio.dev/account/ci).
