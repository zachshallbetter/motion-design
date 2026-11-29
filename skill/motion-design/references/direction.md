# Direction: work like an agency motion team

A top motion studio doesn't start with keyframes. It starts with what the piece should make someone
feel, designs the frames that carry that feeling, and only then times the motion. Every frame,
curve and light can be traced back to a stated intent. Use this before every storyboard.

## 1. Treatment (the creative director)

Write five short lines into the scene sheet:
- **Spirit**: the attitude in a phrase ("unhurried warmth", "playful confidence", "precise and calm").
- **Goal**: what the viewer should do or believe afterwards.
- **Audience and context**: who sees it, where, with sound or muted.
- **Big idea**: the one visual metaphor that carries the message (Peel: the archive is an orange;
  peeling it opens the files).
- **References**: what each reference contributes (its pace, its light, a move), not just its name.
  Break references down from frame strips (`ffmpeg ... tile`), as in the style references.

## 2. Emotion curve (the shape of the piece)

Plot the piece as beats, each with an **energy** (0–10) and a **feeling**. Motion, light, colour,
pace and sound all follow this curve:

| Beat | Time | Feeling | Energy | How it shows |
|---|---|---|---|---|
| Hook | 0–1.2s | curiosity | 6 | the hero pops in, bright key, quick |
| Setup | 1.2–4s | intrigue | 4 | slow push, soft light, one idea |
| Turn | 4–7s | delight | 8 | the action, camera swings, accent colour appears |
| Payoff | 7–10s | satisfaction | 6 | the result settles, warm light |
| Brand | 10–12s | trust | 3 | still, held, clean |

Rules:
- Contrast makes energy: a calm beat before the big move makes the move land.
- Energy maps to concrete choices. High energy: faster curves, wider camera moves, harder light, more
  elements in motion. Low energy: longer holds, slow drift, soft light, one element.
- The peak belongs to the big idea, not to the logo.

## 3. Style frames (the designer)

Before animating, make 2–4 still frames at final quality: the hook, the peak and the end card. They
lock type, palette, light, composition and the hero's look. Build them as snapshots of the actual
composition (`hf snapshot`), or in Photoshop and Illustrator when the frame needs painted or vector
work (`tools.md`). Show them to the user with the storyboard: a style frame is the cheapest place to
change the look.

## 4. Shot design (the director)

For each storyboard row, decide:
- **Camera**: framing, lens feel (wide = energy and space; long = intimacy, compression), and the
  move (push, orbit, drift, whip). A move needs a motivation: follow the action, reveal, or settle.
- **Focus**: the one element the eye should be on. Everything else is smaller, softer, darker or
  still.
- **Light**: key direction and softness, rim for separation, and how it changes with the emotion
  curve (warmer and softer as the piece resolves).
- **Transition**: how motion carries into the next shot: a match cut, zoom through, whip, dissolve
  or a shared element.

## 5. The timeline (the animator)

Think in tracks, the way a motion designer reads an After Effects timeline or a Blender dope sheet,
and write a **timeline sheet** in the scene sheet for each shot:

| Element | Parent | Property | Keys (time → value) | Curve | Relationship / notes |
|---|---|---|---|---|---|
| caddy | root | position.y | 0.0 → 3.9, 1.6 → 0 | gravity in, `back.out` land | the contact shadow scales with height |
| lid | caddy | rotation.x | 2.0 → 0, 2.6 → −40° | ease-out, overshoot 6° | hinges at the rim, not its centre |
| camera | — | azimuth | 0 → 0, 3 → 0.4 | sine in-out | follows the lid's arc |

What the sheet makes you decide:
- **Hierarchy and pivots**: what's parented to what, and where each thing rotates from. Most
  "floaty" motion is a wrong pivot.
- **Relationships**: follow (the lid leads, the leaves follow 0.1s later), look-at (the camera
  tracks the hero), attach (a decal rides the surface), inherit with offset (the shadow follows
  height, not rotation).
- **Curves by intent**: anticipation (a small move against the main one), overshoot and settle,
  overlap (parts start and stop at different times), follow-through (loose parts keep going), and
  springs for anything elastic. Linear only for constant drift and spin.
- **Layered timing**: secondary motion on its own track (wobble, drift, breathing) under the
  primary action, so either can be retimed without breaking the other.
- **Beats as anchors**: time key moments to the emotion curve's beats (and to music when there is
  any), then let the in-between motion fit.

## 6. Review like a studio

- **Animatic first**: a fast draft render, only for timing and story. Fix pacing before polish.
- **Previs, then look**: test motion under one broad light (`realism.md`), then apply the final
  light and materials.
- **Curve review**: for the hero's main properties, plot value against time (a small Python
  matplotlib or PIL chart from the same functions) and check for ease, overshoot and holds. A
  straight diagonal on a hero move is a missing ease.
- **Fresh eyes**: compare the contact sheet with the emotion curve. Does the energy visibly rise
  and fall where the curve says?
