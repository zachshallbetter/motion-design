# Style: light kinetic brand film (the "commerce launch" look)

Distilled from an 11s landscape brand film for a commerce creative tool. It's bright, fast and
image-led: the product's screens and the brand's photos do the talking, and a few words carry the
message. Recreate the motion with the user's brand, screens and photos, never the source's logo,
photos or wording.

## The look

- **Ground**: warm off-white (`#f7f3f1`), no texture. Colour comes from big blurred gradient fields
  and the photos themselves.
- **Palette moments**: coral→orange→pink→violet gradients. Text often passes through the gradient
  (yellow → pink → violet) and settles on near-black.
- **Type**: one clean grotesk (Inter-like), short phrases at a medium size. Small lead-in line plus
  one large word ("While staying on your" / "brand").
- **Pace**: about 11 beats in 11 seconds. Each beat hands off to the next through motion: blur,
  flip, swarm or burst.

## The moves (in order) and how to build each

| Move | What it looks like | Build it with |
|---|---|---|
| Colour-field wipe | A huge blurred coral-orange blob sweeps up and out of frame, uncovering the first screen | registry `mesh-gradient-bg` or `mesh-gradient`; or a radial-gradient div at blur ~120px, translated |
| Rack-focus arrival | A phone screen fades up from soft and slightly small to sharp and full size | `filter: blur(24px→0)` with scale 0.92→1 and opacity, `power3.out` over ~0.6s |
| Screen carousel flip | The phone turns edge-on and the next screen (product page, then profile grid) turns in from the edge. Neighbour cards show as thin slivers at the sides: the screens sit on a ring | registry `carousel-vision-*`; or cards on a ring (`rotateY(i·θ) translateZ(r)`) with the ring's `rotateY` tweened a step per beat. Each card gets a brand-tint overlay that clears as it faces the camera |
| Placeholder swarm | Coloured gradient squares fly in around a title and resolve into photos, while the title cycles through the gradient | tiles start as gradient fills and crossfade to images on arrival; text uses the gradient-clip trick (`background-clip: text`) with the gradient position tweened |
| Depth field | Photo tiles at many depths drift outward past the camera; near ones blur | `camera-rig-depth-stack`; or tiles with seeded `z`, scale and blur set by depth, the stage pushed forward |
| Sunburst wipe | Thin warm rays radiate from the centre and sweep the frame clean | registry `sun-burst` (WebGPU) or `transitions-radial` |
| Image vortex | Hundreds of photo cards form a rotating ring or tunnel around the message, edge-on at the far side | Three.js `InstancedMesh` of textured quads on a torus or helix path (see `3d.md`, Recipes); or `gallery-tunnel` |
| Spiral-out reveal | The vortex spirals outward and away, leaving the wordmark centred with its tagline | ring radius and z tweened up with stagger; wordmark `back.out` scale-in |
| Gradient settle | The tagline washes through the gradient word by word and settles on black | `text-shimmer` or `shimmer-sweep`; or per-word colour tweens with a 0.06s stagger |
| URL call to action | The wordmark shrinks away; a pill with a gradient border types the URL; a large custom cursor arrow swoops in on an arc and clicks; the pill fills with the gradient | `code-typing` for the URL; a cursor path tween (`agent-cursor` for the style); click = cursor scale 0.85 + pill fill sweep |

## Rules for this style

- Photos are the texture: use the brand's real imagery, many of them, at many depths. Generic stock
  breaks the look.
- Every beat moves into the next one; there's no static frame until the final URL.
- Keep words few and big. One message per beat, read in under a second.
- The cursor is oversized and brand-coloured: a graphic element, not a system pointer.
- End on the URL or the call to action, held 2s+.
- Light ground: keep shadows soft and warm (`3d.md`: `SHADOW_COLOR`, lower opacity), and add grain
  only if gradients band.
