---
name: motion-design
description: Plan and build short animations and motion pieces (product shots and 3D heroes, cut-out animation from supplied images, logo and type animation, UI and explainers, loops, social shorts, store previews, site hero loops) through a brief, direction, staged approvals, a real scene model and motion checks, then render them locally with Python frames or HyperFrames (HTML, GSAP, Three.js) and verify the file. Use whenever someone asks for an animation, a video of something moving, a motion graphic, an animated short, or to animate images they supply, and whenever revising one.
---

# Motion design (v3.0)

This skill exists because the expensive mistake in motion work is building the wrong thing well. The session it came from spent thirty minutes producing a cartoon kid at a picnic when the person wanted a photographed pretzel dipped in cheese. Everything below is ordered to make that impossible: agree on the picture first, show cheap things before expensive ones, model the scene properly from the start, and check motion in ways that match what a viewer sees.

You cannot watch playback or hear audio. You see still frames. Treat that as a working condition to design around, and say so whenever you report on a result.

If `scripts/motion_tools.py` and `scripts/pipeline.py` came with this skill, import them before writing your own camera, easing, timeline, physics, render or inspection code. Rebuilding those is where a test run of v1 lost most of its 45 minutes.

**Reading order.** For the first reply, act on sections 1 and 2 only and send it before opening any script or reference. After the direction is chosen, read sections 3 to 14 and the two scripts. **What is bundled and what is not.** The bundled helpers cover only what recurs across projects: cameras, easing, timelines, gravity and air, rendering and checks. Machinery specific to one subject (a fold engine, a character rig, a fluid, a hand) is yours to build for the job, in the motion-test stage, with its time stated up front. Do not wait for a helper and do not treat its absence as a gap in the skill.

Open a reference file only when its trigger in section 15 applies, and section 16 only when work will be delegated.

**Two render paths, one process.** Python frames (`scripts/pipeline.py`) suit cut-out animation of supplied photographs and anything drawn per frame. HyperFrames (`references/hyperframes.md`) renders HTML, CSS and GSAP from time alone, with Three.js for lit 3D (`references/3d.md`); it suits type, UI, cards, layout-led pieces, store previews and site loops, and has starters in `templates/`. After Effects, Blender, Photoshop and Illustrator join for the jobs they do better (`references/tools.md`). The brief, approvals, scene sheet, checks and reporting below apply to every path.

## 1. Brief before anything is built

Do these in the first reply, before any tool work beyond looking at what was attached. Hard cap for a one-line request: about 90 words, made of the restatement, up to three one-line directions and one question. Method, limits, defaults and next steps go in the reply after they choose; mention a limit now only if it rules out what they asked for. Two test runs both overran this, so count the words.

1. **Restate the request in one line**, using only what was asked.
2. **Separate asked from added.** Characters, a setting, a story, narration, music, a twist: each needs a yes. "A pretzel dipped in cheese" contains no person, no park and no plot.
3. **Ask for the picture, as one question:** "What do you picture: a reference image or clip, or one of these?" followed by two or three one-line directions. The directions are themselves the request for a yes; whatever a chosen direction names is approved, and nothing beyond it.
4. **Choose the method from the reference, not from the tool in hand.** With no reference yet, choose it in the second reply.

| What the reference looks like | Method | Honest limit to state |
|---|---|---|
| Photographs or supplied artwork that should move | Cut-out compositing: their images as sprites in a scene | Photos do not deform; liquids and cloth will not flow |
| Flat shapes, type, logos, charts, UI, cards, screens | Animation drawn in code: HyperFrames (`templates/social-starter`, `references/hyperframes.md`) for layout and type, Python frames for drawn work | Looks designed, not filmed |
| Solid objects turning, real lighting | 3D: Three.js inside HyperFrames (`templates/3d-starter`, `references/3d.md`), or Blender for hero close-ups (`references/tools.md`) | Models are built or supplied; check for a GPU; photoreal needs real or sampled textures (`references/generation.md`) |
| Hand-drawn or painted illustration with figures, hands or faces that must act | Supplied drawings as replacement poses (several per action), or a generator | Code cannot draw convincing hands or faces; ask for the poses or scope them out |
| Live-action realism, fluid motion, faces | A video generator | Not available unless the session has one; say so and offer the nearest method |

5. **Destination, in the second reply** unless the request names it: social reel, store preview, site loop, landscape video or an editor handoff. Read `references/destinations.md` before the scene sheet and state any rule that changes the request (an accepted size that differs from the one asked for, a store's screen-capture rule, safe areas, a loop).
6. **Preflight for real, in the second reply.** The first reply normally makes no capability claims and needs no tools. The exception: when the request hinges on a capability (realistic hands or faces, live-action footage, a named tool), run a short check first and state the limit in the first reply. Before the scene sheet, run the checks (renderer, GPU, ffmpeg, fonts, sound tools, seconds per frame) before saying what is possible. Do not claim a check you did not run.

**When a reference is supplied** (a storyboard, a clip, artwork), skip the directions and ask the one thing it leaves open: whether it is a plan to follow or artwork to use, and what to do about any part the tools cannot do well. The cap for this reply is about 150 words.

If another animation skill or template is named, read it, but still do this brief.

## 2. Decision boundary

Decide alone: easing, exact frame timings, small position tweaks, render settings, code organisation.

Ask first: adding or removing anything visible (a surface with a pattern, a backdrop or a new colour all count), changing the sequence of events, format, duration or style, departing from how the action is really done, and any step that will overrun its time budget. A general request such as "model it as a real space" does not approve specific additions; list them.

**When told to run through without stopping,** the stops are waived, not the approvals. Choose the least-added version of each open decision, build it, and list every addition and departure at the top of the report as still needing a yes, each with the cheap alternative. Record reversible creative decisions once, in a list, as you make them; reserve a stop for a change that would materially alter the assignment.

When a note is ambiguous, state your reading in one line and act on it only if being wrong is cheap.

## 3. The scene sheet

**Production pieces get direction first.** For anything beyond a one-shot test (a campaign film, a store preview, a brand loop), write the treatment and the emotion curve and make two to four style frames before the sheet, and show them with the storyboard (`references/direction.md`). Choose the tools per element at the same time (`references/tools.md`). A physical action also runs the realism gate first (`references/realism.md`).

Write this as the first act after the direction is agreed, before the storyboard, and save it as a file. A scene sheet written after the build is a report, not a plan. Keep it current: it is the shared source of truth and it prevents guessing sizes and directions from pixels. Skip fields the request makes obvious; ask about the rest in one message.

```
SCENE SHEET
Request (their words):
Destination:   where it plays and the rules that come with it (references/destinations.md)
Treatment:     spirit, goal, big idea; emotion curve: feeling and energy per beat (references/direction.md)
In the scene:                    NOT in it:                 added by me (needs a yes):
Reference:                       format / duration / fps:
Lineage:       references they named and what is borrowed from each (leave blank if they gave none; do not invent any)
Style:         family, then line, shape language, palette, surface, cadence, edge quality, one material vocabulary
Layout:        aspect, safe area, focal point per beat, depth layers, screen direction
Volume:        units, axes, stage bounds, surfaces (section 6)
Objects:       real size, pivot, active end, what each is attached to
Materials:     per object: material, mass, and its answers to the four material questions (section 9)
Constraints:   what must never happen (section 6)
Camera:        angle, lens, shot list, moves (section 7)
Light:         key direction and softness, fill, ambient (section 8)
Timeline:      named beats (setup, action, reaction, hold) as markers; events hang off markers (section 9)
Intent:        one sentence per beat: what the subject is doing or feeling, and what the viewer should notice
Blur / optics: shutter or smear rule, depth of field, lens artefacts present or absent
Human trace:   which imperfections are kept on purpose, which removed
Remember:      what the audience should take away: how it is done, how a moment feels, or the last image
Shots:         each shot with its one job; no two the same
Object states: a row per object across the shots; every change shown or safely implied (demonstration, compression or montage)
Method:        per element: look, production method, motion behaviour
Frame edges:   where things enter, leave and are cropped; no limb or sleeve ends inside the frame
Risks:         every distinct performance or continuity risk, each with its test and pass condition
Polish:        the three moments where weak work would hurt most
Provenance:    each supplied or outside element, its source and terms
How a person would do each action:
Departures from the real thing (need a yes): simultaneous where a person is sequential, skipped steps, slowed or cheated physics
Sound:
Done means:
Open issues:                     Version log:
```

The sheet is complete when every row of the specify-and-verify table in section 13 has an answer. For each technique the sheet names (a push-in, parallax, a smear, a rack focus, type animation, a loop), find its card in `references/technique-cards.md`, copy the parameters into the sheet and add the card's check to the verify table. `references/taxonomy.md` lists the options for each field (style families, shot sizes, lens, easing, blur, light); read it when a field is blank and you are about to guess.

## 4. Stages, each approved before the next, each with a time budget

| Stage | What you send | Budget | Rule |
|---|---|---|---|
| Brief | The first reply (section 1) | 3 min | Wait for their answer. |
| Read and plan | Nothing; read sections 3 to 14, the scripts and any triggered reference | 5 min | After the direction is chosen. Log it as its own stage. |
| Scene sheet | The sheet, as a file | 3 min | Before any drawing. Lists additions and departures for approval. |
| Storyboard | One rough still per beat in the brief, in the brief's aspect, one line under each | 5 min | Sketches or crude composites. Do not build the real scene to make it. |
| Risk tests | A short test for every distinct risk on the sheet (a contact, a grip, a release, a join, a material, the look), each with its pass condition written first | 10 min, plus about 3 per extra risk | One hard moment does not prove a film. A failed test changes the plan before the full pass. See `references/review.md` |
| Full pass | The whole piece at preview size | 10 min | Confirms pacing; run every check here |
| Finish | Final resolution; sound only if it was asked for or approved | 10 min | Re-run the checks on the final file, not only the preview |

The budgets suit one shot of about ten seconds. For more, set your own before starting and write them in the log: add about a third per extra shot to the full pass and the finish. Say the expected time before starting a stage. If you hit the budget, stop, send what exists and say what is left. Stop at the end of each stage even when sure, unless the person has said to run through.

### Commands and loop limits

When `scripts/pipeline.py` is present, use its one-call commands; do not write a render loop, an ffmpeg pipe or a video checker yourself.

| Need | Command |
|---|---|
| What can this machine do, how slow is a frame | `preflight(frame)` |
| Track a stage against its budget, across separate commands | `python scripts/pipeline.py start storyboard 5`, then `stop`, and `report` at the end; `pause` and `resume` around any interruption. It writes `stage_log.json` in the current folder and measures wall time, so start a stage before its first action |
| Storyboard sheet from rough panels | `storyboard(panels, captions, "storyboard.jpg")` |
| Preview or final, all cores, safe file naming | `render(frame, n, fps, size, path)`; declare `frame(i, size=...)` and one function serves both sizes |
| Re-render one stretch only | `render(..., start=a, end=b)` then join the segments |
| Faults in a rendered file, plus strips to look at | `check_video(path, strips={"throw": (237, 255)}, holds=[(150, 156)], subject="lighter")`: `holds` exempts intended pauses, `subject` keeps a shadow or glow from counting as the subject. Cuts are detected and skipped by the motion tests. For shots where the picture fills the frame (textured ground, scenery), pass `full_bleed=True`: the subject tests do not apply there, so test the subject with `subject_contrast` and scene-data boxes |
| A copy small enough to send (the final render is the master) | `deliver(path, max_mb=20)`; add `height=720` for a phone copy |
| Does the subject separate from its background | `subject_contrast(frame, box)` with the box from scene data, at every beat |
| A film with more than one shot | `check_shots(path, shots, boxes)`: shot ranges, intended holds and approved exits, the subject's box from scene data; reports per shot and writes a pair sheet for every join. `file_health(path)` gives the decode-level facts alone |
| A release, throw or hand-off | `handoff(holder_pos, object_pos, release_frame, fps)` and `follow_through(...)` in `motion_tools.py` |
| A cut | `cut_match(a, b)` on the subject either side of it |
| Old against new after a revision | `compare([old, new], frames, out)` |
| How it looks on a phone | `at_size(path, out, width=390, frame=f)` |
| Exact full-size frames from a file | `grab(path, [184, 200])` |
| Join re-rendered segments or separate shots without re-encoding | `join(["a.mp4", "b.mp4"], "out.mp4")` |
| Faceted 3D subjects (folded paper, boxes, cards) | `draw_facets(img, cam, facets)` and `ground_shadow_pts(points)` in `motion_tools.py` |
| A HyperFrames build: check, snapshots, draft, master | `hf check`, `hf snapshot`, `hf render` (`references/hyperframes.md`) |
| Facts, expectations and the loop seam of any rendered file | `scripts/verify.sh <file> --loop --expect WxH --max-fps 30 --min-s N --max-s N` |

Loop limits, so checking does not become the work:

- Preview at 360 px on the short side, in the brief's aspect, until the motion is right. Render the final size once.
- If one frame takes more than about 0.3 s at preview size, simplify the drawing before going on; a slow frame multiplies through every loop.
- At most two check-and-fix rounds per stage. After the second, send it with the remaining faults listed by frame number and carried as open issues. One further round is allowed only for a blocking fault: the subject missing or unreadable, a blank stretch, or a broken constraint. Log it as a third round and say why.
- Fix in batches: collect every fault from one check pass, fix them together, check once.
- Run geometry constraints on scene data (positions and sizes), not on pixels, wherever the scene data can answer the question.
- After a fix, re-render only the affected stretch.
- Look at strips and crops for the three or four hardest moments, not for everything.
- Build the scene model once, in the motion-test stage, and reuse it unchanged for the full pass and the final. The storyboard never needs it.
- Anything that depends on the previous frame (a lagging camera, a simulation) is computed once from frame 0 and cached, so frames stay independent and segments re-render correctly.
- One look per check round: put the strips, crops and silhouettes for that round on a single sheet and read it once.

## 5. Asset intake

When images are supplied, audit before animating and report it.

- Transparency clean; empty margins trimmed (margins make things float above their shadows).
- Which pieces belong together and whether they reassemble. Register pieces onto the whole by position, rotation and scale; report coverage as a percentage.
- Each sprite's pivot, active end (the end that is dipped, held, pointed) and real size. Ask if unclear.
- Paired states (dry and wet, whole and bitten, full and empty) share a canvas so swaps do not jump.

Then say what is missing and what each missing piece would fix: the whole object, its parts, each state, liquids at several drip stages, containers at several fill levels, debris, the surface, recorded sound.

To make what is missing, go code first, then local tools, then generation, and ask before any paid generation: route, count and credits (`references/generation.md`). Check in every asset, supplied or made, against `references/assets.md` (colour spaces for PBR maps, cutout edges, tile tests) and log its source on the scene sheet's Provenance line. The brand's own photography often carries enough to sample from before generating anything.

## 6. Volume and constraints

Define the space before placing anything in it.

- **Units and axes.** Real units (cm). X right, Y up, Z toward the camera. Origin on the main surface under the subject.
- **Stage bounds.** A box the action stays inside, and the frame-safe area it projects to (keep the subject within about 90% of the frame unless an exit is planned).
- **Surfaces.** Each floor, table or wall as a plane with a height. Put a floor through the centre of a round base, not at an image's bottom edge.
- **Extents.** Each object's real width, height and depth, so size on screen comes from distance and never from a hand-set scale.
- **Depth order.** Draw back to front. Split containers into back and front so contents sit between.

Write constraints as tests that run on every frame, then let them fail loudly:

| Constraint | Test |
|---|---|
| Nothing below a surface | lowest point of every object >= surface height |
| Rests in contact | gap between underside and surface (and its shadow) under about 1 px while resting |
| No interpenetration | objects, or parts of one object, do not pass through each other |
| Fits the opening | width of whatever is inside a container, at that depth, less than the opening |
| Attached things stay attached | a held or hinged part keeps its distance to its parent |
| Stays in frame | subject inside the safe area except for a planned exit |
| Stays in the stage | positions inside the stage bounds |

Build rules that follow from this: one scene description file that every change edits; every frame a pure function of its frame number with randomness seeded per object; sizes scale with output height; a preview path and a final path; the ability to re-render one segment.

## 7. Camera

- **Choose the angle that shows the subject's defining silhouette.** Ask "would someone recognise this object from this frame alone?" at several points. A paper dart seen from behind and above is a triangle.
- **Read pitch from the reference** when there is one: a circle on the floor that appears h tall and w wide gives sin(pitch) = h / w.
- **Write a shot list:** framing, what the viewer should read in it, and how it ends. Every move has a reason (follow, reveal, emphasise).
- **Ease every move.** No linear starts or stops. Hold still, or nearly, while something must be read; move between reads. A ramp that is not the point of the shot can run before the first frame and after the last (pre-roll and post-roll) and be trimmed, as camera operators do; ease on screen only when the ramp itself is seen. Constant speed is right for whips, swish pans and deliberate glides. Judge an ease on the speed curve, not the position curve. Ease every axis of one move on the same timing so the path stays clean.
- **Limits.** Subject between about 25% and 85% of frame height in its main shots. A slow overall drift, one or two closer framings, a small push on impacts.
- **Depth cues.** Perspective scaling, overlap, contact shadows, slight size change as things approach.
- **Which camera.** `Camera` is for one fixed tabletop view. For anything that tilts, follows a subject or cuts between views, use `LookAtCamera` with keyed shots through `shot_at`, and give a followed subject a little lag so the camera does not lock to it. Test framing with `frame_box` on scene points before rendering.

## 8. Lighting

- **Define it once:** key direction, key softness (how large the source appears), fill level, ambient level. Read these from supplied images when there are any: where highlights sit, how hard shadow edges are.
- **The same light shades objects and casts every shadow.** Shadows fall opposite the key; soft keys give soft shadows nearly underneath.
- **Shadows soften and fade with height;** contact shadows are tight and dark.
- **Separate the subject from the background** by value or colour, and give two-sided things two tones so their orientation reads (white paper on both faces hides a fold).
- **Materials respond differently:** rough things spread highlights, glossy things keep them small and bright. Use supplied roughness and normal maps if given.
- **Sprites that turn need relighting.** Estimate normals from the silhouette, divide out the photo's baked light and reapply the scene light, gently.

## 9. Timing: timelines, easing, physics, materials

**Timeline.** Name every event with a start and a duration, relative to other events where possible ("wing B starts 0.1 s before wing A lands"). Overlap actions: the next thing begins before the last has settled, secondary parts lag the primary by a few frames, and nothing starts and stops on the same frame as something else unless it is an impact.

**Pass order.** Decide timing (how many frames an action takes) before spacing (how the movement is spread across them). Work in passes and review the whole move after each: keys, then breakdowns, then in-betweens. The storyboard is the key pass; the motion test proves the hardest breakdown.

**Markers.** Keep one master timeline of named beats and hang every event off a marker, never an absolute time, so a retime is one edit: `Markers(fps).beat('action', 1.2).beat('reaction', after='action', gap=0.8)`, then `m.move('action', +0.3)`. Decide the beat first, then animate to it. With music, `frames_per_beat(fps, bpm)` gives the grid; land hits on beats.

**Surprise and holds.** Show a cause about a fifth of a second before its impact (`surprise_lead(fps)`, 5 frames at 24 fps); earlier reads as telegraphed. Set a calm pose before any big reaction so there is something to break. Tune by trimming: cut a hold by two frames, add two, keep whichever strip reads better. Cut anything that stalls.

**Easing.** Use cubic bezier curves, as in CSS, so the feel of each move is a named, adjustable choice.

| Feel | Bezier (x1, y1, x2, y2) | Use for |
|---|---|---|
| Ease in-out | .42, 0, .58, 1 | Camera moves, calm repositioning |
| Ease out | 0, 0, .2, 1 | Arrivals, things thrown or pushed |
| Ease in | .4, 0, 1, 1 | Departures, falls starting |
| Overshoot | .34, 1.56, .64, 1 | Landing and settling, pop-ins |
| Anticipate | .36, 0, .66, -.56 | Wind-up before a fast move |

**Physics, where behaviour should be governed and not posed.** Key the intent (where it starts, what launches it), then simulate the consequence.

| Behaviour | Model |
|---|---|
| Thrown, dropped, splashed, crumbs | Ballistic path with gravity, landing on a surface, optional bounce and friction |
| Settling after a move | Damped spring toward the target |
| Hanging or held things | Pendulum or spring that lags the parent's motion |
| Liquids | Strands that thin and break at different lengths, droplets, a surface that heaves and settles |
| Sliding to rest | Speed decaying with friction |

**Material response.** The same move reads differently in paper, card, steel or jelly, so every object gets a material and a mass in the scene sheet, and four questions answered before it is animated. `MATERIALS` in `motion_tools.py` gives starting values; `references/materials.md` has the full table and notes per action.

1. **Does air matter?** Compute `terminal_velocity(mass_g, area_cm2)`. Under a few metres per second, air governs: no clean gravity arcs. A flat sheet sways and rocks down (`flutter_fall`); a winged shape flies (`glide`). Dense things ignore air and use `ballistic`.
2. **How does it bend?** Stiff sheet (paper, card, foil) bends only along a crease: each flap is a rigid panel turning on a hinge, layers stack and get thicker, and a fold reopens a little unless pressed (`crease`). Soft sheet drapes and lags. Solids do not bend; jelly and rubber wobble at one frequency and settle slowly.
3. **How does it start and stop?** Mass sets the lead-in and the overshoot: heavy is slow to start, slow to stop and barely overshoots; light follows the hand at once, then trails and flutters in the air.
4. **What happens at contact?** Bounce, slide, stick or splash, from the material's restitution and friction, with the matching sound.

**Forces behind an action.** Pose the cause, simulate the response. A throw is a wind-up, an acceleration over about 0.15 s, and a release at hand speed in the hand's direction. Flight needs speed for lift: released faster than `glide_speed()` it climbs, slows, dips and settles into a steady sink; released slower it noses down. Drag bleeds speed the whole way. A turn is a bank first, then the path curves. Nose-heavy, narrow shapes fly fast and straight; broad, light ones float and wander. If real speed is too fast to read, slow the whole shot (a time remap, listed as a departure), never gravity alone.

Keep it deterministic: closed-form motion from the launch frame, or a fixed-step simulation cached from frame 0.

```python
def bezier(x1, y1, x2, y2):
    """CSS-style cubic-bezier easing. Returns f(t) for t in 0..1."""
    def f(t):
        t = min(1.0, max(0.0, t)); lo, hi = 0.0, 1.0
        for _ in range(26):
            u = (lo + hi) / 2
            if 3 * (1 - u) ** 2 * u * x1 + 3 * (1 - u) * u * u * x2 + u ** 3 < t: lo = u
            else: hi = u
        u = (lo + hi) / 2
        return 3 * (1 - u) ** 2 * u * y1 + 3 * (1 - u) * u * u * y2 + u ** 3
    return f

EASE = {"in_out": bezier(.42, 0, .58, 1), "out": bezier(0, 0, .2, 1), "in": bezier(.4, 0, 1, 1),
        "overshoot": bezier(.34, 1.56, .64, 1), "anticipate": bezier(.36, 0, .66, -.56)}

def spring(t, freq=3.0, damping=0.35):
    """0 -> 1 with a decaying overshoot. t in seconds since the move ended."""
    import math
    w = 2 * math.pi * freq
    return 1 - math.exp(-damping * w * t) * math.cos(w * math.sqrt(max(1e-6, 1 - damping ** 2)) * t)

class Timeline:
    """Named events in seconds. add('fold', 0.5, 1.2); add('press', dur=0.3, after='fold', offset=-0.1) overlaps by 0.1 s."""
    def __init__(self, fps=30): self.fps, self.ev = fps, {}
    def add(self, name, start=0.0, dur=1.0, after=None, offset=0.0):
        if after is not None: start = self.ev[after][0] + self.ev[after][1] + offset
        self.ev[name] = (start, dur); return self
    def p(self, name, frame, ease=None):          # progress 0..1 of an event at a frame
        a, d = self.ev[name]; t = min(1.0, max(0.0, (frame / self.fps - a) / d))
        return ease(t) if ease else t
    def active(self, name, frame): a, d = self.ev[name]; return a <= frame / self.fps < a + d
    def since(self, name, frame): a, d = self.ev[name]; return frame / self.fps - (a + d)   # seconds since it ended
    def end(self): return max(a + d for a, d in self.ev.values())

def ballistic(p0, v0, t, g=981.0, floor=0.0, bounce=0.0, friction=0.6):
    """Position (x, y, z) at time t for something launched at p0 with velocity v0 (cm, cm/s, Y up). Returns (pos, at_rest)."""
    x, y, z = p0; vx, vy, vz = v0
    for _ in range(12):
        disc = vy * vy + 2 * g * max(y - floor, 0.0); tl = (vy + disc ** 0.5) / g
        if t < tl: return (x + vx * t, y + vy * t - 0.5 * g * t * t, z + vz * t), False
        x, z, t, y = x + vx * tl, z + vz * tl, t - tl, floor
        vy = bounce * disc ** 0.5; vx *= friction; vz *= friction
        if vy < 8.0: break
    return (x, floor, z), True
```

```python
class Camera:
    """Floor-aware camera. sin_pitch = height/width of a circle lying on the floor in the reference image."""
    def __init__(self, origin_xy, sin_pitch, dist=2600.0):
        self.ox, self.oy = origin_xy            # screen position of the world origin (on the floor)
        self.sp, self.cp, self.d = sin_pitch, (1 - sin_pitch ** 2) ** 0.5, dist
    def project(self, X, Y, Z):                 # X right, Y up, Z toward the camera
        k = self.d / (self.d - Z)               # size from distance
        return self.ox + X * k, self.oy - k * (Y * self.cp - Z * self.sp), k
```

## 10. Classic animation vocabulary

These are the standard devices of hand animation and motion graphics. Know them by name, choose them on purpose, and say which ones a piece uses. Match the dose to the style: a cartoon or a logo can take a lot of exaggeration; a photographed product takes very little squash and no smears, but still needs timing, arcs, overlap and holds.

**The twelve principles**

| Principle | What it means in practice |
|---|---|
| Squash and stretch | Shape changes with force while volume stays constant: flatten on impact, lengthen at speed |
| Anticipation | A small move the opposite way before the main one, so the viewer sees it coming |
| Staging | One idea per moment, shown from the clearest angle, with nothing competing |
| Straight ahead / pose to pose | Simulate what should be free (debris, liquid); key and ease what must hit marks |
| Follow through and overlap | Parts stop at different times; loose parts keep going, drag behind and settle |
| Slow in and slow out | Spacing bunches at the start and end of a move; this is what easing curves encode |
| Arcs | Natural motion travels on curves, not straight lines between keys |
| Secondary action | A smaller motion that supports the main one without stealing it |
| Timing | How many frames an action takes decides its weight and mood |
| Exaggeration | Push pose, speed or scale past literal until it reads, then stop |
| Solid drawing | Forms keep believable volume, weight and perspective as they turn |
| Appeal | A clear, pleasing design and silhouette that someone wants to look at |

**Time devices**

| Device | What it is | Use it for |
|---|---|---|
| Delay / offset | An item starts some frames after another | Any group; the offset is what makes it feel alive |
| Stagger / cascade | A fixed delay repeated down a list | Type, lists, grids, repeated parts |
| Wait / hold | Nothing moves for a beat | Letting something be read; the pause before a payoff |
| Moving hold | A pose that keeps drifting slightly | Avoiding a dead freeze during a hold |
| Beat and accent | Events land on a steady pulse, with a few strong hits | Rhythm, sync to sound |
| Hitstop / impact freeze | Time stops for 2 to 4 frames at a hit | Selling force |
| Cushion / settle | A few frames of damped overshoot at the end | Weight on arrival |
| Time remap | Speed changes within a shot (ramp, slow motion, reverse) | Emphasis; fitting action to a length |
| Loop | Author equal values at the start and end keys, join position, direction and speed (travelling motion excepted), then render without the duplicate frame: a 180-frame loop is frames 0 to 179. Give every layer a whole number of cycles of one shared period | Anything meant to repeat |

**Frame devices**

| Device | What it is | Use it for |
|---|---|---|
| Ones, twos, threes | A new image every 1, 2 or 3 frames | Twos for a crisp hand-made feel; ones for fast action and all camera moves |
| Motion blur | Each frame averages a slice of time (shutter) | Fast moves at smooth frame rates; keeps them from strobing |
| Smear | One or two frames where the form is stretched along its path | Very fast moves in stylised work |
| Multiples / doubles | Several faded copies of the subject in one frame | Speed, vibration, a whip or shake |
| Speed lines, trails, echo | Marks or ghost images left behind the motion | Direction and energy |
| Impact frame | One frame of flash, inverted or simplified colour | A hard hit |
| Breakdown | The in-between pose that defines how A becomes B | Controlling the arc and which part leads |
| Drag, lead and follow | One part leads, the rest follows in a wave | Tails, cloth, hair, cables, text on a path |

**Motion-graphics staples**

| Device | What it is |
|---|---|
| Parenting and nulls | Children inherit a parent's motion; an invisible controller moves a group |
| Graph editing | Shaping the value or speed curve of a property; bezier easing is this, numerically |
| Path animation | Moving along, drawing on, or trimming a curve |
| Morph | One shape interpolates into another with matched points |
| Mask and matte reveals | Something appears through a moving shape or wipe |
| Parallax | Layers at different depths move at different speeds |
| Rack focus and depth of field | Focus shifts attention between depths |
| Wiggle and noise | Seeded random variation for hand-held, organic or jittering motion |
| Transitions | Cut, match cut, wipe, push, zoom-through; each one should be motivated |
| Camera shake | A short decaying offset on impact, a few pixels, alternating direction |

Helpers in `scripts/motion_tools.py`: `stagger`, `on_twos`, `hitstop`, `squash`, `motion_blur`, `smear`, `multiples`, plus `Timeline.add(..., after=, offset=)` for delays, waits and overlaps.

## 11. Motion craft

- **The person test.** For every action ask how a person would do it with their hands and what the object does afterward: which end goes in, which way it is turned to use or eat, where liquid runs. This catches eating from the wrong end and folding a wing through a desk.
- **The intent test.** Before animating a beat, say in one sentence what the subject is doing or feeling. Squash, arcs and easing are means; the check is whether the move communicates that sentence, not whether a pose was hit. If it only shows it, change the motion leading in.
- **One family.** Do not mix style parameters across families (photoreal blur on a flat cut-out, glossy generated elements beside handmade ones). Added elements inherit the material look of the main ones.
- **Fewer, better shots.** Every shot has a setup cost regardless of length; plan the shot list down before building.
- **Symptoms.** When a note describes a feeling ("weightless", "detached", "pasted on"), look it up in `references/repair-index.md` before changing anything.
- **Weight.** Heavy things start and stop slowly and barely overshoot; light things start fast and flutter. Anticipation before a fast move, overshoot and settle after, a slight give on contact.
- **Hand-held things drift** and react when something is pulled off them; they do not bob on a sine wave.
- **No identical cycles.** Vary duration, path, count and framing of repeats; speed up as the piece goes on.
- **Secondary motion sells materials.** Debris needs varied size, mirrored and rotated copies, tumbling and a landing. Paper curls, cloth lags, liquids string.
- **Sound follows picture.** Lock timing, then drive sound from the same timeline. Synthesized effects are a known weak point; say so and ask for recordings. Treat sync as a tolerance (audio two or three frames off looks sloppy), not an offset to add. Build a sound as a base recording plus sweetening layers. Sonic logos are short, a few seconds or less (Mastercard's ad version is 3 s). A music or audio loop is a whole number of bars cut on a downbeat at the working tempo, with a stated tail strategy: let the tail finish before the loop end or blend it into the start. Sources disagree on crossfade length (5 to 50 ms against 0.5 to 2 s for pads), so choose one and say which.

## 12. Seeing motion without playback

Small contact sheets hide most faults. Before sending a full pass:

- **Full-size frames** at the busiest moments and **close crops of every contact point** (where things touch the floor, a rim, each other). Make crops with `crop_check` and confirm each one contains its subject; a crop of empty background proves nothing.
- **Strobing:** a subject that jumps more than about half its own length in one frame, with no blur, strobes (`strobe_risk`, and `strobe_risk_frames` in `check_video`). Add motion blur, a smear or multiples if the style allows, or slow the move.
- **Holds:** a pause should drift slightly (`moving_hold`), and be declared in `holds=` so the frozen test still catches accidents.
- **A strip of consecutive frames** across each fast action. Onion-skin overlays only help when the camera is still; with a moving camera use strips.
- **Speed plot or table** of the subject's screen movement per frame across each key action, to see spacing.
- **Every constraint test from section 6, on every frame,** plus blank and frozen frames. Run them on the preview and again on the final file.
- **Readability:** at five evenly spaced frames, is the subject recognisable on its own?
- **Acting at every contact and release:** the last held frame, the first free frame, the silhouette and which digit is in front at contact, the follow-through. `handoff` and `follow_through` give the numbers; a release can satisfy the contact geometry and still read as launched by nothing. Procedure in `references/review.md`.
- **Joins as pairs:** judge each cut by its last frame out beside its first frame in (`check_shots` writes the sheets, `cut_match` lists what jumps). Lettering that arrives over a moving subject is an overlay on that shot, not a new shot.
- **Viewing size and comfort:** `at_size` for the smallest subject, finest line and lightest lettering, on the delivery copy too; no more than three flashes in any second (`flash_risk_seconds`).
- **Contrast:** at every beat, `subject_contrast` on the subject's box. A subject within about 30 levels of what is behind it disappears; change a value or add an edge before rendering the final, not after. `silhouette` only works on a plain ground; on full-frame shots use the scene-data box.
- **Delivery:** the final render is the master. Send a `deliver` copy under about 20 MB; grain, hatching and noise textures multiply file size.

```python
import numpy as np
from PIL import Image

def strip(frames, path, height=640):            # consecutive frames side by side, large enough to read
    fs = [f.resize((int(f.width * height / f.height), height)) for f in frames]
    out = Image.new("RGB", (sum(f.width for f in fs), height), "white"); x = 0
    for f in fs: out.paste(f, (x, 0)); x += f.width
    out.save(path, quality=88)

def onion(frames, path):                        # darkest-pixel overlay; only meaningful with a still camera
    a = np.stack([np.asarray(f.convert("RGB")) for f in frames]).min(0)
    Image.fromarray(a).save(path, quality=88)

def frame_faults(prev, cur, background=255, edge=3):
    """Returns a list of problems for one rendered frame (RGB PIL images)."""
    c = np.asarray(cur.convert("L")).astype(int); faults = []
    if c.std() < 2: faults.append("blank")
    if prev is not None and np.abs(c - np.asarray(prev.convert("L")).astype(int)).mean() < 0.02: faults.append("frozen")
    fg = np.abs(c - background) > 12
    if fg[:edge].any() or fg[:, :edge].any() or fg[:, -edge:].any(): faults.append("subject touches top or side edge")
    return faults

def sprite_audit(path):
    """Transparency and margin report for one supplied image."""
    im = Image.open(path).convert("RGBA"); a = np.asarray(im)[..., 3]; bb = im.getbbox()
    return {"size": im.size, "has_alpha": bool((a < 250).any()), "bbox": bb,
            "margin_px": None if bb is None else (bb[0], bb[1], im.width - bb[2], im.height - bb[3])}
```

## 13. Reporting and feedback

Each time you send a version:

- One line on what it is, then what changed, each change tied to the note that asked for it.
- What you checked and how, on which file, and what you could not check (playback, sound). Say which kind of review took place: stills and strips, or a person's playback. When only stills were reviewed, ask for one specific judgement ("on which frame does it feel free of the hand?"), not a general opinion.
- For a revision: each note tied to its shot, frame range and version, with `compare` sheets of old against new at the same frames.
- What is still weak, and what asset or decision would fix each item.
- How long it took against the budget.
- At the finish: every deliverable the destination needs (cut-downs, an alpha file, a poster frame, a loop-safe copy, the project file when a tool built a shot), each with `scripts/verify.sh`'s printed facts.
- At most one question.

**Specify and verify.** A piece is specified when each row has an answer in the scene sheet, and verified when each check has been run on the final file. Report the table, with "not checkable from stills" where that is the truth.

| Layer | Verify |
|---|---|
| Lineage | Reads as related to the references, not a copy |
| Style | One family throughout; no parameter borrowed from another |
| Layout | `silhouette()` thumbnail of each key frame has one clear subject, inside the safe area; `subject_contrast` passes at every beat |
| Camera | Screen direction and axis stay consistent across cuts; each move is motivated and settles |
| Timing | Hits land on beats; nothing starts or stops at constant speed unless intended |
| Timeline | Moving one marker retimes everything that hangs from it |
| Blur and optics | Fast moves neither strobe nor smear by accident; blur never hits the subject carrying the message |
| Physics and volume | Volume holds under squash; resting objects stay in contact with shadows attached |
| Light | Same light logic in every shot and every layer |
| Sound | Every impact has a sound and every sound a visible cause |
| Human trace | Nothing is polished or rough by accident |

Keep **open issues** (resolve or carry each one explicitly next pass, without being asked) and a **version log** in the scene sheet. Ask for feedback as a screenshot, a timestamp and one line.

## 14. Faults a viewer notices first

- Objects hovering above a surface, or shadows detached from what casts them.
- Shadows pointing a different way from the light on the objects.
- One thing slicing through another, or a flat cut where something meets a rim.
- Sawtooth or perfectly regular edges on torn or bitten material.
- Foreground debris that is oversized or blurred.
- A subject leaving the frame during its biggest moment, or unrecognisable from the chosen angle.
- A container far too large or small for what goes in it.
- An action done the way no person would do it.
- The same cycle repeated identically; everything easing the same way.
- Highlights that rotate with a turning sprite.
- A liquid represented by one stretched picture; rigid paper or cloth.
- A subject the same colour and value as its background or its own other side (test it; do not trust the palette).
- Style parameters from two families in one piece; an added element more polished than the rest.
- A background layer moving faster than a nearer one.
- A cause shown so early the impact is no surprise, or a reaction with no calm pose before it.
- An object leaving a hand at a speed the hand never had; a hand that stops on the release frame; a grip with every digit on one side.
- A limb or sleeve that ends inside the frame; a title that restarts the subject's motion; a state change the viewer never saw.
- A first frame with nothing in it (it is the thumbnail), or text under a platform's buttons and captions.
- A one-way event looped by playing it backwards (leaves flying back into a jar, a peel rewinding).
- An object so idealised it reads as fake: rigid rings, perfectly straight cut edges, nothing resting slightly askew.
- Light things falling on a clean arc, paper bending like rubber, a fold that lands dead flat with no give, a glide with constant speed and height.

## 15. Bundled files (when installed from the package)

- `scripts/motion_tools.py`: cameras (`Camera`, `LookAtCamera`, `shot_at`), easing and `spring`, `Timeline` and `Markers` (with `ev` for events hung off a marker), `ballistic`, materials and air (`MATERIALS`, `sheet_mass`, `terminal_velocity`, `glide_speed`, `glide`, `flutter_fall`, `crease`), classic devices (`stagger`, `on_twos`, `hitstop`, `squash`, `motion_blur`, `smear`, `multiples`, `moving_hold`), faceted drawing (`draw_facets`, `ground_shadow_pts`), and inspection (`strip`, `crop_check`, `silhouette`, `strobe_risk`).
- `scripts/pipeline.py`: `preflight`, `storyboard`, `render`, `check_video` (cut-aware, with a full-frame mode), `grab`, `join`, `deliver`, and the file-based `stage` timer with pause and resume. `subject_contrast` is in `motion_tools.py`.
- `references/materials.md`: material table and notes per action (creasing, folding, turning, throwing, flight, landing, liquids). Read when writing the Materials line of the scene sheet.
- `references/technique-cards.md`: about 70 technique cards from the owner's taxonomy (timing, camera, blur, structure, transitions, type, light, hybrid looks, sound and loops, product placement), each with parameters, failure modes and a check. Search it by technique name when writing the scene sheet; do not read it through. Each card ends with a basis line saying whether it rests on a documented source or is a working default or derivation; carry that label into the scene sheet, and when a rule is only derived (for example cosine loop paths, the 1.57 peak speed of a half-cosine ease, or any Mac-versus-iPhone launch-film split) say so in the report rather than presenting it as established.
- `references/taxonomy.md`: option tables for style, layout, shots and lens, timing, blur, light and sound. Read when a scene-sheet field is blank and you are about to guess.
- `references/studio-lessons.md`: Laika, Bluth and Avery practice as procedures. Read only when the piece has a character or performance, a gag or surprise, or mixes handmade and generated material.
- `references/coordination.md`: briefs, report formats and the tuning loop for delegated work. Read before spawning any helper session.
- `references/pretzel-example/`: working cut-out code from the source session; read its README first. Borrow patterns; it is not a template.
- `references/review.md`: performance review: risk tests, acting checks at a contact or release, joins as pairs, shot-aware checks, viewing size and comfort, revisions, provenance. Read when writing the Risks line and before every check round.
- `references/repair-index.md`: likely causes, checks and fixes by symptom. Read when a note describes how something feels.
- `references/draft-cards.md`: cards the taxonomy does not have yet: hand and object interaction (pinch, brace, press, hand-off, release), process clarity, continuity across a join, look recipes, value structure, depth, attention, sound, cadence, planning. Search it like the technique cards.
- `scripts/verify.sh`: facts of a rendered file (codec, size, frame rate, length, audio), expectations with a failing exit, a 12-frame contact sheet, and the loop seam against the median frame step.
- `templates/social-starter/`: a 9:16 4K HyperFrames project with the shared social safe box as layout regions, copy-swap, count-up and reading-time helpers, grain and a hero slot.
- `templates/3d-starter/`: a HyperFrames and Three.js project: engine (renderer, studio light, soft shadows, shadow floor, PBR loader, helpers) and one HERO section to replace; `vendor-three.sh` pins Three.js locally.
- `references/hyperframes.md`: the browser render path: pinned CLI, presets by destination, the composition contract, reading `check`. Read before any HyperFrames build.
- `references/destinations.md`: social safe areas, store preview rules, site loops, editor handoffs. Read at the brief's second reply.
- `references/direction.md`: treatment, emotion curve, style frames, shot design, timeline sheets and studio review. Read for production pieces.
- `references/tools.md`: which tool does which job (HyperFrames, Three.js, Blender, After Effects, Photoshop, Illustrator), working with them over MCP, keeping several in sync.
- `references/generation.md`: making images: code, local tools, generative providers, recipes per asset type, sampling from brand photos. Read when an asset is missing.
- `references/assets.md`: checking in images, logos, sprite sheets and PBR maps (colour spaces, normals, alpha).
- `references/3d.md`: lit 3D in Three.js: look, shadows, decals, deformable shapes, recipes, match cuts. Read with the 3D starter.
- `references/realism.md`: the realism gate for physical actions: references, cause, what the material keeps, the one-light test.
- `references/loops.md`: loop authoring and the seam check, including seams designed as events.
- `references/craft-2d.md`: layout scale, line breaks, styles and image sequences for 2D pieces.
- `references/style-ui-explainer.md`, `references/style-brand-film.md`: two reference styles broken down into moves, each mapped to a build.
- `CHANGELOG.md`: what changed between versions and why.

## 16. Coordinating helper sessions

Use helper sessions (subagents) only when the person has asked for them or the environment allows it, and only where a second context earns its cost. Full briefs and report formats are in `references/coordination.md`.

| Use | Why a separate session |
|---|---|
| Fresh-eyes test of a brief, a skill or a piece | It has not seen your reasoning, so it trips where a new viewer or user would |
| Independent check of a finished file | The builder should not grade its own work |
| Research on separate questions | Runs in parallel; each returns sources |
| Production split by shot or segment | Parallel renders against one shared scene file |

Rules that made this work:

- **One owner.** The coordinator owns the scene sheet, the timeline markers and every approval. Helpers never widen scope and never answer for the person.
- **A complete brief.** Its role, the files it may read, the one folder it may write to, the person's exact words, the budget, where to stop, and the report format. It knows nothing you did not write down.
- **Stop means return.** Wherever the person's answer is needed, the helper returns the message it would send, verbatim, and waits. You reply as the person and resume the same helper so it keeps its context.
- **A log with timestamps** at every stage boundary, plus a list of anything unclear, missing or slow.
- **Verify before relaying.** A report is a claim. Probe the file, open the key frames, and rerun one check yourself. Say which parts you confirmed and which you are passing on.
- **Tune in a loop.** Hold the test subject constant, change the instructions, rerun, and compare time per stage, reply length, tools rebuilt and faults found. Sort each finding into unclear text, missing tool or helper error, and fix the first two.
- **Keep results out of your context.** Ask for a short report and file paths, not dumps.
