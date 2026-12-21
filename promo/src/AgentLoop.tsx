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
 */
export type Box = { x: number; y: number; w: number; h: number };
export type Shot = { t: number; box: Box; move?: number };
export type AgentLoopProps = {
  src: string;
  seconds: number;
  /** CSS size of the take (the video file is this times its device scale). */
  view: { w: number; h: number };
  shots: Shot[];
  /** Device scale of the take (2): the closest the camera goes. */
  minScale?: number;
};

export const agentLoopDuration = (p: AgentLoopProps, fps: number) => Math.round(p.seconds * fps);

const lerp = (a: number, b: number, k: number) => a + (b - a) * k;

export const AgentLoop: React.FC<AgentLoopProps> = ({ src, view, shots, minScale }) => {
  const frame = useCurrentFrame();
  const { fps, width: W, height: H } = useVideoConfig();
  const t = frame / fps;

  // the box the camera holds at time t: each shot eases in from the previous
  // one over `move` seconds (default 0.7), then holds until the next
  let i = 0;
  while (i + 1 < shots.length && shots[i + 1].t <= t) i++;
  const cur = shots[i];
  const prev = shots[Math.max(0, i - 1)];
  const move = cur.move ?? 0.7;
  const k = i === 0 ? 1 : interpolate(t, [cur.t, cur.t + move], [0, 1], {
    easing: Easing.inOut(Easing.cubic),
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  // zoom in log space so a long zoom does not rush its last part
  // never closer than the take's own pixels: a 2x take holds W/2 CSS px
  // across the frame before it has to be blown up and goes soft
  const fit = (b: Box) => {
    const aspect = W / H;
    const w = Math.max(b.w, b.h * aspect, W / (minScale ?? 2));
    return { cx: b.x + b.w / 2, cy: b.y + b.h / 2, w };
  };
  const a = fit(prev.box);
  const b = fit(cur.box);
  const w = Math.exp(lerp(Math.log(a.w), Math.log(b.w), k));
  const cx = lerp(a.cx, b.cx, k);
  const cy = lerp(a.cy, b.cy, k);
  const s = W / w; // output px per CSS px
  const clamp = (v: number, lo: number, hi: number) => Math.min(hi, Math.max(lo, v));
  const tx = clamp(W / 2 - cx * s, W - view.w * s, 0);
  const ty = clamp(H / 2 - cy * s, H - view.h * s, 0);

  return (
    <AbsoluteFill style={{ backgroundColor: "#1e1e1e", overflow: "hidden" }}>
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
    </AbsoluteFill>
  );
};
