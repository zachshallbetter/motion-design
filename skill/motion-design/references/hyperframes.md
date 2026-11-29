# HyperFrames: the browser render path

HyperFrames (open source, `heygen-com/hyperframes`) renders an HTML composition frame by frame in
headless Chrome from time alone, and encodes with ffmpeg. Use it for type, UI, cards, layout-led
pieces, store previews and site loops, and with Three.js for lit 3D (`3d.md`). The Python frame path
(`scripts/pipeline.py`) stays the better choice for cut-out animation of supplied photographs.

Load the official `/hyperframes` skill when building a composition without a starter, or when using
captions, overlays, audio or registry blocks; the starters already follow its contract. Search
`/hyperframes-registry` before hand-building a named visual (grain, glitch, chart, camera move,
cursor, typing, carousel). `/media-use` gets or makes media; `/remotion-to-hyperframes` ports
existing Remotion, Lottie, Three.js or After Effects work. HyperFrames sends anonymous usage data by
default: tell the user once, and skip its `events` calls if they've turned it off.

## Commands

Pin the CLI for every command so a project re-renders the same way later. Use a function; a
variable such as `HF="npx ..."` fails in zsh, which doesn't split words:

```bash
hf() { npx --yes hyperframes@0.9.100 "$@"; }
```

| Need | Command |
|---|---|
| New blank project | `hf init <slug> --example blank --non-interactive --skip-skills --resolution <master preset>` |
| Lint, runtime and layout check | `hf check` |
| Frames to look at | `hf snapshot --at 0,1.5,3` (adds a final-frame snapshot; files land in `.hyperframes/artifacts/snapshots/<id>/`; contact sheets split past nine frames) |
| Draft | `hf render --quality draft --resolution <draft preset> --output renders/draft.mp4` |
| Master | `hf render --quality delivery --resolution <master preset> --fps 30 --output renders/<slug>.mp4` |
| A stretch only | `hf render --start <s> --end <s> ...` |
| Alpha for editors | `--format mov` (ProRes 4444) or `--format png-sequence` |
| Verify the file | `scripts/verify.sh <file> [--loop] [--expect WxH] [--max-fps N] [--min-s N] [--max-s N]` |

If the machine has a shared build or render queue, run renders through it. Don't use `hf cloud`,
`share` or `publish` unless asked: they upload the video.

| Destination | Draft preset | Master preset |
|---|---|---|
| Social reel 9:16 | `portrait` (1080×1920) | `portrait-4k` (2160×3840) |
| Mac App Store preview | `landscape` | `landscape` (only 1920×1080 is accepted) |
| Site hero, landscape video | `landscape` | `landscape-4k` |
| Square | `square` | `square-4k` |
| Any other size (4:5 feed, say) | omit `--resolution`: the composition's own size renders | same |

## Starting points

```bash
cp -R <skill>/templates/social-starter <project>                          # 9:16 reel, safe box built in
cp -R <skill>/templates/3d-starter <project> && (cd <project> && ./vendor-three.sh)   # lit 3D hero
```

Open the social starter as `index.html?guides` in a browser to see the safe box while laying out;
renders never show it. Keep projects outside any repository the user didn't name.

## Composition contract (breaking these gives blank or frozen frames)

1. The root has `data-composition-id`, `data-start="0"`, `data-duration`, `data-width`, `data-height`.
2. Every timed element has `data-start`, `data-duration` and `class="clip"`; paint order is `z-index`.
   `.clip` on a canvas stretches it to the frame: wrap a canvas in a timed div instead.
3. One paused GSAP timeline per composition, registered as `window.__timelines["<id>"]`; tweens at
   absolute times (`tl.to(el, vars, 1.5)`).
4. Deterministic only: no `Math.random()`, `Date.now()`, rAF loops or render-time fetches; seed any
   randomness. Canvas and WebGL draw from the `hf-seek` event's time.
5. One root composition per project folder: test variants go in their own folder (copies, not
   symlinks: the render server returns 404 for symlinked files).

**Fonts**: name a Google Fonts family and HyperFrames fetches and embeds it at render; brand fonts
load from `assets/fonts/` with `@font-face`. Never a bare generic stack: it's swapped for Inter, so
the preview and the render differ.

## Reading `check`

Fix every error. For social formats treat `outside_safe_zone` as an error (it knows each platform's
overlay). Expected and fine to leave: `nested_structure_needs_subcomposition` and
`timeline_track_too_dense` (Studio editing advice), `film_silent` and `audio_none` when there's no
sound, `dead_stretch` on a deliberate hold (add `data-hold`). `canvas_content_at_edge` means 3D
content reaches the frame edge: move it in unless it's meant to leave. `text_below_floor` means text
is under the readable size for the frame's short side (56px at 2160).

A passing check doesn't show how it looks: read the snapshots against the storyboard and, for 3D,
crop the render at full size at contacts, decals and shadow edges.
