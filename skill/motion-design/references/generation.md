# Making images: code first, generate when it goes further

A studio makes the assets the piece needs: cutouts, textures and PBR maps, icons and symbols, photos,
backgrounds, image sequences. Most can be made in code, exactly and for free. Generate when an asset
needs photographic realism, an illustration style, or variety that code can't reach, then process it
and use it directly in the build.

## Choose the route per asset

| Route | Cost | Best for |
|---|---|---|
| **Code** (SVG, CSS, canvas, Three.js, Python PIL) | free, exact, repeatable | shapes, gradients, noise and grain, procedural textures, UI, icons from geometry, normal maps derived from an albedo |
| **Local tools** | free | `hf remove-background` (cutouts, local model), Photoshop selections and retouching, Illustrator Image Trace (raster → vector), `ffmpeg` and PIL for crops, tiles, sheets |
| **Generative** | paid per image | photoreal objects and scenes, illustration styles, texture photography, people-free lifestyle shots, variations of a hero asset |

Generative providers (each needs the user's key or sign-in; never ask for a key in chat, and the
user sets it in their own shell):
- **OpenAI image models (ChatGPT, `gpt-image`)**: strong prompt following and text; supports a
  transparent background directly. Needs `OPENAI_API_KEY`.
- **Gemini (Imagen, Nano Banana)**: strong edits and image-to-image, character and product
  consistency from a reference. Through the API (`GEMINI_API_KEY`), or the `gemini` CLI with an
  image extension and its own sign-in.
- **fal** (FLUX and many others): the widest menu: fast drafts, upscalers, background removal,
  depth and normal estimation, material and texture models. Needs `FAL_KEY`.
- **Photoshop generative** (`generate_image`, `generative_fill`, through the Adobe MCP): Firefly,
  inside a PSD, good for extending or fixing a real photo. Uses the user's Adobe generative credits.
- **`/media-use`** (HyperFrames): images, music, voice and cutouts with HeyGen or free local tools.

**Ask before spending.** Before any paid call, tell the user which route, how many images (drafts
plus finals), and which credits it uses, and wait for a yes. Prefer one cheap draft batch to judge
direction, then finals.

## Recipes by asset type

- **Transparent cutouts** (a product, a prop, a fruit): generate on a flat, contrasting, evenly lit
  background ("isolated on a plain mid-grey background, soft even light, no shadow"), or use a model
  with native transparency. Then remove the background (`hf remove-background`, Photoshop, or a fal
  model) and check the edge for halos against both a dark and a light ground.
- **Seamless textures** (rind, paper, fabric, wood): ask for "seamless tileable texture, flat even
  lighting, top-down, no perspective, no shadows". Test by tiling 2×2 or offsetting by half
  (`ffmpeg -vf "crop,...,tile"` or PIL `ImageChops.offset`) and fix seams by blending or in Photoshop.
- **Equirectangular maps for spheres** (2:1): ask for an equirectangular unwrap, then check the
  left/right edges match and the poles aren't smeared, by wrapping it on the 3D starter's sphere.
- **PBR map sets**: from one albedo, derive the rest in code (normal by Sobel from luminance,
  roughness from inverted luminance, height from blurred luminance), or use a material model.
  Colour spaces as in `assets.md`.
- **Icons and symbols**: draw simple ones in code (SVG) or Illustrator for crisp vectors. If
  generated, ask for "flat vector icon, solid shapes, high contrast, plain background", then trace
  to SVG (Illustrator Image Trace) so it scales and animates as paths.
- **Photos and lifestyle images**: lock a style first (lens, light, palette, era) as a reusable
  prompt suffix, and use one reference image for consistency across the set. No real people's
  likenesses, no brands or logos other than the user's own.
- **Image sequences** (an object turning, a peel stage by stage): one camera angle and one light
  across every frame; generate from the same reference or seed, then align the frames by their alpha
  bounding boxes (`craft-2d.md`). When the action matters, prefer real 3D.
- **Backgrounds and plates**: generate at or above the delivery resolution (4K for 4K masters), or
  upscale, and keep them soft if they sit behind type.

## Free photoreal from the brand's own photos

Before paying for generation, look for the subject in the brand's existing photography (site hero
images, App Store art). If it's too small to cut clean tiles from (under ~600px of usable surface),
don't tile it: cut patches show edges and mirror-tiling shows kaleidoscope symmetry. Instead,
sample it: base colours (lift them, since the photo's own shading darkens them), speckle density
and size, streak direction, and the shape's proportions. Then draw the maps in code from those
numbers and let the 3D shape and light carry the realism.

## Use it directly

1. Save each result into `assets/` with a clear name (`orange-cutout.png`, `rind-albedo.png`).
2. Process: crop, remove the background, tile-test, upscale, derive maps. Keep the unprocessed
   original next to it.
3. Inspect: look at it (size, alpha, edges, artefacts, unwanted text or logos), and view it in place
   with a snapshot before building on it.
4. Record it in the scene sheet's Provenance line: route, provider and model, prompt, seed or reference, cost,
   and what processing was applied, so it can be regenerated or replaced.
5. Mark generated assets as generated when telling the user; they decide what ships.
