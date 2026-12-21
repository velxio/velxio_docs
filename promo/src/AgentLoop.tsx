import React from "react";
import { AbsoluteFill, Easing, OffthreadVideo, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";

/**
 * The landing loop of the agent (velxio.dev home and /ai-arduino-simulator):
 * one real take of the agent, already cut to its loop length and speed by
 * prepare-agent-loop.py, played under a camera that frames one part of the
 * screen at a time: the request being typed, the breadboard while the parts
 * and wires land, the sketch, the circuit running. Silent (the page plays it
 * muted), no captions (the section text says what it is), and it starts and
 * ends on the whole editor so the loop closes on itself.
 *
 * The agent has to be on screen while it works, or the breadboard seems to
 * build itself (David, 2026-12-21). A box next to the panel takes it in one
 * frame; the code pane is at the other end of the editor, so a shot can carry
 * `side`, a second box shown in a column on the right of the frame: the code
 * on the left, the agent's panel on the right, both from the same instant.
 */
export type Box = { x: number; y: number; w: number; h: number };
export type Shot = { t: number; box: Box; side?: Box; move?: number };
export type AgentLoopProps = {
  src: string;
  seconds: number;
  /** CSS size of the take (the video file is this times its device scale). */
  view: { w: number; h: number };
  shots: Shot[];
  /** Device scale of the take (2): the closest the camera goes. */
  minScale?: number;
  /** Share of the frame's width the right column takes in a split shot. */
  sideShare?: number;
};

export const agentLoopDuration = (p: AgentLoopProps, fps: number) => Math.round(p.seconds * fps);

const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
const clamp = (v: number, lo: number, hi: number) => Math.min(hi, Math.max(lo, v));

/** One camera: a pane of pw x ph output px that frames box `a` eased into `b`. */
const Pane: React.FC<{
  src: string;
  view: { w: number; h: number };
  a: Box;
  b: Box;
  k: number;
  pw: number;
  ph: number;
  minScale: number;
}> = ({ src, view, a, b, k, pw, ph, minScale }) => {
  // never closer than the take's own pixels: a 2x take holds pw/2 CSS px
  // across the pane before it has to be blown up and goes soft
  const fit = (bx: Box) => {
    const w = Math.max(bx.w, (bx.h * pw) / ph, pw / minScale);
    return { cx: bx.x + bx.w / 2, cy: bx.y + bx.h / 2, w };
  };
  const fa = fit(a);
  const fb = fit(b);
  // zoom in log space so a long zoom does not rush its last part
  const w = Math.exp(lerp(Math.log(fa.w), Math.log(fb.w), k));
  const cx = lerp(fa.cx, fb.cx, k);
  const cy = lerp(fa.cy, fb.cy, k);
  const s = pw / w; // output px per CSS px
  const tx = clamp(pw / 2 - cx * s, pw - view.w * s, 0);
  const ty = clamp(ph / 2 - cy * s, ph - view.h * s, 0);
  return (
    <div style={{ position: "absolute", left: 0, top: 0, width: pw, height: ph, overflow: "hidden" }}>
      <div
        style={{
          position: "absolute",
          left: 0,
          top: 0,
          width: view.w * s,
          height: view.h * s,
          transform: `translate(${tx}px, ${ty}px)`,
        }}
      >
        <OffthreadVideo src={staticFile(src)} muted style={{ width: "100%", height: "100%" }} />
      </div>
    </div>
  );
};

export const AgentLoop: React.FC<AgentLoopProps> = ({ src, view, shots, minScale, sideShare }) => {
  const frame = useCurrentFrame();
  const { fps, width: W, height: H } = useVideoConfig();
  const t = frame / fps;
  const ms = minScale ?? 2;
  const sw = Math.round(W * (sideShare ?? 0.4)); // the right column, in a split shot
  const gap = 2;
  const lw = W - sw - gap;

  // the shot the camera holds at time t: each one eases in from the previous
  // over `move` seconds (default 0.7), then holds until the next
  let i = 0;
  while (i + 1 < shots.length && shots[i + 1].t <= t) i++;
  const cur = shots[i];
  const prev = shots[Math.max(0, i - 1)];
  const move = cur.move ?? 0.7;
  const k =
    i === 0
      ? 1
      : interpolate(t, [cur.t, cur.t + move], [0, 1], {
          easing: Easing.inOut(Easing.cubic),
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        });

  // a layout: one pane over the whole frame, or the main box on the left and
  // the side box in the right column
  const layout = (from: Shot, to: Shot, kk: number) =>
    to.side ? (
      <>
        <div style={{ position: "absolute", left: 0, top: 0, width: lw, height: H }}>
          <Pane src={src} view={view} a={from.box} b={to.box} k={kk} pw={lw} ph={H} minScale={ms} />
        </div>
        <div style={{ position: "absolute", left: lw, top: 0, width: gap, height: H, backgroundColor: "#0b0b0b" }} />
        <div style={{ position: "absolute", left: lw + gap, top: 0, width: sw, height: H }}>
          <Pane src={src} view={view} a={from.side ?? to.side} b={to.side} k={kk} pw={sw} ph={H} minScale={ms} />
        </div>
      </>
    ) : (
      <Pane src={src} view={view} a={from.box} b={to.box} k={kk} pw={W} ph={H} minScale={ms} />
    );

  // the camera glides between two shots of the same layout; between a split
  // and a single frame the new layout fades in over the old one, held still
  const same = !!prev.side === !!cur.side;
  return (
    <AbsoluteFill style={{ backgroundColor: "#1e1e1e", overflow: "hidden" }}>
      {same || k >= 1 ? (
        layout(prev, cur, k)
      ) : (
        <>
          <AbsoluteFill>{layout(prev, prev, 1)}</AbsoluteFill>
          <AbsoluteFill style={{ opacity: k }}>{layout(cur, cur, 1)}</AbsoluteFill>
        </>
      )}
    </AbsoluteFill>
  );
};
