# Asset intake

Check every asset in before it's used, and record what it is in the scene sheet.

## Any image

- Read it (look at it) and note size, transparency and subject. Copy it into `assets/`; never edit
  the original.
- A pasted image may never reach disk. If the piece depends on it, ask for a file path.
- Keep images at no more than about 1.25× their pixel size on the canvas. Note in the scene sheet when a
  larger master would allow a bigger or closer shot.
- Brand art first: search the product's site and repo (icons, hero art, fonts) before generating
  anything.

## Logos and type

- SVG best; PNG with transparency fine. Name a real font family and load it from `assets/` with
  `@font-face`: a generic stack is swapped for Inter at render.
- Brand accents on small text often fail `check`'s 3:1 contrast: use the darker shade it suggests
  for text and the true colour for shapes.

## Sprite sheets and image sequences

- Cut the cells, then clear slivers of neighbouring cells at the edges (clear past the first empty
  column) and align cells by the centre of their alpha bounding box.
- See `craft-2d.md` (Image sequences) for crossfade timing.

## PBR map sets (for 3D)

Read any notes file that comes with the set: it gives colour spaces, normal convention and
suggested values. Then:

| Map | Colour space | Notes |
|---|---|---|
| BaseColor / Albedo | sRGB | `map` |
| Normal | linear (`NoColorSpace`) | Three.js wants OpenGL (+Y); flip green for DirectX maps |
| Roughness | linear | white = rough; `roughnessMap`, with `roughness` as a multiplier |
| Height | linear (16-bit) | `displacementMap` on dense geometry, or as a bump alternative |
| Alpha | linear | `alphaMap` with `alphaTest` (cutouts) or `transparent` (feathered decals) |

- Equirectangular 2:1 maps wrap a sphere once: `u = φ/2π`, `v = 1 − θ/π`, `wrapS = RepeatWrapping`.
- Square decal maps (a stem, a label): planar UVs down the axis they face.
- Edge or cross-section strips: map lengthwise along the edge, with the texture's aspect setting the
  repeat length (aspect × thickness).
- A `.blend` file: use it through the Blender MCP when its tools load; otherwise build from its maps
  and say so.

## Figma (optional)

Only when the user names a Figma file: load `/figma`. It needs `FIGMA_TOKEN` in the shell; if it's
missing, ask for the assets as files and carry on.
