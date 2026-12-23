#!/usr/bin/env python3
"""Turn one agent take into the landing loop's input: a sped-up cut and its shots.

    python3 prepare-agent-loop.py <take dir> [--name agent-loop] [--target 18] [--tail 5]
        [--circuit x,y,w,h] [--display x,y,w,h] [--tail-at <take s>] [--tail-end <take s>]
        [--tail-spans a:b:sec,...] [--active 3] [--type 4] [--idle-max 80] [--shift -2]

The take is what velxio-prod's agent recorder writes (agent-raw.webm, a 2x
screen take, and agent-promo.json with what changed every 400 ms). Around
each visible change (a part, a wire, the code, the run) the take plays at
--active speed; the typed request at --type; the stretches where only the
model thinks at whatever speed brings the loop to --target seconds; the
running circuit at 1x for --tail seconds, or the span --tail-at..--tail-end
squeezed into --tail seconds (the agent trying the sensor at three levels,
say). Writes public/<name>/take.mp4 and src/agent-loop.json, the props of the
"agent-loop" composition: the camera boxes (CSS px of the take) on the cut's
own clock.

From the first part on, the agent's panel stays on screen next to what it is
changing (a split frame: the circuit or the code on the left, the panel on the
right): without it the breadboard seems to build itself (David, 2026-12-21).
The circuit's box is the union of where it sat over the whole build, read from
the take's own frames, so a part placed early and moved later is not cut off.
"""
import json, os, subprocess, sys

args = sys.argv[1:]
take = args[0]
def opt(name, d):
    return type(d)(args[args.index(name) + 1]) if name in args else d
NAME = opt('--name', 'agent-loop')
TARGET = opt('--target', 18.0)
TAIL = opt('--tail', 5.0)
ACTIVE = opt('--active', 3.0)
TYPE = opt('--type', 4.0)
TAIL_AT = opt('--tail-at', -1.0)
TAIL_END = opt('--tail-end', -1.0)
# --tail-spans a:b:sec,...: the tail as consecutive take spans, each squeezed
# into its own seconds (a short green, a long yellow squeezed hard, the red held)
SPANS = [tuple(float(v) for v in x.split(':')) for x in opt('--tail-spans', '').split(',') if x]
if SPANS:
    TAIL_AT, TAIL_END, TAIL = SPANS[0][0], SPANS[-1][1], sum(x[2] for x in SPANS)
HERE = os.path.dirname(os.path.abspath(__file__))

j = json.load(open(f'{take}/agent-promo.json'))
marks = j['marks']
# The recorder's clock starts before the video's, by up to 2 s and not by the
# same in every take: what the video lacks at its end is what the marks are late.
def video_seconds(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
SHIFT = opt('--shift', min(0.0, video_seconds(f'{take}/agent-raw.webm') - j.get('tClose', 0.0)) if j.get('tClose') else 0.0)
for x in marks:
    x['t'] = round(x['t'] + SHIFT, 2)
print(f'marks moved {SHIFT:+.2f}s')
first = {}
for x in marks:
    first.setdefault(x['label'], x['t'])
t_type = first['prompt-typing'] - 0.3
t_send = first['prompt-send'] + 0.4
t_done = first.get('agent-done', first.get('end'))
tail_at = TAIL_AT if TAIL_AT >= 0 else t_done
t_done = min(t_done, tail_at)  # a tail inside the work ends the cut's work there
tail_end = TAIL_END if TAIL_END > tail_at else tail_at + TAIL
VIS = ('part-added', 'part-removed', 'wire-added', 'wire-removed', 'code-changed',
       'sim-started', 'compile-card', 'serial-first')
ev = sorted(x['t'] for x in marks if x['label'] in VIS and t_send < x['t'] < t_done)
act = []
for t in ev:
    a, b = max(t_send, t - 0.5), min(t_done, t + 1.4)
    if act and a <= act[-1][1]:
        act[-1][1] = max(act[-1][1], b)
    else:
        act.append([a, b])
segs = [(t_type, t_send, TYPE)]
cur, idle_total = t_send, 0.0
for a, b in act:
    if a > cur:
        segs.append((cur, a, None)); idle_total += a - cur
    segs.append((a, b, ACTIVE)); cur = b
if t_done > cur:
    segs.append((cur, t_done, None)); idle_total += t_done - cur
fixed = sum((b - a) / s for a, b, s in segs if s)
left = TARGET - TAIL - fixed
IDLE_MAX = opt('--idle-max', 80.0)
idle = max(12.0, min(IDLE_MAX, idle_total / left)) if left > 0.5 else IDLE_MAX
segs = [(a, b, s or idle) for a, b, s in segs if b - a > 0.05]
segs += [(a, b, (b - a) / sec) for a, b, sec in SPANS] or [(tail_at, tail_end, (tail_end - tail_at) / TAIL)]
segs = [(a, b, s) for a, b, s in segs if (b - a) / s >= 0.05]  # under two frames: nothing to see
total = sum((b - a) / s for a, b, s in segs)
print(f'{len(ev)} visible changes, {len(act)} active windows, thinking {idle_total:.0f}s at {idle:.0f}x, loop {total:.2f}s')

def out_t(t):
    """Where take time t lands on the cut's clock (clamped into the segments)."""
    o = 0.0
    for a, b, s in segs:
        if t < a:
            return o
        if t <= b:
            return o + (t - a) / s
        o += (b - a) / s
    return o

# ── the cut ──────────────────────────────────────────────────────────────────
# One encode per segment, then the concat demuxer: a single filter graph that
# trims a 3360x2000 take 30 times buffers every branch and died on the 12-21
# take. Each segment is held to its exact frame count on the cut's clock, so
# the shots computed from out_t() stay on their frames to the end.
from concurrent.futures import ThreadPoolExecutor
os.makedirs(f'{HERE}/public/{NAME}', exist_ok=True)
dest = f'{HERE}/public/{NAME}/take.mp4'
tmp = f'{HERE}/public/{NAME}/segs'
os.makedirs(tmp, exist_ok=True)
jobs, o = [], 0.0
for i, (a, b, sp) in enumerate(segs):
    n = round((o + (b - a) / sp) * 30) - round(o * 30)
    o += (b - a) / sp
    jobs.append((i, a, b, sp, n))
def enc(job):
    i, a, b, sp, n = job
    if n <= 0:
        return None
    f = f'{tmp}/s{i:03d}.mp4'
    subprocess.run(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', f'{take}/agent-raw.webm',
                    '-t', f'{b - a:.3f}', '-vf', f'setpts=(PTS-STARTPTS)/{sp:.5f},fps=30,tpad=stop_mode=clone:stop_duration=2,format=yuv420p',
                    '-frames:v', str(n), '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-g', '15', f], check=True)
    return f
with ThreadPoolExecutor(4) as ex:
    files = [f for f in ex.map(enc, jobs) if f]
with open(f'{tmp}/list.txt', 'w') as fh:
    fh.writelines(f"file '{f}'\n" for f in files)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/list.txt',
                '-c', 'copy', '-movflags', '+faststart', dest], check=True)
for f in files:
    os.remove(f)
os.remove(f'{tmp}/list.txt'); os.rmdir(tmp)

# ── the shots ────────────────────────────────────────────────────────────────
vw, vh = j['viewport']['width'], j['viewport']['height']
built = j['boxes'].get('built') or j['boxes'].get('end') or {}
start = j['boxes']['start']
W, H, SIDE, GAP, MIN_SCALE = 1280, 800, 0.4, 2, 2.0     # AgentLoop's frame and split
SW = round(W * SIDE); LW = W - SW - GAP
def box(x, y, w, h):
    return {'x': round(x), 'y': round(y), 'w': round(w), 'h': round(h)}
def grow(b, k):
    return box(b['x'] - b['w'] * k / 2, b['y'] - b['h'] * k / 2, b['w'] * (1 + k), b['h'] * (1 + k))
def pane_box(b, pw, ph, xmin=0, xmax=None, ymin=0, ymax=None):
    """b widened to the pane's shape (never closer than the take's pixels) and
    slid back inside [xmin, xmax] x [ymin, ymax]: the left pane must not show
    the panel the right column already shows."""
    xmax = vw if xmax is None else xmax
    ymax = vh if ymax is None else ymax
    w = max(b['w'], b['h'] * pw / ph, pw / MIN_SCALE)
    h = w * ph / pw
    cx, cy = b['x'] + b['w'] / 2, b['y'] + b['h'] / 2
    x = min(max(cx - w / 2, xmin), max(xmin, xmax - w))
    y = min(max(cy - h / 2, ymin), max(ymin, ymax - h))
    return box(x, y, w, h)
full = box(vw - vh * 1.6, 0, vh * 1.6, vh)            # the whole editor, the code pane's left edge off
panel = built.get('agentPanel') or start.get('agentPanel') or box(vw - 440, 0, 440, vh)
comp = start['agentComposer']
chat = box(vw - 700, comp['y'] + comp['h'] - 430, 700, 430)
# the right column: the panel's messages down to the composer, where the
# newest tool call is
side_h = panel['w'] * H / SW
side = box(panel['x'], max(0, comp['y'] - side_h), panel['w'], side_h)
canvas = built.get('canvasContainer') or start.get('canvasContainer') or box(0, 0, panel['x'], vh)
cx0, cx1 = canvas['x'], panel['x']

def frame_at(t):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', f'{take}/agent-raw.webm',
                          '-frames:v', '1', '-vf', f'scale={vw}:{vh}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         capture_output=True, check=True).stdout
    import numpy as np
    return np.frombuffer(raw, dtype=np.uint8).reshape(vh, vw, 3).astype(int)

def circuit_in(fr):
    """Where the circuit is in one frame: anything bright or coloured on the
    canvas (the grid dots are neither), the toolbar, the Share button and the
    zoom buttons left out."""
    import numpy as np
    x0, x1, y0, y1 = cx0 + 3, cx1 - 3, 120, 795
    sub = fr[y0:y1, x0:x1]
    mask = ((sub.max(axis=2) - sub.min(axis=2)) > 60) | (sub.max(axis=2) > 170)
    mask[-60:, -120:] = False
    mask[:50, -110:] = False
    ys, xs = np.nonzero(mask)
    if len(xs) < 50:
        return None
    return (x0 + xs.min(), y0 + ys.min(), x0 + xs.max(), y0 + ys.max())

bbv = opt('--circuit', '')
if bbv:
    bb = box(*[float(v) for v in bbv.split(',')])
else:
    # the union of where the circuit sat while the loop shows it being built:
    # one frame after each change, none while the compile card covers the canvas
    cards, on = [], None
    for x in marks:
        if x['label'] == 'compile-card': on = x['t']
        if x['label'] == 'compile-card-gone' and on is not None: cards.append((on, x['t'])); on = None
    if on is not None: cards.append((on, 1e9))
    times = sorted({round(x['t'] + 1.5, 1) for x in marks
                    if x['label'] in VIS + ('fit-zoom',) and t_send < x['t'] < tail_end})
    times = [t for t in times if not any(a - 0.5 <= t <= b + 0.5 for a, b in cards)]
    u = None
    for t in times:
        c = circuit_in(frame_at(t))
        if c:
            u = c if u is None else (min(u[0], c[0]), min(u[1], c[1]), max(u[2], c[2]), max(u[3], c[3]))
    if u is None:
        c = built.get('circuit') or built.get('breadboard')
        if not c:
            raise SystemExit('no circuit found: pass --circuit x,y,w,h (CSS px of the take)')
        u = (c['x'], c['y'], c['x'] + c['w'], c['y'] + c['h'])
    bb = box(u[0], u[1], u[2] - u[0], u[3] - u[1])
    print(f'circuit over {len(times)} frames: {bb}')
bench = pane_box(grow(bb, 0.08), LW, H, xmin=0, xmax=cx1)
code = start['code']
code_box = pane_box(box(0, code['y'], code['w'], 1), LW, H, xmax=cx1)
code_box['y'] = round(code['y'])  # the top of the sketch, not its middle

dv = opt('--display', '')
display = box(*[float(v) for v in dv.split(',')]) if dv else built.get('display')

parts_at = next((x['t'] for x in marks if x['label'] == 'part-added' and x['t'] > t_send), None)
code_at = next((x['t'] for x in marks if x['label'] == 'code-changed' and (x.get('codeLen') or 0) > 400 and x['t'] > t_send), None)
end = total
split = lambda b: {'box': b, 'side': side}
shots = [{'t': 0.0, 'box': full}]
shots.append({'t': max(0.4, out_t(first['prompt-typing']) - 0.1), 'box': chat, 'move': 0.8})
if parts_at:
    shots.append({'t': max(shots[-1]['t'] + 1.2, out_t(parts_at) - 0.6), **split(bench), 'move': 0.6})
if code_at:
    c = out_t(code_at)
    shots.append({'t': c - 0.3, **split(code_box), 'move': 0.6})
    shots.append({'t': c + 1.9, **split(bench), 'move': 0.6})
tail0 = out_t(tail_at)
if display:
    # a circuit with a display: the payoff is what it shows, close enough to read
    shots.append({'t': max(shots[-1]['t'] + 1.0, tail0 - 0.6), **split(pane_box(grow(display, 0.3), LW, H, xmin=0, xmax=cx1)), 'move': 0.9})
shots.append({'t': end - 1.4, 'box': full, 'move': 1.0})
shots.sort(key=lambda s: s['t'])
props = {'src': f'{NAME}/take.mp4', 'seconds': round(total, 3), 'view': {'w': vw, 'h': vh},
         'sideShare': SIDE, 'shots': shots}
json.dump(props, open(f'{HERE}/src/agent-loop.json', 'w'), indent=2)
for s in shots:
    print(f"  {s['t']:6.2f}s  {s['box']}{'  + panel' if s.get('side') else ''}")
print(f'-> public/{NAME}/take.mp4, src/agent-loop.json')
