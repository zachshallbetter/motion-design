# 2D craft: what makes it look premium, not template

## Styles (pick one in the style card)

| Style | Looks like | Motion language |
|---|---|---|
| Floating product | Cutouts and props drifting in soft 3D space, depth blur, a UI card | Slow orbit, parallax planes, gentle bob, one hero drop |
| Kinetic type | Words as the visual, full-bleed | Mask reveals, scale punches, hard cuts on the beat |
| UI showcase | App cards and screens assembling | Spring-in cards, cursor taps, count-ups |
| Swiss grid | Flat colour blocks, strict grid, big numerals | Wipes along grid lines, snappy `power4` easing |
| Logo sting | Logo built from its own shapes | Draw-on strokes, shape morphs, a light sweep, settle |
| Data story | Charts and stats | Bars grow, lines draw, numbers count, labels slide in |

For a real 3D object, use `3d.md` instead.

## Layout (the most common miss)

- **Scale up.** At 4K 9:16, a headline runs 200–280px and fills most of the safe box's width; a hero
  visual takes a third or more of the frame. A small headline in a corner with a large empty field
  reads as unfinished.
- **Compose the safe box, not the frame.** Hero and text share the box: text in the upper region,
  the visual centred on the frame (it can cross the box's edges, since only text is audited).
- **One idea per scene.** If a frame has two things competing, split it into two shots.
- **Break lines on purpose.** Wrap phrases in `<span>` with `white-space: nowrap`, and put separators
  (·, |, —) at the start of the next line or drop them for a line break. Never let a separator or a
  single word dangle at the end of a line.
- **Small-number stats** ("3 taps"): set the number and its label on one baseline (`.stat-row` in the
  social starter), not stacked.
- **Dark gradients band** in H.264: add static SVG grain at 4–6% over them.

## Rules

- **Depth**: three planes. Background small, blurred (`filter: blur(18–40px)`), slow; hero sharp;
  foreground large, blurred, fast. Parallax roughly 0.4 / 1 / 1.8.
- **Weight**: overshoot and settle (`back.out`; `elastic.out(1, 0.5)` sparingly). Nothing moves
  linearly except continuous drift and rotation.
- **Light**: a soft radial gradient on the ground, `drop-shadow` on cutouts growing with height,
  static SVG grain at 4–6%.
- **Camera**: move one stage wrapper (`perspective`, `transform-style: preserve-3d`), not each object.
- **Type**: big, tight tracking (−0.03em), mask or per-word stagger 0.04–0.08s, at least 6% inside
  the frame edges. Copy swaps wait ~0.45s after the previous line leaves.
- **Numbers**: count-ups tween a proxy object and write `Math.round(v)` in `onUpdate`; pulse on the
  final value.
- **Decorative text** (background chips, texture words) gets `data-layout-ignore`.
- **Procedural effects** (a page peel, a morph): tween a plain proxy and apply it in one function
  hooked to `tl.eventCallback("onUpdate", apply)`, called once after `tl.seek(0)`.
- **`clip-path` removes `box-shadow`** from that element: put the shadow on a parent as
  `filter: drop-shadow(...)`. `check` won't catch it; crop the render to look.
- `rotation_pivot_drift`: set `transformOrigin: "50% 50%"`.
- Simple solids can be CSS 3D; real geometry, lighting or deformation goes to Three.js (`3d.md`).

## Image sequences (a fruit peeling, an unboxing from stills)

- Crossfade stages in 0.4s and drop the previous one 0.3s in; longer fades read as a double
  exposure.
- Five stages read as stop-motion; ten or more from one camera angle read as continuous. When the
  action matters, prefer a real 3D build (`3d.md`).
