# Style: product UI explainer (the "skill reel" look)

Distilled from a 54s vertical reel that demos a creative tool: the product's own UI animated as a
story, with output showcases cut in. Recreate the motion language with the user's product and
brand, never the source's product UI, logos or wording.

## The look

- **Ground**: near-black charcoal (`#151214`–`#1b1618`), soft vignette, no texture. Accent colour
  appears only on the product's mark, the send button and the finale glow.
- **Cards**: rounded dark panels (radius ~28–40px at 1080 wide), 1px light border at ~12% white,
  faint inner top highlight, large soft shadow. Content inside is real UI: input boxes, file chips,
  tables, documents.
- **Depth**: every card floats in 3D: a slight perspective tilt (rotateX 4–10°, rotateY ±6–12°),
  drifting slowly, never fully still. Background cards blur; the focal card is sharp.
- **Type**: the product's UI fonts inside cards; a serif display face for big title moments; mono
  for code and file names.
- **Pace**: a new beat every 1.5–3s; the camera is always moving (push-in, drift, settle).

## The moves (in the order the reel uses them) and how to build each

| Move | What it looks like | Build it with |
|---|---|---|
| Particle open | The opening frame breaks into a swirling point cloud that resolves into the first UI card | registry `domain-warp-dissolve` or `particle-text-dissolve`; or a Three.js `Points` cloud sampled from a snapshot, driven by `t` |
| Folder header | A small "Project > File.md" breadcrumb card with the product mark pinned at top | plain HTML card; mark pops with `back.out` |
| Output showcase | Tilted cards play finished pieces (product renders, a 3D object, a dashboard) in quick succession | `zoom-through-transition` between cards; contents are prerendered clips (`<video class="clip" muted>`) |
| Big type reveal | A serif title assembles over a 3D object, then breaks into ink/smoke | registry `ink-bleed-reveal`, or SVG `feTurbulence` + `feDisplacementMap` with its scale tweened |
| Dot-matrix title | A word built from glowing dots like an LED board, with a subtitle the cursor selects (selection box, handles) | canvas or CSS grid of dots lit from a text mask, glow via `filter: drop-shadow`; `cursor-marquee-select`/`cursor-text-select` for the selection |
| Drag a file in | A hand cursor drags a file chip (or a fanned stack of image cards) into the input box; the chips pop into a row one by one | registry `cursor-drag-drop`; chips `back.out(1.6)` with 0.08s stagger |
| Type the prompt | The prompt types into the input with a caret; the cursor moves to the send button, which lights and is clicked | registry `code-typing` or `caret-swap`; a cursor path tween; button pulse on click |
| Document scroll | The instruction file or the answer scrolls inside a tilted window, a highlight sweeping lines | a tall inner element translated up inside an `overflow: hidden` window with perspective; `cursor-text-select` for the highlight |
| Storyboard row | A row of numbered frame cards with a timeline under it; a highlight steps across the frames | flex row of cards; a highlight box tweened frame to frame; `perspective-marquee` for a rolling version |
| Asset match cut | Small chips in the input grow into a full-screen card (mark + wordmark + swatch) | the match-cut recipe in `3d.md` (crop, transform from the slot rect, grow the window around it) |
| Finale glow | Light trails orbit and form a glowing ring around the logo; the trails then sweep into the product's home screen; a menu drops down | registry `light-edge` (WebGPU) or additive canvas arcs with blur; `transitions-light` for the flash; menu `back.out` slide |

## Rules for this style

- Every transition carries motion into the next shot: zoom through a card, whip, or particle
  dissolve. Never a hard cut to a static frame.
- One focal card at a time. Supporting cards are smaller, blurred, or leaving.
- The cursor is a character: it moves on eased arcs, pauses before clicking, and the click lands on
  a beat. Use the hand cursor for dragging and the arrow for clicking.
- Real interactions, not decoration: if a chip is dropped, the input shows it; if the prompt is sent,
  the next shot is the result.
- Showcase clips are brief (0.6–1.2s each): enough to register, not to watch.
- On 9:16, keep cards and text inside the safe box (`destinations.md`); a speaker filmed over the
  lower half (as in the source) takes the bottom third, so the UI lives in the upper two thirds.
