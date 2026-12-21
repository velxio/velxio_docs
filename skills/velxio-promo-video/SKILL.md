---
name: velxio-promo-video
description: Produce or update the Velxio promo/demo video (and product GIFs) by driving the REAL app with Playwright and post-producing with Remotion — screen take with visible cursor, zoom-ins on key clicks, captions, intro/outro cards. Use when asked to make/update a promo video, demo video, product animation, "video like the SaaS demo repos", a GIF of a flow, or to re-render after UI changes. Also the reference for WHY each trap workaround exists (starter modal, picker search, pin overlays, circuit verifier, cursor parking, camera math).
---

# Velxio promo video pipeline

Three phases, all in this repo (`velxio_docs`; `/home/dave/velxio_docs`
on the dev box):

1. **Record** — `scripts/promo-record.mjs` drives the real product on
   staging end-to-end (blank project -> pick ESP32 -> add 220R + LED ->
   rotate resistor -> wire by pin clicks -> write sketch -> Run -> LED
   blinks), with an injected visible cursor + click ripples. Every beat
   logs `{t, x, y, label}` to `scripts/promo-events.json`; raw video
   lands at `scripts/promo-raw.webm`.
2. **Beat grid** — `scripts/detect-beats.py` (librosa) turns the
   soundtrack into `promo/src/beats.json` (BPM, beats, kicks, snares).
3. **Post** — `promo/` is a Remotion project. `prepare.mjs` copies the
   take, trims the pre-modal boot, splices out the compile wait, and
   emits `src/data.json`. `src/Promo.tsx` renders the camera (zoom-ins
   centered on each beat, each punch SNAPPED to the nearest musical
   beat within 0.34 s), caption pills, a SOLID intro card, the
   velxio.dev outro, and the music track with fades.

## Commands

```bash
cd /home/dave/velxio_docs
VELXIO_SHOTS_EMAIL='s3-tester@moontero.com' VELXIO_SHOTS_PASSWORD='<see memory vstaging-test-user>' \
  node scripts/promo-record.mjs          # take (~2-4 min incl. compile)
python3 scripts/detect-beats.py promo/public/soundtrack.mp3 --fps 30 \
  --out promo/src/beats.json        # only when the track changes
cd promo && node prepare.mjs
CHROME=$(ls -d $HOME/.cache/ms-playwright/chromium-*/chrome-linux*/chrome | sort | tail -1)
npx remotion render src/index.ts promo out/velxio-demo.mp4 --codec h264 --browser-executable "$CHROME"
```

Published copy for GitHub viewing: `media/velxio-demo.mp4` (committed;
overwrite + push to update the same URL). `promo/out/` is gitignored.

## Review procedure (do NOT skip)

Sample frames AT THE BEAT TIMES from `promo/src/data.json` (`ct` field),
not at guessed times — beats move between takes:

```bash
ffmpeg -y -ss <ct> -i out/velxio-demo.mp4 -vframes 1 /tmp/beat.png
```

Check: intro readable, each zoom shows its subject uncut, captions match
what is on screen, cursor not covering what matters, final LED lit.

## Agent promo (cinematic, "Resin EDA" style) — 2026-10-08

A second promo in a different genre: dark stage, one headline per step
(white + accent phrase), and for each step a FLOATING CARD cut out of the
real take in perspective (the composer being typed into, the canvas while
parts land, the wiring, the code, the chat explaining, the serial monitor
at boot, the circuit alive, the follow-up request). Modelled on the Resin
EDA launch video (youtube JByTuaHHHGg, 71 s): no cursor on the cards, no
full-screen app, headlines carry the story.

```bash
# 1. take (velxio-prod, ~7-8 min, needs a PAID account; the agent builds a
#    DHT22 + SSD1306 weather station on an ESP32, then a follow-up adds big
#    digits and a red LED)
cd /home/dave/velxio-prod
VELXIO_SHOTS_EMAIL=<paid account email> VELXIO_SHOTS_PASSWORD=... \
  node scripts/capture-agent-promo.mjs [--prompt ...] [--follow ...] [--no-follow] [--dry]
# -> out/agent-promo/{agent-raw.webm,agent-promo.json,frame-start.png,frame-end.png}

# 2. scene plan + assets (velxio_docs/promo)
cd /home/dave/velxio_docs/promo
node prepare-agent.mjs [--take /home/dave/velxio-prod/out/agent-promo] \
  [--live-start <take s>] [--steer-start <take s>]
# -> src/agent-data.json, public/agent/{agent-raw.webm,logo.svg,boards/*}

# 3. render (composition "agent", 1920x1080)
CHROME=$(ls -d $HOME/.cache/ms-playwright/chromium-*/chrome-linux*/chrome | sort | tail -1)
npx remotion render src/index.ts agent out/velxio-agent-promo.mp4 --codec h264 --browser-executable "$CHROME"
```

Review: `npx remotion still src/index.ts agent /tmp/x.png --frame N` for one
frame per scene (`prepare-agent.mjs` prints each scene's start), and ffmpeg
stills of the raw take at the mark times. Look at every card: a crop that
drifted off its panel shows a grey/black box, not an error.

What the recorder does differently from `capture-agent-clip.mjs`:

- **True 2x take.** `recordVideo` never upscales: with only a context
  `deviceScaleFactor: 2` the page renders at 2x but the screencast frames
  come out at CSS size, padded into the 2x canvas (the first take was 1x
  content in a 2880x1800 frame). The launch flag
  `--force-device-scale-factor=2` makes the headless screen itself 2x and
  then the frames are 3360x2000 for real. Cards blown up to fill 1080p need
  that; a 1x take goes soft.
- **Watches the DOM** every 400 ms and marks `part-added`, `wire-added`,
  `code-changed`, `tool-start/ok`, `sim-started/stopped`, `message`,
  `agent-busy/idle`, `serial-first`, `serial-data` (first sensor reading on
  the serial line), plus `prompt-typing/send`, `agent-done`, `live-end`,
  `follow-typing/send/done`, `end`. It also measures the panel boxes
  (`boxes.start/built/end`) so the crops come from the live layout.
- **1680x1000 viewport** (not 1440x900): the code pane is 430 px wide
  instead of 322 and the canvas 677 instead of 545, so the circuit the
  agent lays out to the right of the board stays inside the canvas.
- Agent panel widened to 440 via `localStorage velxio-agent-panel-width`,
  a NEW chat session is started so the panel is empty, the cursor is hidden
  after each send.
- `locator.boundingBox()` auto-waits 30 s for a missing element: the
  measure step passes `{ timeout: 1500 }` (a dry run once spent 93 s on
  three absent selectors).

Scene plan lives in `prepare-agent.mjs`, not in the TSX: each scene is a
headline + cards `{crop (CSS px of the take), place (stage px), src
{start,end,rate}}`. `fitPlace()` keeps every card below the headline band
(y >= 210) and inside the frame. The agent drops every part in ONE tick,
so the parts/wires windows hold a couple of seconds either side of the
landing instead of squeezing a span. The `live` and `steer-result` beats
start 2.5 s before the first serial reading (`serial-data`); the display
lagged the serial by ~0 s in the 10-08 take but the OLED only draws ~12 s
after boot on the ESP32 JS engine, so a take without the mark needs
`--live-start`. The steer-result uses the FIRST rerun after the follow-up:
the agent later restarts to test the below-threshold case and leaves the
LED off.

Rendering (what cost the first evening):

- `prepare-agent.mjs` CUTS the used windows of the take into
  `public/agent/agent-cut.mp4` (H.264, keyframe every 15 frames) and
  remaps every card's `src` into it. Rendering straight from the raw VP8
  webm ran at ~1 frame/s and OffthreadVideo's seeks dominated.
- Frames cost ~1 s each anyway (perspective cards, 120 px shadows, the
  grid floor, 3360x2000 frames scaled in the browser). The full 2411
  frames take ~40 min on the prod box.
- With `--concurrency 2` or more the render STALLED at the last frame of
  the pool (2410/2411 for 15 min, 119/121 in a test) with no error; with
  one tab it always finished. Three single-tab renders in parallel
  (`--frames=0-800`, `801-1600`, `1601-2410`, then ffmpeg concat
  `-c copy`) finished in ~25 min, but each compositor caches ~2.3 GB of
  frames and the box has 12 GB: one tab died with `Page crashed!` while
  all three ran. Run at most two at once, or pass
  `--offthreadvideo-cache-size-in-bytes 800000000`. `remotion still`
  for single frames is fine at any time (~11 s each).

Second cut (10-08, after David's review): scenes overlap by 0.45 s
(`OVERLAP` in prepare) so the stage is never empty, the stage (glow + grid)
lives in the root composition and glides between card centres, every card
gets a slow dolly, headlines come in word by word. The payoff shots crop the
sensor + display row (`oledBox`, `oledLedBox`, override with `--oled-box
x,y,w,h`) so the OLED fills a third of the frame; the chat cards crop the
prompt + first tool calls (`chatTools`) and the final answer block
(`answerBox`, measured by the recorder as `boxes.built.lastMessage`, panned
down); the prompt cards crop the textarea only (`promptBox`, no credit chip,
no Send row); the compile scene opens on the upstream `CompileProgressCard`
(the recorder marks `compile-card` with its box when it pops up) and then
cuts to the serial boot. Recorder flag `--no-cursor` keeps the pointer off
camera. Soundtrack `soundtrack-riverflow.mp3` (Mixkit "River Flow", 120
BPM, calmer than House Vibez), `--audio-start 56.4` so its beat enters with
the first card; `--audio-volume 0.5`. Chunk renders: three `--frames`
ranges in parallel with `--offthreadvideo-cache-size-in-bytes 600000000`
(the last index is durationInFrames - 1; Remotion refuses a range past it).

Known quirks of the 10-08 take: the agent called `report_bug` once in the
first take (capture_display returned no vision description); the second
take did not. `AgentPromo.tsx` = stage (glow + perspective grid), Headline,
TakeCard (OffthreadVideo inside an overflow-hidden div, translate+scale
crop, `playbackRate` for sped-up spans), LogoMark (the favicon IC drawn
in), BoardsScene (12 board images from pro/frontend/public/boards),
claim and outro.

## Agent loop for the landings (16-20 s, zoomed) — 2026-12-21

The clip of the agent on the home hero, the home's AI section and
`/ai-arduino-simulator` (velxio-prod `/landing/agent-co2-monitor`: an ESP32
DevKit on a breadboard with an SCD41 and an ILI9341, the agent trying the
sensor at three CO2 levels so the number turns green, yellow and red). The old
one (`agent-build`, 2026-08) was the whole editor sped up 14x at 1280x800:
no text was readable, no breadboard, the old chat. This one is ONE real
run of the agent on a breadboard, with a camera that eases from one place
to the next (the request in the chat, the breadboard while parts and wires
land, the code, the display at the end, the full editor so the loop closes).

**The agent's panel is on screen from the first part to the end** (David,
2026-12-21: without it "the breadboard seems to build itself"). Those shots
are SPLIT: the circuit, the code or the display on the left, the panel's
messages down to the composer in a column on the right (`side` in a shot,
`sideShare` 0.4), both from the same instant of the take. The panel shows
the tool calls ticking ("Connecting wires", "Starting the simulation") and
the agent's own photos of the display, which is what makes it read as the
agent's work.

```bash
# 1. take (velxio-prod; a paid account, VELXIO_SHOTS_* or VELXIO_SMOKE_*)
cd /home/dave/velxio-prod
node scripts/capture-agent-promo.mjs --base https://velxio.dev --no-follow \
  --hide-explorer --editor-pct 30 --out out/agent-loop-1 \
  --prompt "Build a CO2 monitor on a breadboard: plug an ESP32 DevKit into the breadboard, wire an SCD41 CO2 sensor and an ILI9341 color TFT display to it, then write a sketch that shows CO2 in ppm, temperature and humidity on the display with big numbers, the CO2 colored green, yellow or red by level, and run it." \
  --tutor "Explain how this circuit works, then give me a quick quiz on it."
# ~10 min agent + ~1 min tutor; stills frame-built/-tutor/-quiz.png

# 2. cut + camera (velxio_docs/promo)
cd /home/dave/velxio_docs/promo
python3 prepare-agent-loop.py /home/dave/velxio-prod/out/agent-loop-1 --target 20 \
  --tail-at 488 --tail-end 575 --tail 8 --active 4 --type 5 --idle-max 160
# -> public/agent-loop/take.mp4 (sped-up cut, crf 16, keyframe every 15)
#    src/agent-loop.json (props: src, seconds, view, sideShare, shots)
# --tail-at/--tail-end: the span where the agent tries the sensor (find it
# in a contact sheet of the display), squeezed into --tail seconds

# 3. render (composition "agent-loop", 1280x800; split frames decode the
#    take twice, ~10 min for 600 frames)
CHROME=$(ls -d $HOME/.cache/ms-playwright/chromium-*/chrome-linux*/chrome | sort | tail -1)
npx remotion render src/index.ts agent-loop out/agent-loop.mp4 --codec h264 --crf 24 \
  --browser-executable "$CHROME" --concurrency 4
# then re-encode for the page: crf 28-30, -movflags +faststart, about 1.3 MB
```

How the cut is timed (`prepare-agent-loop.py`): the typed request at 4x,
1.9 s around every visible change (`part-added`, `wire-added`,
`code-changed`, `sim-started`, `serial-first`) at 3x, the stretches where
the model only thinks at whatever speed reaches `--target` (clamped
12x to `--idle-max`), and the running circuit for `--tail` seconds after
`agent-done` (or the `--tail-at`..`--tail-end` span). Each segment is
encoded on its own and joined with the concat demuxer, held to its exact
frame count: one filter graph trimming a 3360x2000 take 30 times buffered
every branch and died. The shots are boxes in CSS px of the take: `chat`
(the composer, single frame), then split: `bench` (the UNION of where the
circuit sat over the whole build, read from the take's own frames after
each change, compile card excluded: the agent moves parts and the canvas
zooms out, so the `built` box alone cut the early layout; `--circuit
x,y,w,h` overrides), `code` (0.3 s before the biggest code change, back to
the bench 1.9 s later), the display close at the tail (`--display`
overrides) and `full`. Left-pane boxes are slid back inside the canvas so
the panel never shows twice.
`AgentLoop.tsx` eases between boxes in log space and never zooms past the
take's own pixels (`minScale`, 2 by default for a 2x take), so nothing goes
soft.

What the recorder does for this clip (flags in the header of
`capture-agent-promo.mjs`): `--hide-explorer` and `--editor-pct 30` give
the canvas the width; the board dock and the selection action bar are
hidden (the agent leaves the Nano selected and both cover the breadboard);
the canvas is zoomed OUT (wheel at its centre, never in) whenever a part or
wire leaves the visible canvas, since the agent drops parts where it likes
(the 12-21 weather-station take put its TFT under the serial monitor for
the whole run); it measures the display (`boxes.built.display`);
the SPICE pill is hidden (a close shot blows it up into the middle of the
frame); `--tutor` switches the panel to Tutor after the build, asks, and
answers the first quiz RIGHT on camera (the option is found through the
quiz card's React props, `card.answer_index`).

Prompt lessons from the 12-21 takes:

- The plain request above wires well (jumpers along the Nano's header,
  LEDs in a row). A longer prompt that told the agent where to put the
  LEDs and which holes to use came out WORSE (wires round the outside of
  the breadboard). Record two or three takes of the same plain prompt and
  pick the cleanest wiring instead.
- Boards that seat on a breadboard: the Nano family, the ESP32 DevKits,
  the Picos, the Blue/Black Pills, the XIAOs (`pin_geometry.json`, `boards`
  with `seat_scale`). The Uno and the Mega never do.
- A circuit with a color display and a sensor beats LEDs: the agent tried
  the SCD41 at 1250, 1800 and 700 ppm on its own and photographed the
  display each time, so the tail shows the colors change. Of two takes the
  one that seated the sensor next to the breadboard and the display to its
  right was cleaner than the one that left both off it.
- The tutor's quiz asks about the circuit it can see ("what color does the
  number turn at 1400 ppm?"), which makes a good still for the Tutor row.

Review: sample frames of the render at each shot's `t`
(`src/agent-loop.json`), not at guessed times; look at every bench shot
for a part or wire cut by the frame.

## Gallery demo videos (basic mode)

One short video per gallery example — open it, run it, film it working —
with a split intro card (logo + title + board on the left, the whole
circuit on the right), a lower third, the outro and the soundtrack.

```bash
node scripts/gallery-scan.mjs                     # refresh the 406-example index
node scripts/gallery-record.mjs [slug ...]        # 1080p takes (skips done ones)
node scripts/gallery-bbox.mjs [slug ...]          # measure where the circuit sits
node scripts/gallery-render.mjs [slug ...]        # one mp4 per take
```

- The curated demo set lives in `GALLERY` at the top of
  `gallery-record.mjs`; slugs come from `scripts/gallery-index.json`
  (thumbnail filename = slug).
- Stills are captured with `deviceScaleFactor: 2` and cropped to the
  circuit bbox: sharp enough to fill half a 1080p frame. Do NOT zoom the
  app to enlarge a small circuit — the canvas anchors zoom on its centre
  and drifts the circuit off-screen; reset the view instead.
- The bbox pass needs a FRESH CONTEXT per example: a second client-side
  load of the editor leaves the canvas empty and measures nothing.
- Board-less examples (Digital / Analog categories) never compile: Run
  stays disabled and the SPICE engine drives them from the start.
- Backend-QEMU boards (STM32, Raspberry Pi) emit no "in-browser" console
  line. STM32 additionally does not run on staging at all (libqemu-arm is
  an optional asset that is not deployed there) — compiles in 3 s, never
  starts.
- Raw takes (`promo/public/gallery/*.webm`, ~3 MB each) are gitignored;
  the circuit stills and the per-take JSON are committed so a re-render
  only needs the takes back.

## Music

`promo/public/soundtrack.mp3` = Mixkit "House Vibez" by Lily J
(assets.mixkit.co/music/745/745.mp3), Mixkit Stock Music Free License —
free for commercial use, no attribution required. 123 BPM. Swap the file
and re-run `detect-beats.py` to change tracks; keep the licence note in
`promo/public/ATTRIBUTION.md` current.

The track opens with ~8 s of intro: `AUDIO_START` in `Promo.tsx` is the
first detected beat, so the audio is started from there and composition
t=0 lands on a downbeat. Volume rides at 0.55 with a 0.9 s fade-in and a
2.2 s fade-out over the outro.

## Style rules (from David's review — keep them)

- The video starts AT the editor with the board-template modal already
  open and the AI chat already minimized. No home page, no loading, no
  visible minimize click (recorder does it programmatically pre-start;
  prepare.mjs trims to the `start` mark).
- Intro title on a SOLID dark card — never translucent over the UI.
- Zooms must CENTER their subject: translate+scale with edge clamps
  (`Promo.tsx`), never transformOrigin-at-point (leaves the subject at a
  border and cuts it off, e.g. the ESP32 card).
- Add-part beats use a SHORT hold (~0.5 s) so the zoom releases in time
  to SEE where the part landed.
- The code beat centers the WHOLE editor pane (fx/fy override 357,280) —
  never a cropped editor while code is being written.
- After clicking Run, PARK the cursor away (recorder moves to 700,620)
  so the button spinner is visible; Run beat zooms the compile/run
  cluster at moderate scale (1.8).
- Rotate the resistor horizontal after placing (vertical default
  overlaps its own wires on camera).
- The pointer is a macOS-style ARROW, not a dot. Hotspot math (from the
  saas-product-demo skill): the tip sits at (4,3) in a 24x24 viewBox, so
  at render width W the element is offset by (-4W/24, -3W/24) — without
  it every click reads ~6-8 px off target.
- Zoom punches land on musical beats (see Music above); never let a
  punch drift more than ~0.3 s from its click just to hit a beat.
- Beats whose MODAL CLOSES on click (choose-blank, add-*) need
  `lead: 0.45`: the peak must land BEFORE the click so the frame shows
  the card still open, and the release then reveals where the part
  landed. Peaking on the click itself leaves the zoom parked on an
  already-closed dialog.

## Traps (each cost a broken take — all handled in the scripts)

1. `/` is the marketing landing even when signed in; the editor is
   `/editor`. Sign in via fetch POST `/api/auth/login` in-page first.
2. On a fresh `/editor` the "Start a new project" overlay auto-opens
   (`.new-project-overlay`) and intercepts every outside pointer click.
   Interact with it first, or dispatch programmatic clicks.
3. The picker's search input KEEPS the previous query — clear with
   Ctrl+A + Backspace before typing or you search "esp32led".
4. Picker cards: match exact title against
   `.component-picker-modal .card-name` (generic text engines hit Monaco
   tokens behind the modal). Results are debounced — poll up to 5 s.
   Card names are exact ("Resistor 220 Ω" with U+2126-style char, not
   "Resistor"; check `/components-metadata.json`).
5. Boards do NOT drag from their body — leave the board where the picker
   drops it (near the canvas' right edge) and place small parts RELATIVE
   to its live boundingBox, to its LEFT where the space is.
6. Pin clicks: use the app's own `[data-pin-overlay="true"][title=<pin>]`
   divs, choosing the candidate nearest the host element (titles collide:
   board pin "2" vs resistor "2"). Computing from `pinInfo` offsets
   breaks on rotated parts. ESP32 pins are named '2','4','GND' (not D2).
7. Verify each wire landed by counting `path[stroke="#1a1a1a"]` (every
   wire's outline path; wires have no class/data attrs). Retry once via
   Escape + re-click.
8. The circuit verifier BLOCKS Run for an LED without a series resistor
   (3.9e12 A error). The demo must wire GPIO2 -> 220R -> LED A, GND ->
   LED C. Never ship a take that needed "Run anyway".
9. The blank template ships a default sketch — Ctrl+A before typing the
   on-camera comment, then set the full sketch via
   `monaco.editor.getModels()[0].setValue(...)` (literal typing fights
   Monaco auto-closing brackets).
10. The "Enjoying Velxio? / Star on GitHub" toast photobombs takes
    longer than ~5 min — the injected cleaner removes it every second.
11. Playwright records no OS cursor: the injected `#vx-cursor` div +
    mousedown ripple (context.addInitScript) is the visible pointer.
12. Compile wait is real (30 s warm - 5 min cold): recorder logs `run`
    and `sim-started`; prepare.mjs splices that span out. Sim start is
    detected by an "in-browser" console line; "guest crashed" = abort.
13. Remotion renders with the Playwright chromium via
    `--browser-executable` (no bundled browser download on this box).

## Reference repos (examined 2026-08-15)

Two Claude-Code skills for the same genre, different approach: they
COMPOSE films from screenshots/schematic UIs with a synthetic cursor —
ours RECORDS the real product. Clone them when leveling up:

- `github.com/noamdorr/saas-product-demo-video` — 20-45 s beat-synced
  marketing films in Remotion. Steal: soundtrack BEAT-SYNC (librosa
  `detect-beats.py`: scene cuts on snares, in-scene events on kicks —
  our video is silent, adding music + aligning zoom beats is the single
  biggest upgrade available), cursor hotspot math (SVG arrow tip is at
  4,3 of a 24-box — matters if we swap our dot cursor for an arrow),
  typing-budget check, iteration playbook.
- `github.com/Vincentwei1021/video-shotcraft` — 152 shot recipe cards
  with demo sources + gallery (vincentwei1021.github.io/video-shotcraft),
  an approved template (Ink Press), 2.5D camera moves, sound design,
  and three operating modes (template / autonomous / co-created). Steal:
  the directorial shot vocabulary and its final-review checklist; it
  also installs as a plugin if a full cinematic film is ever wanted.

## Related

- Screenshots pipeline: `scripts/shots.mjs` (same repo) — scenes with
  the AI panel minimized unless it is the subject.
- GIFs: record a segment (Playwright recordVideo) and convert with
  ffmpeg two-pass palette; see `scripts/weather-media.mjs` for the
  zoom+crop pattern (crop region from the element's boundingBox).
- Staging test user: memory `vstaging-test-user` (s3-tester, pro).
- Broken showcase project (weather station) is tracked in
  `project/docs-portal-2026-08/STATUS.md` in velxio-prod.
