# motion-design changelog

## Unreleased

- Loop verification now uses decoded frame timestamps, records its source hash, and reports failed expectations separately from incomplete evidence.

## v3.0
Merged with the production pipeline built alongside it (a HyperFrames and Three.js workflow used for an App Store
preview, a 3D spiral-peel loop and a 4:5 brand loop), keeping v2.8's process, checks and helpers intact.
- A second render path: HyperFrames (HTML, CSS, GSAP, rendered from time alone in headless Chrome), with Three.js for lit
  3D. Python frames stay the path for cut-out animation of supplied photographs. New reference hyperframes.md.
- Starters: templates/social-starter (9:16 4K, the shared social safe box as layout regions, copy, count-up and
  reading-time helpers) and templates/3d-starter (engine plus one replaceable HERO section; vendor-three.sh pins Three.js).
- scripts/verify.sh: file facts, expectations with a failing exit, a contact sheet, and the loop seam measured against
  the median frame step.
- Brief: destination in the second reply, with its rules stated before the scene sheet (destinations.md).
- Direction for production pieces before the scene sheet: treatment, emotion curve, style frames, shot design and
  timeline sheets (direction.md). The scene sheet gains Destination and Treatment lines.
- Tools and generation: which tool does which job and keeping them in sync (tools.md); making missing assets code first,
  then local tools, then paid generation with a yes first, including sampling the brand's own photos (generation.md,
  assets.md).
- 3D, realism and loops: lit Three.js look, shadows, decals, deformable shapes, recipes and match cuts (3d.md); the
  realism gate with the one-light test (realism.md); loop authoring, seams designed as events, no reversed one-way events
  (loops.md). Two reference styles broken into moves (style-ui-explainer.md, style-brand-film.md) and 2D layout rules
  (craft-2d.md).
- Three viewer-visible faults added: an empty first frame or text under platform UI, a one-way event looped in reverse,
  an over-idealised object.
- The description no longer claims requests that name another skill.

## v2.8
From a second agent's audit after producing three cuts of the storyboard film, and the grip-to-release lab.
- Performance verification: the single motion test becomes a risk test per distinct risk, with pass conditions written first.
  Acting checks at every contact and release; joins reviewed as pairs; the report states which kind of review took place.
  New reference review.md. Code: handoff(), follow_through(), cut_match().
- Shot-aware checks: check_shots() takes shot ranges, intended holds, approved exits and the subject's box from scene data.
  file_health() separates decode-level facts from visual judgement and adds a flash-risk count.
- Planning: the scene sheet gains what to remember, a job per shot, an object-state map, method per element, frame edges,
  risks, polish ranking and provenance.
- Defaults that fought the brief: one storyboard panel per beat in the brief's aspect; preview aspect from the brief;
  budgets scaled by shot count; reversible decisions recorded once during a run-through.
- Helpers: checks stream the file instead of holding it in memory; strips decode only their frames; render workers default
  to the cores actually allocated; a failed render removes its temporary file; join() validates streams first.
- Revisions and delivery: compare() for old against new, at_size() for phone-size review, a revision package, a symptom
  repair index (repair-index.md).
- draft-cards.md: cards missing from the taxonomy, in its card format, ready to move into the document.
- Kept four edits made to the installed v2.7 instructions outside this session: camera pre-roll and post-roll, the loop
  authoring rule, sound sync and loop notes, and the basis-label rule for technique cards.

## v2.7
From the first big test (a nine-panel storyboard built from scratch, about 17 logged minutes).
- subject_contrast(): tests the subject against what is behind it, at every beat. An invisible subject reached a final render.
- check_video(): detects cuts and skips them in the motion tests; full_bleed=True for shots with no plain ground.
- deliver(): a copy sized for sending; the render default is now crf 18 and the final is treated as the master.
- A third fix round is allowed only for a blocking fault, logged as such.
- Stage timer: pause and resume, documented file location, and a Brief row in the stage table.
- draw_facets(): near-plane cull, and its ordering limit stated.
- Brief: a short capability check is allowed before the first reply when the request hinges on one; wording for a supplied
  reference; a method row for drawn figures, hands and faces. (Added during the test, listed here for the record.)
Known limit, unchanged: code-drawn hands, faces and illustrated scenery fall well short of drawn or generated artwork.

## v2.6
From test run 4, the owner's direction on helpers, and the taxonomy document at v1.9.
- Rule: bundled helpers cover only what recurs across projects; subject-specific machinery is built per job in the motion test.
  No fold or layer helper was added for that reason. Air and flight stay because leaves, paper, cloth and debris all use them.
- New reference technique-cards.md: the document's technique cards (A to J, plus Jones, McLaren, Williams), searched by name
  when the scene sheet is written; each card's check joins the verify table.
- Pass order from the Williams chapter: timing before spacing; keys, breakdowns, in-betweens.
- Fixed: crease springback never fired when driven by an eased value. Added join() for segments, strip_frames for larger
  strips, a read-and-plan stage in the budgets, and a note on the height and time a glide needs.
Not taken in from the document: the new studio and advertising chapters as narrative; their cards carry the usable part.

## v2.5
From test run 3 (paper airplane, about 11 minutes on v2.4) and the owner's notes.
- Material and physical response: every object gets a material and mass; four questions (air, bending, start and stop, contact);
  forces behind throwing and flight. New reference materials.md. Code: MATERIALS, sheet_mass, terminal_velocity, glide_speed,
  glide, flutter_fall, crease.
- Coordinating helper sessions: new section 16 and reference coordination.md (briefs, staged conversations, report formats,
  verifying reports, research and production splits, the tuning loop).
- Quicker loops: reading order (first reply needs sections 1 and 2 only), references read on a trigger, file-based stage timer,
  render passes the size to frame(i, size=), check_video takes intended holds and a subject side so shadows stop tripping it,
  grab() for exact frames, draw_facets and ground_shadow_pts for folded and faceted subjects, Markers.ev, strobe_risk, moving_hold.
- Fixed from the run: preflight moved to the second reply, directions count as the request for a yes, one-question wording,
  run-through rule for additions and departures, lineage left blank when no references are given, sound only if asked,
  a strobing threshold, caching anything that depends on the previous frame.

## v2.4
From the owner's document "Motion Design Taxonomy: From Origins to Craft" (v1.0).
- Scene sheet gained lineage, style family and parameters, layout, intent per beat, blur and optics, human trace.
- Specify-and-verify table added to reporting; the sheet is complete when every row has an answer.
- Timing: named markers (Markers class), frames per beat, the fifth-of-a-second surprise rule, tuning by trimming holds.
- Motion craft: intent test, one style family, fewer shots, weight by mass.
- Code: Markers, frames_per_beat, surprise_lead, miniature_slowdown, parallax_shift, silhouette, linear and standard easing.
- New references: taxonomy.md (option tables) and studio-lessons.md (Laika, Bluth, Avery as procedures and drills).
- Three faults added: mixed families, reversed parallax, telegraphed surprise.
Not taken in: the history tables, studio biographies and source notes, which stay in the document.

## v2.3
From the second test run (same paper airplane request on v2.1: about 18 minutes against 45, bundled helpers used, subject readable).
- Added LookAtCamera and shot_at: a camera that can be placed, aimed, tilted, follow a subject with lag and cut between keyed shots. The test had to write its own.
- Scene sheet is now a timed first stage, saved as a file before the storyboard; the test wrote it after building.
- First reply capped at about 90 words; both tests overran the softer wording.
- Departures from how the action is really done are listed in the scene sheet for approval up front.
- A general request does not approve specific visible additions.
- Added crop_check so close crops are confirmed to contain their subject.
- Faults left at the two-round limit are listed by frame and carried as open issues.

## v2.2
- Added a classic animation vocabulary section: the twelve principles, time devices (delay, stagger, wait, moving hold, hitstop, loop), frame devices (ones and twos, motion blur, smear, multiples, impact frames) and motion-graphics staples.
- Added helpers: stagger, on_twos, hitstop, squash, motion_blur, smear, multiples.

## v2.1
Speed and effort tuning before the second test.
- Added `scripts/pipeline.py`: preflight, stage Stopwatch, storyboard sheet, parallel render with segment re-render, check_video.
- Added a commands table and loop limits: preview small, two check-and-fix rounds per stage, batch fixes, check scene data before pixels, re-render only what changed.

## v2
From a test run (a paper airplane, built by a fresh session in about 45 minutes) and the owner's review.
- Added sections on volume and constraints, camera, lighting, and timing (timelines, bezier easing, physics).
- Added code: bezier easing with presets, damped spring, Timeline with overlapping events, ballistic motion with bounce.
- Time budget per stage, with a rule to stop and report on overrun.
- Storyboard must be rough; it may not be rendered from the finished scene.
- Use the bundled helpers before writing new ones.
- Readability check: is the subject recognisable from the chosen camera angle.
- Shorter first reply for one-line requests; preflight must actually be run.
- Run the checks on the final file as well as the preview.
- Onion-skin overlays flagged as unreliable when the camera moves.
- Scene sheet gained volume, constraints, timeline and "added by me" fields.

## v1
First version, written after the pretzel-and-cheese session: brief, decision boundary, scene sheet, stages, asset intake,
build rules, motion craft, inspection helpers, reporting, viewer-visible faults.
