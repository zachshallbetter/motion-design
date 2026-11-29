# Motion taxonomy (condensed reference)

Condensed from the owner's document "Motion Design Taxonomy: From Origins to Craft" (v1.0, 27 Nov 2026):
https://claude.ai/artifact/E2Rv2gWEqMoXsPDmXd2zpv . Read that document for sources, history and the studio chapters.
Numeric defaults are common starting points, not rules.

Contents: 1 Style, 2 Layout, 3 Camera, 4 Timing, 5 Blur and optics, 6 Physics and volume, 7 Light, 8 Sound,
9 Twelve principles, 10 Time, frame and motion-graphics devices.

## 1. Style: name the family, then fix the parameters

| Family | Looks like | Moves like |
|---|---|---|
| Classical full animation | Volumetric forms, soft shading | Squash and stretch, arcs, overlap, ones and twos |
| Rubber hose | Tube limbs, pie eyes | Constant bounce to the beat, looping cycles |
| Limited (UPA) | Flat shapes, graphic backgrounds | Held poses, sudden changes, few drawings |
| Anime, cel-shaded | Hard shadow shapes, ink line | Twos or threes, impact frames, smears, long holds with camera moves |
| Cut-out, silhouette | Flat parts, visible pivots, paper texture | Rigid rotation at joints, no deformation, layered parallax |
| Stop motion | Real material, imperfect light | Stepped on twos, boil, physical weight |
| Rotoscoped | Traced performance, wobbling line | Realistic timing, unstable edges |
| Kinetic type, motion graphics | Grid, type hierarchy, flat colour | Eased slides, scale reveals, masks, staggers, hard sync to music |
| Abstract, generative | Pattern, particles | Rhythm, repetition, noise fields |
| UI and product | Vector, restrained | Short eased transitions, springs, 150 to 400 ms |
| Stylised 3D | Simple light, chunky forms | Physics-informed weight, strong camera, depth of field |
| Photoreal 3D, VFX | Physically based light, lens artefacts | Motion blur, camera shake, simulated mass and fluid |
| Collage, mixed media | Cut photographic texture, mismatched scale | Jittery stepped motion, boiling edges |
| Retro, glitch | Scanlines, chromatic split | Stepped frame rates, tearing, dropouts |

Parameters that lock a style: line (present, weight, colour), shape language, palette (count, value range, meaning),
surface (flat, grain, texture scale), dimensionality (flat, 2.5D, 3D), frame cadence (ones, twos, threes),
motion character (snappy, floaty, heavy, springy: set by easing and overshoot), edge quality (crisp, soft, boiling).

The most common failure is mixing parameters from different families, such as photoreal blur on a flat cut-out.
One material vocabulary per piece: added elements inherit the look of the main ones and are not more polished.

## 2. Layout: settle the still frame before any motion

| Decide | Notes |
|---|---|
| Aspect ratio | 16:9 screens, 9:16 vertical, 1:1 or 4:5 feeds; design for the narrowest crop you must support |
| Safe areas | Key action and text inside about 90%; leave room for platform overlays on vertical |
| Focal point | One dominant element per beat, by size, contrast, colour, isolation or motion (motion wins) |
| Hierarchy | Primary, secondary and ambient motion at clearly different energy levels |
| Negative space | Empty area for motion to travel into |
| Depth layers | Foreground, midground, background, atmosphere; each with its own parallax speed and blur |
| Screen direction | Left to right reads as progress; keep direction consistent across cuts |
| Silhouette | The pose reads as a solid black shape at thumbnail size |
| Staging | One idea per beat; let the eye finish the first action before the second starts |

Parallax: a layer's speed is inversely related to its distance. Foreground fastest, background slowest.
Paths: curved feels organic, straight mechanical, diagonal dynamic; entering from off-frame carries more energy than appearing in place.
Tone by contrast: a calm setup makes the break land.

## 3. Camera

| Category | Options | Communicates |
|---|---|---|
| Shot size | Extreme wide, wide, medium, close-up, extreme close-up | Each step in: more intimacy, less environment |
| Angle | Eye level, high, low, bird's-eye, worm's-eye, Dutch tilt | Power, vulnerability, scale, unease |
| Lens | Wide 14 to 24 mm exaggerates depth; normal 35 to 50 mm neutral; long 85 to 200 mm compresses | Feeling of distance, independent of position |
| Pan, tilt | Rotation on a fixed point | Looking around, revealing, following |
| Dolly, truck, pedestal | The camera body moves | True parallax |
| Zoom | Lens change, no parallax change | Flattens; observational or mechanical |
| Push-in, pull-out | Slow dolly | Attention, realisation, isolation |
| Orbit | Circle the subject | Importance, reveal of form |
| Handheld, shake | Noise on position and rotation | Immediacy, tension |
| Rack focus | Focus shifts between planes | Redirects attention without a cut |
| Whip pan | Very fast pan hidden by blur | Transition, energy |
| Static | No move | Stillness, observation |

Continuity: keep to one side of the axis of action; cut on action; leave lead room in the direction a subject faces or moves;
start a move because something in the scene demands it and settle on a composed frame.
Transitions (cut, match cut, dissolve, wipe, whip, mask reveal): use the weakest one that works.
Short shots cost nearly as much to set up as long ones: plan fewer, better-chosen shots.

## 4. Timing

| Choice | Typical | Effect |
|---|---|---|
| Frame rate | 24 film, 25 or 30 web, 60 UI | Higher reads smooth and real; lower filmic or handmade |
| Cadence | Ones, twos, threes; may vary per beat and per character | Twos at 24 fps is the classic hand-drawn feel |
| Shot length | 2 to 6 s; under 1 s for impact beats | Pacing |
| UI transition | 150 to 400 ms | Responsive but trackable |
| Hold | A pose kept for several frames | Lets the eye read; makes the next move land harder |

Easing (cubic bezier x1, y1, x2, y2): linear 0,0,1,1 (loaders, drift only); ease in-out .42,0,.58,1; standard .4,0,.2,1
(between two on-screen states); decelerate 0,0,.2,1 (entering, arriving); accelerate .4,0,1,1 (leaving);
overshoot .34,1.56,.64,1 (playful settle).
Springs: no fixed duration; stiffness speeds, damping removes bounce; velocity carries over when a target changes mid-move.

Timeline practice:
- One master timeline of beats (setup, action, reaction, hold). Hang every track off a named marker, not an absolute time.
- Overlap, do not sequence: start the second move 2 to 6 frames (at 24 fps) before the first ends.
- Stagger groups with a constant offset (30 to 80 ms for lists) and a fixed order.
- Give each property its own curve; offsetting position, scale, rotation and opacity by a frame or two gives follow-through.
- Music: frames per beat = fps x 60 / BPM. Land hits on beats or exact subdivisions.
- Surprise: show the cause about a fifth of a second (4 to 5 frames at 24 fps) before the impact. Earlier reads as telegraphed.
- Tune by trimming: cut a hold by two frames, then add two, and keep whichever reads better.
- Cut anything that stalls the piece.

## 5. Blur and optics

- Motion blur comes from shutter time. 24 fps at a 180 degree shutter is 1/48 s. Smaller angle: crisper, choppier. Larger: dreamier.
- Per-object blur needs 8 to 16 or more sub-frame samples. When the camera tracks a subject, the subject stays sharp.
- Smears and multiples are the hand-drawn answer when the style has no true blur; speed lines and ghosting in limited styles.
- Without blur, fast moves strobe. Use that on purpose or not at all.
- Depth of field: wide aperture and long lens give a shallow field. Out-of-focus highlights are discs or polygons, not gaussian smudges.
- Atmospheric perspective: far layers lose contrast and saturation and shift toward the haze colour. Backgrounds can be made soft in the artwork itself.
- Lens artefacts (chromatic aberration, vignette, flare, halation, grain) signal "photographed". Present or absent consistently with the style.
- A blurred layer recedes and a sharp one advances. Never blur the element that carries the message.

## 6. Physics and volume

- Preserve volume: squash on one axis stretches the others.
- Define pivots and joint limits before animating. Rigid parts rotate at joints and never slide.
- Parent children to the moving thing. Planted feet and hands hold their contact; sweeping arcs come from the root.
- A resting object stays in contact until a force releases it, and its shadow stays attached.
- Gravity: spacing grows each frame of a fall, then compresses on impact.
- Heavy things start slowly, stop slowly and barely overshoot. Light things start and stop quickly and flutter.
- Each bounce is lower and shorter than the last. Drag and friction shape the rest.
- Scale changes timing: something built at 1:12 reads as a miniature unless slowed by about the square root of the scale (about 3.5 times).

## 7. Light

- Key sets direction and mood, fill sets contrast, rim separates subject from background.
- Motivate each light from something in the scene. Keep direction consistent across shots and across passes.
- Contact shadows are sharp and dark. Cast shadows soften with distance. Shadow, glow and smoke can be treated as separate layers.
- Give each location its own palette, and shift a subject's palette with the lighting it is in.
- Light can be animated as a motion cue, with the same curves as objects.
- Warm reads as comfort, cool as distance or unease.

## 8. Sound

- Build a beat map first and set hit points to it, within a frame or two.
- Every visible impact has a sound and every sound has a visible cause.
- Voice, effects and music are timed to the same sheet as the picture.
- Silence and holds are timing tools: a beat of nothing before the biggest move increases its force.

## 9. The twelve principles

Squash and stretch; anticipation; staging; straight-ahead and pose to pose; follow-through and overlapping action;
slow in and slow out; arcs; secondary action; timing; exaggeration; solid drawing; appeal.
Staging is layout, timing and slow in and out are the timeline, solid drawing is volume. They are means: the test is
whether the movement communicates a feeling or an intent, not whether a pose was hit.

## 10. Devices

Time: delay and offset, stagger, wait and hold, moving hold, beat and accent, hitstop, cushion and settle, time remap, loop.
Frame: ones, twos and threes, motion blur, smear, multiples, speed lines and echo, impact frame, breakdown, drag with lead and follow.
Expression as swaps: faces and states can change in discrete steps, designed as a set and timed as holds and pops, not tweened.
Motion graphics: parenting and nulls, graph editing, path animation and trim, morph, mask and matte reveals, parallax, rack focus,
wiggle and noise, motivated transitions, camera shake.
