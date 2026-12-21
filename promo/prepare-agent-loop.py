#!/usr/bin/env python3
"""Turn one agent take into the landing loop's input: a sped-up cut and its shots.

    python3 prepare-agent-loop.py <take dir> [--name agent-loop] [--target 18] [--tail 5]
        [--circuit x,y,w,h] [--tail-at <take s>] [--active 3] [--type 4]

The take is what velxio-prod's agent recorder writes (agent-raw.webm, a 2x
screen take, and agent-promo.json with what changed every 400 ms). Around
each visible change (a part, a wire, the code, the run) the take plays at
--active speed; the typed request at --type; the stretches where only the
model thinks at whatever speed brings the loop to --target seconds; the
running circuit at 1x for --tail seconds. Writes public/<name>/take.mp4 and
src/agent-loop.json, the props of the "agent-loop" composition: the camera
boxes (CSS px of the take) on the cut's own clock.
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
HERE = os.path.dirname(os.path.abspath(__file__))

j = json.load(open(f'{take}/agent-promo.json'))
marks = j['marks']
first = {}
for x in marks:
    first.setdefault(x['label'], x['t'])
t_type = first['prompt-typing'] - 0.3
t_send = first['prompt-send'] + 0.4
t_done = first.get('agent-done', first.get('end'))
tail_at = TAIL_AT if TAIL_AT >= 0 else t_done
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
idle = max(12.0, min(80.0, idle_total / left)) if left > 0.5 else 80.0
segs = [(a, b, s or idle) for a, b, s in segs if b - a > 0.05]
segs.append((tail_at, tail_at + TAIL, 1.0))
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
os.makedirs(f'{HERE}/public/{NAME}', exist_ok=True)
dest = f'{HERE}/public/{NAME}/take.mp4'
parts = [f'[0:v]trim=start={a:.3f}:end={b:.3f},setpts=(PTS-STARTPTS)/{s:.4f}[s{i}]' for i, (a, b, s) in enumerate(segs)]
flt = ';'.join(parts) + ';' + ''.join(f'[s{i}]' for i in range(len(segs))) + \
    f'concat=n={len(segs)}:v=1:a=0,fps=30,format=yuv420p[v]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{take}/agent-raw.webm', '-filter_complex', flt,
                '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-g', '15',
                '-movflags', '+faststart', dest], check=True)

# ── the shots ────────────────────────────────────────────────────────────────
vw, vh = j['viewport']['width'], j['viewport']['height']
built = j['boxes'].get('built') or j['boxes'].get('end') or {}
start = j['boxes']['start']
def box(x, y, w, h):
    return {'x': round(x), 'y': round(y), 'w': round(w), 'h': round(h)}
def grow(b, k):
    return box(b['x'] - b['w'] * k / 2, b['y'] - b['h'] * k / 2, b['w'] * (1 + k), b['h'] * (1 + k))
full = box(vw - vh * 1.6, 0, vh * 1.6, vh)            # the whole editor, the code pane's left edge off
# the bench shot frames the circuit itself (parts, boards and wires, the
# breadboard left out: the parts fill one end of it), else the breadboard
bbv = opt('--circuit', '')
bb = box(*[float(v) for v in bbv.split(',')]) if bbv else (built.get('circuit') or built.get('breadboard'))
if not bb:
    raise SystemExit('no circuit box: pass --circuit x,y,w,h (CSS px of the take)')
bench = grow(bb, 0.3)
comp = start['agentComposer']
chat = box(vw - 700, comp['y'] + comp['h'] - 430, 700, 430)
code = start['code']
code_box = box(0, code['y'], 600, 375)
serial = built.get('serial') or {'x': bb['x'], 'y': bb['y'] + bb['h'], 'w': bb['w'], 'h': 1}
live = box(min(bb['x'], serial['x']) + 0, bb['y'] - 30,
           max(bb['x'] + bb['w'], serial['x'] + serial['w']) - min(bb['x'], serial['x']),
           vh - (bb['y'] - 30))

parts_at = next((x['t'] for x in marks if x['label'] == 'part-added' and x['t'] > t_send), None)
code_at = next((x['t'] for x in marks if x['label'] == 'code-changed' and (x.get('codeLen') or 0) > 400 and x['t'] > t_send), None)
run_at = next((x['t'] for x in marks if x['label'] == 'sim-started' and x['t'] > t_send), None)
end = total
shots = [{'t': 0.0, 'box': full}]
shots.append({'t': max(0.4, out_t(first['prompt-typing']) - 0.1), 'box': chat, 'move': 0.8})
if parts_at:
    shots.append({'t': max(shots[-1]['t'] + 1.2, out_t(parts_at) - 0.6), 'box': bench})
if code_at:
    c = out_t(code_at)
    shots.append({'t': c - 0.3, 'box': code_box, 'move': 0.6})
    shots.append({'t': c + 1.9, 'box': bench, 'move': 0.6})
if run_at:
    shots.append({'t': max(shots[-1]['t'] + 1.0, out_t(run_at) - 0.4), 'box': live})
shots.append({'t': end - TAIL + 1.6, 'box': bench, 'move': 0.9})
shots.append({'t': end - 1.4, 'box': full, 'move': 1.0})
shots.sort(key=lambda s: s['t'])
props = {'src': f'{NAME}/take.mp4', 'seconds': round(total, 3), 'view': {'w': vw, 'h': vh}, 'shots': shots}
json.dump(props, open(f'{HERE}/src/agent-loop.json', 'w'), indent=2)
for s in shots:
    print(f"  {s['t']:6.2f}s  {s['box']}")
print(f'-> public/{NAME}/take.mp4, src/agent-loop.json')
