# Tools: which one does which job

Choose per element and per shot, like a studio does. One piece often uses several. HyperFrames is
the default because it renders deterministically from code; reach for the others when they do a job
better, and bring their output back in as assets or clips.

| Job | Tool | How it comes back into the piece |
|---|---|---|
| Layout, type, UI, cards, 2D motion, cursors, timing of the whole piece | HyperFrames (HTML/CSS/GSAP) | it is the piece |
| Real 3D: objects that turn, deform, split, cast shadows | HyperFrames + Three.js (`3d.md`) | renders inside the composition |
| Hero 3D close-ups needing subsurface glow, true displacement, physics, fluids | Blender (MCP, when its tools load) | PNG/EXR sequence or ProRes 4444 clip, same camera and timing |
| AE-native looks (Trapcode-style particles, complex expressions, roto, tracking, warp stabilise), or a finished comp the user's editor will open | After Effects (MCP) | a rendered ProRes clip, or the `.aep` itself as the deliverable |
| Cutouts, retouching, compositing a style frame, texture and PBR map prep, generative fill (uses Adobe credits: ask first) | Photoshop (MCP) | PNG/PSD assets in `assets/` |
| Logos, icons, vector illustrations, paths for draw-on strokes and morphs | Illustrator (MCP) | SVG into `assets/` for HyperFrames, or AI/shape layers for After Effects |
| Media: music, sound effects, cutouts, transcripts, generated clips | `/media-use` | assets or clips |
| Ready-made effects (transitions, cursor moves, typing, shaders, carousels) | `/hyperframes-registry` | blocks installed as editable source |

## The servers behind these tools (Creative MCP, creativemcp.com)

- **Adobe MCP** (github.com/zachshallbetter/adobe-mcp, npm `adobe-mcp-*`): per-app servers for After
  Effects (164 tools), Photoshop (207), Illustrator (308), InDesign (423) and Premiere Pro (96,
  untested), or `adobe-mcp-suite` with all of them plus cross-app tools (Illustrator art into
  InDesign, exact swatches). They drive the apps through ExtendScript (Premiere through a UXP
  plugin), and can target the ArtCraft apps (EffectCraft, PhotoCraft, VectorCraft, FilmCraft)
  instead.
- **Blender MCP** (github.com/zachshallbetter/blender-mcp-rs): a Rust server plus a companion Blender
  add-on over loopback IPC. Its tools load only while Blender is open with the add-on enabled; when
  they fail to load, ask the user to open Blender, then reconnect.
- **Diagnose** with `creative-mcp doctor` (the series installer): it checks
  every server, which apps are reachable, and which clients have which servers.
- Read these repos' docs when a tool's behaviour matters; don't edit them from a motion project.
  Problems found there go to that repo as an issue.

## Working with the Adobe apps over MCP

- Check status with `probe: false` first; `probe: true` launches the app. Don't launch an app the
  user is working in without saying so.
- Work on a copy or a new document; never overwrite the user's files. Save outputs into the
  project's `assets/` or `renders/`.
- Each After Effects call is one undo step. Build comps with explicit layer names that match the
  timeline sheet, so the timeline sheet is the map of the comp.
- Destructive calls (delete layers, close documents, flatten) need the user's OK on unsaved work.

## Keeping several tools in sync

- **One camera**: when 3D comes from Blender and the rest from HyperFrames or After Effects, export
  the camera (position, target, field of view per frame) as JSON from one tool and drive the others
  from it, so composites line up.
- **One clock**: everything is authored in seconds at the piece's frame rate (30fps unless the
  destination says otherwise), with beats from the emotion curve as shared markers.
- **One colour pipeline**: sRGB for the delivery, linear for 3D lighting, and match the ground
  colour across tools so clips sit in the composite without edges.
- **Alpha handoffs**: ProRes 4444 or PNG sequences; never H.264 for anything that needs
  transparency.
