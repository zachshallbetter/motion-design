# Motion Design

**Study how viewers perceive motion in interfaces.** This repository contains a motion taxonomy, a companion skill, and a lab for testing perception.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

## What is here

| Folder | Contents |
|---|---|
| `taxonomy/` | *Motion Design Taxonomy: From Origins to Craft*, exported to Markdown (v1.13 plus draft Cards K). Origins, style families, layout, camera, timing, blur, physics, light and sound; studio and practitioner chapters; technique cards with parameters, failure modes and checks. |
| `skill/motion-design/` | The motion-design skill (v3.0): `SKILL.md`, helper scripts, reference files and starter projects. Plans and builds short animations through a brief, direction, staged approvals, a scene model, material physics, and motion and performance checks, then renders them with Python frames or HyperFrames (HTML, GSAP, Three.js). |
| `lab/grip-to-release/` | The first lab exercise: three takes of one paper-dart throw on the same camera and artwork, with synced playback, frame stepping, a mark for the frame where the plane feels free of the hand, and the scene data to compare against. `site/` is the page; `src/` renders the frames. |

## Why the lab exists

A piece can satisfy every geometric check and still feel wrong. In the lab's three takes the dart is in contact until its
release frame and clear of the hand after it, every time. In the first take the hand is moving at 82 cm/s when the dart
leaves at 418 cm/s; in the other two the dart leaves at the hand's own speed. Only one of the three reads as thrown. The
skill's `handoff()` and `follow_through()` checks came out of that exercise.

## Using the skill

Zip `skill/motion-design/` and add it to Claude as a custom skill, or copy the folder into a skills directory. The
Python scripts need Pillow, NumPy and SciPy, and ffmpeg. The HyperFrames path and the starters need Node.js (the
HyperFrames CLI runs through `npx` and brings its own headless Chrome); the 3D starter fetches a pinned Three.js with
`vendor-three.sh`. `scripts/verify.sh` needs ffmpeg, ffprobe, and Python 3.11 or later with Pillow. Use
`--loop` to enforce the pixel-difference threshold for a seamless loop, or `--loop-expect designed`
for an intentional seam. See the [loop guide](skill/motion-design/references/loops.md) for the evidence it records.

## Running the lab locally

The lab needs Python 3 with NumPy and Pillow (`pip install numpy pillow`). The packed frames and metrics the page reads are already committed under `lab/grip-to-release/site/`, so to just view the lab:

```
cd lab/grip-to-release/site && python -m http.server      # then open http://localhost:8000
```

To regenerate the frames (about a minute on a laptop), render, then pack into what the page loads:

```
cd lab/grip-to-release/src
python build_frames.py          # writes frames/<take>_<nnn>.jpg (360 JPEGs, git-ignored) and metrics.json here
python - <<'PY'
import json, base64
for t in "ABC":
    json.dump([base64.b64encode(open(f"frames/{t}_{i:03d}.jpg", "rb").read()).decode() for i in range(120)],
              open(f"../site/frames/{t}.json", "w"), separators=(",", ":"))
PY
cp metrics.json ../site/metrics.json
```

The page reads `site/frames/A.json`, `B.json`, `C.json` (arrays of 120 base64 JPEG frames) and `site/metrics.json`. This sequence reproduces the committed files.

## Status and limits

- Numeric defaults in the taxonomy and the skill are starting points. Cards mark whether a value is documented or a working default; the draft Cards K have not been tested with viewers.
- Hands, faces and illustrated scenery drawn in code fall well short of drawn or generated artwork. The skill says so in its brief.
- The skill's v2.8 changes were tested function by function, not yet by a full production. The v3.0 HyperFrames path and
  starters were used in three productions before the merge; the merged skill as a whole has not yet run a fresh production.

## Third-party material

See `NOTICE.md`.

## Licence

MIT, see `LICENSE`. Third-party material listed in `NOTICE.md` keeps its own licence.
