# Technique cards

Lifted from the owner's document "Motion Design Taxonomy: From Origins to Craft" (v1.9, 27 Nov 2026),
https://claude.ai/artifact/E2Rv2gWEqMoXsPDmXd2zpv . Wording is the document's; only layout was changed. Read the document
for sources, the studio chapters and the cases behind each card.

How to use: do not read this file through. Search it for the techniques the scene sheet names (for example
`grep -n -A8 "Parallax layers" technique-cards.md`), copy each card's parameters into the sheet, and add each card's
check to the verify table. "Working default" means a starting value to test, not a standard.

Each card: Definition (what changes on screen), Parameters (numbers and defaults), Consequences (effect and cost),
Insight (the choice that matters most), Failure modes (with a check), Basis (documented or working default).

Index
- A timing and easing: easing curve, spring, cadence, anticipation and follow-through, five-frame surprise, beat sync, stagger
- B camera, lens, depth: shot size and angle, focal length, dolly zoom, push-in, parallax layers, handheld and shake, rack focus
- C blur and optics: shutter-angle blur, smear frames and multiples, depth of field
- D structure: squash and stretch, constraint set, gag layering
- E: cut and transition, type animation, mask and reveal, replacement animation, in-camera effect, lighting
- Jones: beat lead, smear with hold, given.  McLaren: segment-and-check, drawn pitch, pixilation.
  Williams: timing then spacing, key-breakdown-in-between order, ones versus twos
- F: diegetic authorship, slow portrait, projected stills on low-poly geometry, mixed frame rate with step keys,
  graphic substitution, light-casting interface, class-coded screen
- G: era-matched type motion, optical flaw as texture, typeface recut, credit legibility, minimal-palette start,
  boards against the track, single-render pipeline
- H: medium-as-proof, flat-light fake dimension, print-to-surface texture, gradual realism ramp, glass-and-light mnemonic,
  scannable field, borrowed grid, clue-drip timeline
- I sound and loops: sonic logo, sweetening, hit-point sync, loop seam as state, shared-period layers, cosine return,
  audio at the seam, performance dial
- J placement: hero-detail-context, travelling edge light, matched orbit, material-matched light, double motion,
  reflection as design, clean-appeal macro, speed mix, and the software and service cards

### Cards A: timing and easing

**Easing curve (cubic Bézier)**

- Definition: maps elapsed time to progress using two control handles, so a move can start fast and finish slow, or the reverse.

- Parameters: handles (x1, y1, x2, y2), with x between 0 and 1 and y allowed beyond 1 for overshoot; duration; the property being eased. Working defaults: entering = decelerate (0, 0, 0.2, 1); leaving = accelerate (0.4, 0, 1, 1); between two on-screen states = standard (0.4, 0, 0.2, 1); UI durations 150 to 400 ms. Scale duration with distance but less than proportionally, so a move four times as far takes roughly twice as long as a place to start.

- Consequences: ease-out front-loads velocity, so a response to input feels immediate. Ease-in delays the visible change and feels laggy. Linear reads as mechanical.

- Insight: the curve shape carries more of the feel than the duration does. Position and opacity on the same object usually want different curves and durations.

- Failure modes: ease-in-out applied to every property; overshoot on serious interfaces; UI moves over about 500 ms feel sluggish. Check: read progress at 25%, 50% and 75% of the time and confirm the curve does what you intended.

- Basis: curves documented in the easing table above; ranges are working defaults.

**Spring**

- Definition: motion driven by a simulated spring, so the duration comes from the physics and not from a timeline.

- Parameters: stiffness k, mass m, damping c. Natural frequency ωn = √(k/m); damping ratio ζ = c / (2√(km)). For ζ below 1, overshoot = exp(−πζ / √(1−ζ²)) and settling to within 2% takes about 4 / (ζωn).

- Worked example: k = 200, m = 1, c = 20 gives ωn = 14.1 rad/s, ζ = 0.71, overshoot 4.3%, settling about 0.40 s. At ζ = 0.5 overshoot is 16.3%; at ζ = 0.9 it is 0.2%.

- Consequences: an interrupted spring keeps its velocity, so retargeting mid-move stays smooth. A fixed-duration curve restarts.

- Insight: choose ζ for character first (about 0.7 to 1 for interfaces, 0.3 to 0.5 for playful work), then tune k for speed.

- Failure modes: low ζ rings for many frames; a long tail renders as dead time. Check: stop the simulation when the distance to target drops below a threshold such as 0.1 px.

- Basis: formulas are standard second-order system results; the ζ ranges are working defaults.

**Cadence: ones, twos, threes and holds**

- Definition: how many unique drawings or poses appear per second.

- Parameters: at 24 fps, ones = 24 drawings per second, twos = 12, threes = 8. Hold length in frames.

- Consequences: twos is the usual choice for hand-drawn work. Ones suits fast action and camera moves. Threes and slower reads as stylised.

- Insight: cadence is part of the style, so a change mid-piece reads as a change of energy when it lands on a beat, and as a mistake when it does not.

- Failure modes: a pan on twos across high-contrast detail strobes. Check: scrub the fastest camera move frame by frame.

- Basis: working default.

**Anticipation, action and follow-through**

- Definition: a small opposite move before the main action, then trailing parts that settle after it.

- Parameters (working defaults at 24 fps): anticipation 3 to 8 frames for a normal action and 1 to 3 for a snappy one; appendage lag 2 to 4 frames per segment; settle 6 to 12 frames.

- Consequences: anticipation tells the eye where to look. Follow-through sells weight and flexibility.

- Insight: anticipation length should scale with the mass of the object and with how much the audience is meant to expect the action. A surprise gag removes it on purpose (next card).

- Failure modes: identical delay on every part makes a rubber puppet; no anticipation on a large mass reads as weightless. Check: mute the picture's motion except one object and see whether its weight is believable.

- Basis: the twelve principles listed above; frame counts are working defaults.

**Five-frame surprise (Avery)**

- Definition: showing the cause of a hit only a few frames before it lands, so the reaction seems to arrive without warning.

- Parameters: lead time of 4 to 5 frames, which is 0.2 s or 4.8 frames at 24 fps; the reaction pose changes in as few frames as the drawing allows, with 1 to 3 as a starting point to test.

- Consequences: shorter lead gives more shock. A longer lead becomes anticipation and produces tension instead of surprise.

- Insight: the lead time is the dial. If the eye needs about five frames to register an action, the extreme pose should hold at least about that long. That second point is my inference from the same rule, not a stated one.

- Failure modes: telegraphing the gag; holding the reaction too briefly to read. Check: show the clip once to someone who has not seen it and ask what happened.

- Basis: documented for the five-frame reasoning (Cartoon Brew); the other values are working defaults.

**Beat sync**

- Definition: placing hits on the beats of a track.

- Parameters: frames per beat = fps × 60 ÷ BPM. At 24 fps: 120 BPM gives 12 frames, 100 BPM gives 14.4, 128 BPM gives 11.25. At 30 fps: 100 BPM gives 18.

- Consequences: whole-frame beats keep the cut and the hits locked. Fractional beats force a choice between rounding and retiming.

- Insight: compute each hit as round(n × frames per beat) from the start. Rounding the interval once and adding it drifts: at 100 BPM and 24 fps a 14-frame interval loses 0.4 frame per beat, which is 4 frames after ten beats.

- Failure modes: audible drift against the track; hits one frame early. Check: play the last beat with the track and listen.

- Basis: the formula is in the timelines list above; the drift example was computed.

**Stagger and overlap offsets**

- Definition: starting a group of elements one after another with a fixed offset.

- Parameters: item count n, offset δ and item duration d. Total time = (n − 1) × δ + d. Example: 8 items, δ = 3 frames, d = 12 frames gives 33 frames, 1.375 s at 24 fps. Working default δ = 2 to 6 frames, which is 83 to 250 ms at 24 fps.

- Consequences: order guides the eye and makes a group feel designed. A long total delays the last item.

- Insight: stagger from the focal element outward, and cap the total so the last item is not waiting after the story has moved on.

- Failure modes: stagger so slow that items read as separate events; stagger on every group so nothing stands out. Check: compute the total from the formula before animating.

### Cards B: camera, lens and depth

**Shot size and angle**

- Definition: how much of the subject and its surroundings the frame holds, and from which direction.

- Parameters: size on a ladder from extreme wide to extreme close-up; angle in degrees from eye level. Working defaults: a high or low angle of 10 to 30 degrees reads as mild, past about 45 degrees as extreme; a Dutch tilt of 5 to 20 degrees reads as unease.

- Consequences: each step closer trades environment for intimacy. Angle changes who seems to hold power.

- Insight: when cutting between two shots of one subject, change the size by at least one step or the angle by about 30 degrees. A smaller change reads as a jump cut. This is a common editing convention, not a hard rule.

- Failure modes: a tilt with no story reason; a close-up before the audience knows where they are. Check: say in one sentence why this shot is this size.

- Basis: working default.

**Focal length**

- Definition: the lens setting that fixes the field of view and the way depth is compressed.

- Parameters: horizontal field of view = 2 × atan(sensor width ÷ (2 × focal length)). For a sensor 24.9 mm wide (roughly Super 35): 14 mm gives 83°, 24 mm gives 55°, 35 mm gives 39°, 50 mm gives 28°, 85 mm gives 17°, 200 mm gives 7°.

- Consequences: wide lenses exaggerate depth and make near objects loom. Long lenses compress depth and make distant objects look close to the subject.

- Insight: focal length changes perspective only when the camera position changes with it. To keep a subject the same size, a longer lens needs a farther camera.

- Failure modes: a wide lens close to a face distorts it; a long lens on a chase flattens speed. Check: compare the same subject at two focal lengths with the subject held the same size.

- Basis: geometry; the sensor width is an assumption, so substitute the real one.

**Dolly zoom**

- Definition: moving the camera one way while zooming the other, so the subject holds its size while the background stretches or compresses.

- Parameters: keep focal length ÷ distance constant, so f1 ÷ d1 = f2 ÷ d2. Example: 24 mm at 2 m ends at 72 mm at 6 m (24 ÷ 2 = 72 ÷ 6 = 12).

- Consequences: the background field of view changes while the subject does not, which reads as disorientation.

- Insight: the effect depends on a detailed background at several depths. On a flat wall it looks like an ordinary zoom.

- Failure modes: the subject drifts in size because the ratio was not held; the subject leaves centre. Check: overlay the first and last frames and compare the subject's outline.

- Basis: the dolly-zoom row in the camera table above; the ratio is geometry.

**Push-in and pull-out**

- Definition: a slow move toward or away from the subject.

- Parameters: total scale change or distance over the shot, with an ease at each end. Working default: 5 to 15% scale change over the shot for a slow push.

- Consequences: a push narrows attention and can signal realisation. A pull isolates or releases.

- Insight: a very slow push can be felt without being noticed. In a 2D comp a scale-only push has no parallax, so scale layers about the focal point and give each layer its own rate.

- Failure modes: a push that stops dead; a push on a flat layer that reveals no depth. Check: freeze mid-move and confirm foreground and background have moved by different amounts.

- Basis: working default.

**Parallax layers**

- Definition: layers at different depths shift by different amounts when the camera moves.

- Parameters: shift of layer i = camera move × (reference depth ÷ depth of layer i). Example: a camera move of 100 px with layers at relative depths 1, 2 and 4 shifts them 100, 50 and 25 px; a layer at infinity does not shift. Each layer must be wider than the frame by at least its own shift.

- Consequences: correct ratios create believable depth. Wrong ratios make the layers look like sliding cardboard.

- Insight: the ratio between layers matters more than the absolute distance. Blur and scale should follow the same depth order as the shift.

- Failure modes: exposed layer edges at the end of a move; a foreground that moves slower than the background. Check: run the full move and watch every frame edge.

- Basis: geometry; the layer-depth rule is in the layout table above.

**Handheld and shake**

- Definition: procedural noise on camera position and rotation.

- Parameters: positional amplitude (px or % of frame), rotational amplitude (degrees) and frequency (Hz). Working defaults to test: subtle handheld under 0.5% of frame width at roughly 0.5 to 2 Hz; an impact shake of 3 to 8 frames with an exponential decay.

- Consequences: immediacy and tension. Higher frequency and larger amplitude read as panic or impact.

- Insight: rotation reads as more organic than translation, and an impact shake should decay with an ease-out so it feels like energy leaving.

- Failure modes: constant shake becomes tiring; shaking text makes it unreadable; shake without matching blur looks digital. Check: freeze any frame that carries text and confirm it can be read.

- Basis: working default.

**Rack focus**

- Definition: moving the focus from one depth plane to another.

- Parameters: two subjects separated enough in depth that one is clearly soft when the other is sharp; pull duration; the easing of the pull. Working default: 12 to 36 frames, which is 0.5 to 1.5 s at 24 fps.

- Consequences: redirects attention without a cut and ties the two subjects together.

- Insight: the pull needs a motivation, such as a sound, a look or an action, or it reads as an effect.

- Failure modes: planes too close to differ; a pull that starts or stops abruptly. Check: freeze the first and last frames and confirm one subject is sharp in each.

- Basis: working default.

### Cards C: blur and optics

**Shutter-angle motion blur**

- Definition: blur from the time the shutter is open during each frame, set as an angle.

- Parameters: shutter angle in degrees. Exposure time = (angle ÷ 360) ÷ fps. Blur length = speed × exposure time, which equals the distance travelled per frame × (angle ÷ 360). Example at 24 fps and 1920 px/s (80 px per frame): 90° gives 20 px of blur, 180° gives 40 px, 270° gives 60 px, 360° gives 80 px.

- Consequences: 180° is the standard film look. Smaller angles make motion crisp and staccato; larger angles smear and soften.

- Insight: blur length is a fixed fraction of the per-frame travel, so doubling the speed doubles the blur and changing the frame rate changes it too. Set the angle, not a pixel length.

- Failure modes: blur applied twice (by the renderer and by an effect); blur over text that has to be read; zero blur on fast moves, which strobes. Check: pick the fastest object and confirm its blur is about half its per-frame travel at 180°.

- Basis: formula as given in the blur section above; the worked example was computed.

**Smear frames and multiples**

- Definition: a hand-drawn answer to blur, by stretching or repeating the drawing across a fast move.

- Parameters: stretch length up to the per-frame travel; one to three frames; whether the smear is a stretch, a multiple (several overlapping copies) or a speed line.

- Consequences: the eye reads speed without a blurred pose. The extreme poses stay crisp so the action still reads.

- Insight: put the smear on the in-between frames and keep the two extreme poses clean. A smear on both extremes dilutes the pose.

- Failure modes: a smear that is longer than the move, which looks like a glitch; a smear in a style with no other distortion. Check: step through the move and confirm the first and last frames are clean drawings.

- Basis: working default; the technique is named in the blur table above.

**Depth of field**

- Definition: the range of distances that appears sharp.

- Parameters: aperture (f-number N), focal length f, focus distance and the circle of confusion c. Hyperfocal distance H = f² ÷ (N × c) + f. Example: 50 mm at f/2.8 with c = 0.025 mm gives H of about 35.8 m; focused there, everything from about 17.9 m to infinity is acceptably sharp.

- Consequences: shallow depth separates the subject and isolates it. Deep depth keeps the environment readable.

- Insight: a longer lens, a wider aperture or a closer subject all make the field shallower. In 3D you can set these directly; in 2D you fake it with layered blur that grows with distance from the focal plane.

- Failure modes: blur on the thing the audience must see; blur that jumps between layers. Check: sample the blur radius of three layers and confirm it rises smoothly with distance from focus.

- Basis: standard optics; the circle of confusion is an assumption, so substitute the real one.

### Cards D: structure and constraint

**Squash and stretch**

- Definition: deforming an object to show elasticity while it keeps its volume.

- Parameters: stretch factor on the axis of motion; in 2D the cross axis scales by the inverse so the area is preserved (sx × sy = 1). Example: a stretch of 1.3 along the move needs a width of 0.77. In 3D the volume rule gives about 0.88 on each cross axis.

- Consequences: it conveys softness and weight. Rigid objects deform little or not at all.

- Insight: the amount of squash sets the material: a small amount for a firm ball, a large amount for a water balloon. It should peak at the moment of impact or the fastest point.

- Failure modes: the object shrinks or grows overall because volume was not held; every object deforms by the same amount. Check: measure width × height at the extremes and compare with the rest pose.

- Basis: the volume rule is in the motion principles section above; the 3D figure was computed.

**Constraint set (Bass)**

- Definition: a short list of rules fixed before animating, such as the allowed directions, states and colours.

- Parameters: the allowed movement directions, speeds, palette entries and shapes. For Psycho, Bass limited himself to on/off, left/right, up/down and black/white, and the bars never cross.

- Consequences: coherence, a recognisable identity and a cheap production. A rule broken once reads as an event.

- Insight: write four rules before the first keyframe and keep the single break for the moment that matters. Too many rules stop being felt as rules.

- Failure modes: breaking a rule by accident; rules that are really preferences. Check: after the first pass, list every move that violates a rule and decide whether each is deliberate.

- Basis: documented for the Psycho restrictions (Art of the Title); the four-rule guidance is a working default.

**Gag layering (Avery)**

- Definition: a fixed opening and closing with a barrage of gags between them.

- Parameters: gag count, runtime and setup time per gag. The sources read do not quantify Avery's density, so measure a reference piece by counting its gags and dividing by its runtime.

- Consequences: speed and repeat value; each gag has little time to fail. The cost is that story must stay simple enough to carry the pile.

- Insight: keep each gag purposeful and cut anything that stalls the comedy, as Avery cut song breaks.

- Failure modes: a gag that needs more setup than the pace allows; gags stacked so close that none lands. Check: show it to someone cold and note which gags they miss.

- Basis: documented for the structure and for the cut of song breaks (Cartoon Research, Wikipedia); the counting method is a working default.

#### Cards E: transitions, type, masks, replacement, in-camera effects, lighting
These six were the gaps listed in v1.3. Each card ties back to a chapter where the technique is documented; numbers marked "working default" are starting points to test, not figures from a source.
**Cut and transition**
- Definition: the join between two shots, by hard cut, dissolve, wipe, match or smear.
- Parameters: hard cut 0 frames; dissolve 8–24 frames at 24 fps (working default, 0.33–1 s); a smear-bridge cut 1–3 frames.
- Consequences: a cut asserts a new place or beat; a dissolve asserts time passing or a link.
- Insight: cut on action, so motion carries across the join, and match the screen direction on both sides.
- Failure modes: a dissolve between two moving shots reads as a double exposure; check by stepping through the overlap.
- Basis: Avery's frame-trimming and Bass's match-cut titles are documented in their chapters; the frame ranges are working defaults.

**Type animation**
- Definition: moving letters or words so their motion carries meaning and reading order.
- Parameters: per-letter stagger 1–4 frames; reading time of about 0.25 s per word plus a 0.5 s floor (working default); stagger total = (n − 1) × delay + duration.
- Consequences: too fast cannot be read; too slow stalls the piece.
- Insight: let the motion reveal the word's meaning (Bass's kinetic title type), and finish the movement before the reading window starts.
- Failure modes: animating the last word out before it can be read; check by counting seconds against word count.
- Basis: Bass chapter (kinetic type); numbers are working defaults.

**Mask and reveal**
- Definition: hiding part of a layer with a shape and then moving the shape (or the layer under it) to show content.
- Parameters: mask feather 0–4 px for hard edges and 20+ px for soft; reveal duration 10–20 frames (working default).
- Consequences: controls where the eye goes; a moving edge adds a cue even before content appears.
- Insight: move the mask edge on an ease-out so the last of the reveal is slow enough to read.
- Failure modes: a mask edge that crawls against fine detail, or reveals text before its background settles; check by pausing at the midpoint frame.
- Basis: Bass and McLaren (optical printing, stencil effects) document the idea; numbers are working defaults.

**Replacement animation**
- Definition: swapping pre-made parts (faces, mouths, hands) frame by frame instead of deforming one model.
- Parameters: part library size, swap rate (usually on twos, 12 per second at 24 fps, a working default), and a fixed registration point per part.
- Consequences: consistent, repeatable acting and fast iteration at the cost of a visible step between parts.
- Insight: design the library for the range of acting you need before shooting, and keep transitions between similar parts small.
- Failure modes: parts that drift in registration, producing jitter; check by flipping between two parts over a fixed overlay.
- Basis: Laika chapter (rapid-prototyped replacement faces); the swap rate is a working default.

**In-camera effect**
- Definition: an effect made by the camera and set, such as multiple exposures, mattes, or back-lit glow, and not added later.
- Parameters: exposure count, frame registration, and a record of light settings per layer.
- Consequences: no render pass and a physically convincing result, but every mistake means reshooting.
- Insight: keep a per-layer log, because reshooting without one cannot match.
- Failure modes: light drift between exposures; check by shooting a grey card at the start and end of each pass.
- Basis: Bluth chapter (in-camera effects); the log and grey-card checks are working practice.

**Lighting (as motion design)**
- Definition: choosing direction, hardness, colour and intensity of light so form, mood and focus read, and animating them deliberately.
- Parameters: key-to-fill ratio 2:1 (soft) to 8:1 (dramatic), a working default; colour temperature step of 500–1000 K between warm and cool; intensity change over 12–30 frames for a visible shift.
- Consequences: light is the cheapest tool for directing the eye and mood.
- Insight: light the focal point brighter or warmer than its surround before adding any other emphasis.
- Failure modes: two competing key lights; check by squinting at the frame or blurring it, and the brightest area should be the subject.
- Basis: Laika chapter (multi-pass lighting) documents the multi-pass approach; ratios are working defaults.

What these cards still lack. The cards above are the techniques where the earlier sections gave only a one-line definition. Cards E (above) now cover transitions and cuts, type animation, masks and reveals, replacement animation, in-camera effects and lighting. Still without cards: easing curves for 3D camera moves (sound and loop construction now have first-pass cards in the sound-and-loops section, but on thin sources).


### Cards from the Chuck Jones chapter

**Beat lead (one-frame offset)**
- Definition: place the key pose of an action one frame before the audio beat so it reads as on the beat.
- Parameters: offset 1 frame (41.7 ms at 24 fps); apply to the pose that lands, not to the whole move.
- Consequences: too late reads as lag; too early reads as anticipation of a different action.
- Insight: Jones's reported finding was that the pose one frame early lands best; a commonly cited explanation (mine, not his) is that viewers tolerate picture slightly ahead of sound better than behind it.
- Failure modes: applying it to a slow ease where the landing frame is ambiguous; check by stepping the exposure sheet against the audio waveform.
- Basis: Jones's reported working practice (Korkis, 1976); the 41.7 ms figure is computed (1000 ÷ 24).

**Smear with hold**
- Definition: replace the in-betweens of a fast move with one stretched or blurred drawing, framed by two held poses.
- Parameters: smear lasts 1–3 frames at 24 fps; holds long enough to read (commonly 6+ frames, a working default, not a documented figure).
- Consequences: cheaper than full animation, and the contrast between hold and smear makes the speed read.
- Failure modes: weak poses on the holds, which Jones warned against.
- Basis: documented technique (Dover Boys); numeric defaults are working defaults.

**Given**
- Definition: a rule about a character or series that stays fixed so variation can happen inside it.
- Parameters: 5–10 rules (the Road Runner list has nine to eleven depending on the version quoted); each must be testable on a storyboard.
- Consequences: faster writing and cheaper production; cost is predictability.
- Failure modes: rules nobody can check; fix by writing each as a yes/no question.
- Basis: documented (Jones); count is a working default.



### Cards from the Norman McLaren chapter

**Segment-and-check (drawn-on-film)**
- Definition: work a film in short measured segments, check each against the music on playback, and redo the ones that miss.
- Parameters: segment of about 5 seconds, which is 120 frames at 24 fps (computed from the Begone Dull Care account).
- Consequences: quick feedback and no render; cost is that sections can drift apart in style.
- Insight: review at the length of a musical phrase, not the whole piece.
- Failure modes: editing a segment without re-checking its seams; check by playing the join, not the segments alone.
- Basis: documented working method; the frame count is derived.

**Drawn pitch by mark density**
- Definition: on a 24 fps optical track, a pattern repeated n times per frame sounds at 24 × n Hz.
- Parameters: 440 Hz is about 18.3 repeats per frame (440 ÷ 24); a six-octave range spans a factor of 64 in frequency.
- Consequences: exact, repeatable pitch and perfect picture sync.
- Insight: the same measurement idea (marks per frame) works for rhythm in the picture.
- Failure modes: a pattern that does not complete whole cycles within a frame may click at frame boundaries (my expectation, untested); check by playback against a reference tone.
- Basis: BFI and Erudit descriptions give the mapping and the six-octave range; the 24 × n arithmetic is a derived working calculation, not quoted from a source.

**Pixilation**
- Definition: animating live performers by posing them between exposures.
- Parameters: the sources document no frame rates; as a working default, start with 2 frames per pose and adjust by test.
- Consequences: people move like objects; the uncanny reading carries the film's meaning.
- Failure modes: performers who cannot hold the pose; use floor marks and test strips.
- Basis: documented technique, numeric default is mine.



### Cards from the Richard Williams chapter

**Timing then spacing**
- Definition: decide the number of frames an action takes, then decide how the drawings are spread across them.
- Parameters: total frames (for example 12 frames = 0.5 s at 24 fps); spacing as the ratio of successive distances (for example 1 : 2 : 4 for an ease-in, a working default).
- Consequences: timing sets energy and weight; spacing sets smoothness and ease.
- Insight: changing timing changes meaning; changing spacing changes feel.
- Failure modes: even spacing everywhere (reads as floaty); check by plotting distance per frame.
- Basis: documented principle; the ratio is a working default.

**Key, breakdown, in-between pass order**
- Definition: draw keys first, breakdowns second, in-betweens last, reviewing the whole move after each pass.
- Parameters: for a 24-frame move on twos, 12 drawings: for example 3 keys, 2 breakdowns, 7 in-betweens (illustrative count, not from a source).
- Consequences: errors caught early cost less.
- Failure modes: skipping breakdowns, so the path between keys wobbles; check by flipping keys and breakdowns before in-betweening.
- Basis: the vocabulary is documented in reviews; the counts are illustrative.

**Ones versus twos**
- Definition: choose how long each drawing is held.
- Parameters: on twos, 12 drawings per second at 24 fps; on ones, 24.
- Consequences: ones are smoother and costlier; twos are the common default with ones for fast or delicate moves.
- Failure modes: mixing ones and twos in a single move so it stutters; keep one rate per action.
- Basis: documented (Ebert's site, AWN) and the rates are arithmetic.



### Cards F: modern titles, screen graphics, hybrid animation

**Diegetic authorship**
- Definition: design an artifact as the character's own work, so style carries story.
- Parameters: name the author in one sentence before designing; list the three physical traits that follow (hand, tool, material).
- Consequences: every texture choice becomes a character choice; cost is that off-style polish breaks the idea.
- Insight: mix a neutral element (Helvetica in Se7en) with the hand-made so the hand-made reads as intent.
- Failure modes: an author sentence that does not constrain anything; check by asking what the author would not do.
- Basis: documented (Cooper); the parameters are working defaults.

**Slow portrait**
- Definition: slow footage so a face or figure floats.
- Parameters: playback at 10–20% of source speed, so 1 s becomes 5–10 s (computed).
- Consequences: dignity and dreaminess; needs source frames or optical-flow interpolation to avoid stepping.
- Failure modes: visible stutter below about 10%; check by scrubbing at playback speed.
- Basis: documented (Clair, True Detective); the stutter threshold is a working default.

**Projected stills on low-poly geometry**
- Definition: map photographs onto simple 3D shapes and move a camera through them.
- Parameters: the parallax shift of a layer is proportional to 1/depth (already in the camera section), so keep depth ratios between layers above about 1.5:1 (working default).
- Consequences: convincing depth at low cost; stretching appears where the camera leaves the projection angle.
- Failure modes: smeared texture on side surfaces; check by orbiting 15° past the planned move.
- Basis: documented (Clair; Fortiche per a trade article).

**Mixed frame rate with step keys**
- Definition: hold poses on twos for graphic punch while leaving secondary motion on ones.
- Parameters: twos = 12 poses per second at 24 fps; smear or ink line 1–2 frames (42–83 ms).
- Consequences: a hand-drawn rhythm, but simulations (hair, cloth) need continuous motion.
- Insight: animate on ones, bake, and delete every second key if posing directly on twos feels mechanical (Panko).
- Failure modes: mixed step and spline keys on one control; check with an automated key-type test.
- Basis: documented (Spider-Verse); numbers are arithmetic.

**Graphic substitution**
- Definition: replace a photographic effect with a drawn one: dots for glow, lines for shadow, motion lines for blur, colour offset for depth of field.
- Parameters: choose one substitute per effect and keep it for the whole piece.
- Consequences: a consistent graphic language; cost is that each effect needs a style rule.
- Failure modes: leaving one default blur in a shot, which breaks the language; check by searching renders for smooth gradients.
- Basis: documented (Spider-Verse).

**Light-casting interface**
- Definition: treat a screen or hologram as a light source in the scene.
- Parameters: cast colour and intensity from the graphic's own palette; match depth of field to the plate.
- Consequences: the graphic sits in the shot instead of on it.
- Failure modes: floating graphics with no cast light; check by covering the graphic and comparing the actor's face lighting.
- Basis: documented (GMUNK).

**Class-coded screen**
- Definition: sort interfaces into tiers by owner and wear, and keep each tier's look consistent.
- Parameters: 3 tiers (police, corporate, ordinary) as in Territory's brief; one palette rule per tier.
- Consequences: viewers read power from the look of a screen.
- Failure modes: a tier that is never seen, or two tiers that look alike; check on a contact sheet.
- Basis: documented (Territory).



### Cards G: type, titles, independent pipelines

**Era-matched type motion**
- Definition: choose how letters arrive (lock, slide, drift, flicker) to match the visual language of the period or genre.
- Parameters: the motion verb, and a reference title from the same period; assembly time of 2–4 s for a title (working default).
- Consequences: the motion tells the audience the era before the words are read; a mismatched motion reads as anachronism.
- Insight: test the first obvious motion against the era's films and discard it if it does not match (the rigid lock in Stranger Things failed this test).
- Failure modes: snapping or bouncy easing in a period piece; check against two reference titles.
- Basis: documented (Stranger Things interview); the timing is a working default.

**Optical flaw as texture**
- Definition: add jitter, grain, flicker and colour shift to imitate an optical process.
- Parameters: grain from scanned film stock; flicker as a small brightness variation (a working default of 2–5%); colour shift only during fades.
- Consequences: warmth and period feel; overuse looks like a filter.
- Insight: study the imperfections of the real process, not its polish, and then hold back, as Dan Perri advised.
- Failure modes: flaws on every frame, which fatigues the eye; check by muting the effect and seeing if the sequence still holds.
- Basis: documented (Stranger Things); the percentages are working defaults.

**Typeface recut**
- Definition: rebuild a title around the distinctive parts of a chosen face (counters, serifs) instead of setting it as-is.
- Parameters: choose 2–3 features to emphasise; keep spacing consistent with the face.
- Consequences: a title that feels designed for the show; cost is time and legal checks on the face.
- Failure modes: breaking readability by distorting counters too far; check at the smallest target size.
- Basis: documented (Stranger Things); the feature count is a working default.

**Credit legibility**
- Definition: ensure each name can be read.
- Parameters: on-screen time of about 0.25 s per word plus a 0.5 s floor (so a two-word name is about 1 s), and cap height of at least 3% of frame height (about 32 px at 1080p, computed); both are working defaults to check on the smallest screen.
- Consequences: people read their names; too-small type draws complaints.
- Basis: the principle is documented (Fong's anecdote about Harold Ramis); the numbers are mine.

**Minimal-palette start**
- Definition: design in black and white or a minimal palette first and add colour last.
- Parameters: a maximum of one accent colour at the first review (working default).
- Consequences: structure and hierarchy are judged before colour hides problems; heavy colour early makes interfaces look like toys, per Thorp.
- Failure modes: an accent that is also the only structure; check by viewing in greyscale.
- Basis: documented (Thorp); the one-accent limit is a working default.

**Boards against the track**
- Definition: storyboard against the music, not before it.
- Parameters: frames per beat = fps × 60 ÷ BPM, so 12 frames per beat at 120 BPM and 24 fps, or 48 frames per 4/4 bar (computed); one board per phrase.
- Consequences: shot lengths land on musical boundaries.
- Failure modes: the music is later recomposed, so keep cut points labelled by bar, not by frame (the Stranger Things team had this happen).
- Basis: documented (Buck, Counterpart, Stranger Things); formula already in the timelines section.

**Single-render pipeline**
- Definition: light and render so the render is final and add only one colour correction.
- Parameters: a few lights plus volumetrics; one grade pass.
- Consequences: speed and a consistent image; cost is that fixes mean re-rendering.
- Insight: give a short deadline (Beeple now uses about a month for short videos) because long projects invite second-guessing.
- Failure modes: an unresolved look discovered late; check with a full-resolution test frame early.
- Basis: documented (Beeple); the early test frame is a working practice.



### Cards H: advertising, activation, digital craft

**Medium-as-proof**
- Definition: make the claim physically true so the audience can verify it by looking.
- Parameters: the one property to prove (for example, shadowless, in-camera, real glass); a short list of rejected digital shortcuts.
- Consequences: credibility and press value; higher cost and less room to fix in post.
- Insight: choose the material that makes the idea impossible to fake, then say so.
- Failure modes: a physical build the audience cannot tell from CG; check by showing the film to someone cold and asking what they think was made digitally.
- Basis: a pattern I derived from three documented cases; no maker states it as a rule, and the check is mine.

**Flat-light fake dimension**
- Definition: remove shadow and modelling so a three-dimensional set reads as flat.
- Parameters: key-to-fill ratio close to 1:1 and a fixed high camera angle (working defaults); the Coinbase example used about 9–10 m (Techeblog, unverified).
- Consequences: a game-like image from a physical set; light is hard to place and faces lose depth.
- Failure modes: residual shadows that betray the build; check by desaturating and looking for any shadow edge.
- Basis: documented (Your Way Out); the ratio is a working default.

**Print-to-surface texture**
- Definition: print low-resolution digital textures on paper or fabric and apply them to physical objects.
- Parameters: texel size as a share of frame height (a working default is a visible grid at the main camera distance); matching printed seams.
- Consequences: a digital look in camera; costume and set cost.
- Failure modes: texture scale drifting between objects; check with a locked-off frame of all surfaces together.
- Basis: documented (Your Way Out); the check is mine.

**Gradual realism ramp**
- Definition: start in a stylised language and add real detail slowly so the change is felt, not seen.
- Parameters: number of steps and the order of what becomes real first (set, costume, light); one visible break only at the intended transition.
- Consequences: emotional alignment with the character; risk of looking inconsistent.
- Failure modes: a step the audience notices early; check by cutting the film into thirds and asking which third first feels real.
- Basis: documented (the creators' account); the check is mine.

**Glass-and-light mnemonic**
- Definition: build a mark from a transparent object and animate with camera and coloured light instead of moving the object.
- Parameters: candidate count (several were sculpted), test period (several weeks), final lengths (5 s and 12 s).
- Consequences: a distinct, tactile identity; heavy testing cost.
- Failure modes: a mark that only works at one light angle; check by filming under three lighting set-ups and comparing silhouettes at thumbnail size.
- Basis: documented (Fast Company); the check is mine.

**Scannable field**
- Definition: design the physical mark for machine reading from uncontrolled cameras.
- Parameters: contrast between cut and uncut grass; minimum visible fraction that still scans (a working default is to test with a third cropped away); angles tested from the main broadcast positions.
- Consequences: the call to action rides inside the content; one failed scan on air wastes the moment.
- Failure modes: a code that scans only from the design angle; check with crops and oblique frames from real footage.
- Basis: the partial-visibility claim is documented (Ads of the World); the thresholds are working defaults.

**Borrowed grid as layout**
- Definition: use an existing information system (the periodic table, a barcode) as the structure for a message.
- Parameters: the number of items (the Periodic Fable uses 49) and what each item links to.
- Consequences: instant recognition of the format and a ready-made hierarchy; the joke fails if the borrowed system is unfamiliar.
- Failure modes: items with no proof behind them; check that each item has a source before launch.
- Basis: documented (Periodic Fable); the check is mine.

**Clue-drip timeline**
- Definition: release a story as a sequence of small reveals ending in a dated resolution.
- Parameters: announcement, cadence of clues (the Duolingo arc ran about two weeks), a participation mechanic, and a reveal.
- Consequences: sustained attention and earned coverage; some audience confusion or criticism.
- Failure modes: assets not ready for the drip; check that every clue asset exists before the first post.
- Basis: documented (Duolingo, in part); the readiness check is mine.



### Cards I: sound and loops

**Sonic logo brief**
- Definition: a very short sound built to be recognised and to prepare the listener.
- Parameters: duration about 3 s as in the Netflix example; one or two core sounds plus sweetening layers (working default: base recording plus 1–2 layers).
- Consequences: instant recall and a cue for what follows; long sounds are tuned out.
- Failure modes: a sound that only works on good speakers; check on a phone speaker and headphones.
- Basis: the length and sweetening are documented (Taylor); the layer count and check are working defaults.

**Sweetening**
- Definition: add layered sounds to a raw recording to make it more satisfying.
- Parameters: base source and one or two enhancement layers (for example a reversed instrument); level balance by ear.
- Consequences: a richer, more ownable sound; risk of losing the character of the base.
- Failure modes: the base becoming inaudible; check by muting layers one at a time.
- Basis: documented (Netflix chime account); the check is mine.

**Hit-point sync**
- Definition: mark the exact frames where sound events land and place visual events on them.
- Parameters: one hit marker per audible event; frames per beat = fps × 60 ÷ BPM (24 fps at 120 BPM gives 12 frames per beat, computed).
- Consequences: motion feels played, not pasted on; hand-syncing is slow (Beeple calls it time-consuming).
- Failure modes: music recomposed after the animation (as in Stranger Things); check by labelling markers by bar and beat.
- Basis: documented (Beeple, Stranger Things); the formula is arithmetic.

**Loop seam as state**
- Definition: build a loop so the next cycle continues the position, direction and speed the last one established.
- Parameters: one named period; frame count = seconds × fps (6 s at 30 fps is 180 frames, indexed 0–179); no duplicate endpoint frame.
- Consequences: an invisible restart; constant-speed motion cannot use ease-in-out at the seam without a pause.
- Failure modes: matching pictures with mismatched velocity, or a hitch from a duplicated first frame; check by playing at least three cycles in the final player.
- Basis: the frame-after-last rule is a practitioner post (Creative COW); the rest is tutorial-grade (Open Design) and unverified.

**Shared-period layers**
- Definition: make every layer in a loop repeat in a whole number of cycles of one period.
- Parameters: period in seconds; each layer's cycle length divides the period (a 4 s layer and a 6 s layer only realign after 12 s, computed).
- Consequences: no secondary element resets at the seam; shorter loops need simpler layers.
- Failure modes: a particle, texture or camera state that does not return; check by isolating each layer and comparing its first and last states.
- Basis: the principle is stated by Open Design; the 12 s case is my arithmetic.

**Cosine return**
- Definition: for back-and-forth motion, use a cosine path so position and velocity repeat and speed is zero at the ends.
- Parameters: travel distance and cycle length; peak speed rises for a given cycle, so shorten travel or lengthen the cycle if the middle feels too fast.
- Consequences: a smooth reversal; a slightly longer cycle.
- Failure modes: a middle that feels rushed; check by plotting speed and looking for a spike.
- Basis: tutorial-grade (Open Design); unverified.

**Audio at the seam**
- Definition: make the sound loop as well as the picture.
- Parameters: the loop length as a whole number of beats; a fade-free join where the music allows.
- Consequences: no click at restart and no broken phrase timing.
- Failure modes: a click or timbre change at the join, or sound-only cues lost in silent autoplay; check on the encoded file with sound on and off.
- Basis: tutorial-grade (Open Design); the beat rule is a working default.

**Performance dial**
- Definition: tune a non-human character's performance by adding human qualities in steps until it reads as fun instead of unsettling, while keeping one signature trait.
- Parameters: number of review stages (working default: three or four) and the one trait to keep.
- Consequences: an approachable character; too far makes it generic.
- Failure modes: an uncanny or creepy read; check by showing a cold viewer a clip and asking how it feels.
- Basis: documented (Untold on Okto); the stage count and check are mine.



### Cards J: placement of objects, software and services

Section names in the mapping table are working labels.

#### Physical objects
**Hero, detail, context**
- Definition: three shots that reveal the whole object, show its features up close, and place it in use.
- Parameters: one slow-moving set element for depth, a slow consistent camera move, edge lighting; a context shot in a real scene.
- Consequences: the viewer learns shape, features and use in that order.
- Insight: each shot answers a different question: what is it, what does it do, where does it live.
- Failure modes: three shots that all answer the first question; check by writing the question each shot answers.
- Basis: practitioner advice in a tripod maker's promotional piece (Manfrotto); not Apple's own process.

**Travelling edge light**
- Definition: move a light, not only the object, so a line of light runs along an edge.
- Parameters: one soft panel behind the object on a motion rig, speed matched to the camera move (working default).
- Consequences: the edge reads as a designed surface and the shot gains motion without moving the product.
- Insight: the highlight is the subject of the shot.
- Failure modes: a flicker or a hard-stop at the end of the rig; check by scrubbing the highlight frame by frame.
- Basis: documented in one source (Manfrotto); the parameters are mine.

**Matched orbit**
- Definition: a camera move around an object with the pan rate matched to the slider or dolly speed.
- Parameters: a short curved track for macro (two-foot radius in the source), shallow depth of field.
- Consequences: highlights slide along corners, which builds dimension.
- Insight: orbit is about light changing on the form, not about camera travel.
- Failure modes: a drifting frame when pan and travel disagree; check by watching whether the object sits still in frame.
- Basis: documented (PremiumBeat).

**Material-matched light**
- Definition: choose the light by the material.
- Parameters: a long source at 45 degrees above and in front for a highlight line on hard goods; hard back light to separate edges; light from below for translucent or transparent objects; raking light for soft or fibrous goods (my inference).
- Consequences: the material reads correctly in seconds.
- Insight: a wrong match makes real materials look fake.
- Failure modes: flat light on a textured object; check by freezing a frame and asking what the material is.
- Basis: the first three are documented (PremiumBeat); raking light for soft goods is my inference.

**Double motion**
- Definition: combine a turning object with a moving camera, kept simple.
- Parameters: one slow turntable plus one slow slider move.
- Consequences: richer parallax at low cost.
- Insight: the advice is to make the shot about the product, not the move.
- Failure modes: two fast moves competing; check by muting one move and seeing which the eye follows.
- Basis: documented (PremiumBeat), with a cinematographer's preference for parking the subject and shooting it considered (ASC).

**Reflection as design**
- Definition: build the reflection the product will carry.
- Parameters: a large reflective surface moved by fans and lit from outside the frame (one Audi example).
- Consequences: highlights that behave like liquid metal.
- Insight: on shiny products the set is the lighting.
- Failure modes: a visible rig in the reflection; check the highlight areas at full resolution.
- Basis: one cinematographer's account (ASC); not a general method.

**Clean-appeal macro**
- Definition: shoot a non-food product's reaction the way food is shot to look irresistible.
- Parameters: study the product's chemistry first, then stage reactions on paper, glass or in tanks; hundreds of tests in the source.
- Consequences: colourful, unpredictable results that show effect.
- Insight: macro makes an invisible effect into a visible one.
- Failure modes: beauty with no link to the product claim; check by naming the claim each macro proves.
- Basis: documented (LBB, Ypê); the director's rejection of CGI is his opinion.

**Speed mix**
- Definition: shoot a fast event at high speed and the human action at normal speed, and cut or combine them.
- Parameters: 500 fps for the event, 25 fps for the person in the source.
- Consequences: the person feels real and the event feels huge.
- Insight: the contrast between speeds is the effect.
- Failure modes: a mismatch in light or motion blur between the two; check by comparing exposure of both takes.
- Basis: documented (Shots, Zoflora).

**Show the invisible, anchor with one real object**
- Definition: use CG for what cannot be filmed (internals, water) and finish on a real shot.
- Parameters: camera data exported from previs and lighting captured on set to match CG.
- Consequences: believable internals.
- Insight: one real object certifies the rest.
- Failure modes: CG lighting that does not match the plate; check by overlaying the lighting reference.
- Basis: documented (AWN, Dyson); date unknown.

**Multi-format framing**
- Definition: frame a shot so 16:9, 9:16 and 1:1 all work.
- Parameters: shoot large with nested crops and leave headroom and footroom for the vertical.
- Consequences: one shoot, three deliverables.
- Insight: the vertical crop sets the margins.
- Failure modes: a product cut off in vertical; check with a framing chart on every setup.
- Basis: one cinematographer's practice (ASC).

#### Software
**Honest capture, designed frame**
- Definition: show real app footage and design the text, order, hotspots and sound around it.
- Parameters: up to 30 seconds, muted-first text, one score, UI sounds.
- Consequences: a preview that passes review and is understood without sound.
- Insight: the constraint moves design to what surrounds the footage.
- Failure modes: text too fast to read or a transition implying a feature; check with sound off and a stopwatch on each text card.
- Basis: documented (Apple); the check is mine.

**Rebuilt interface composited into footage**
- Definition: redraw the interface in a design tool, animate it, and composite it into live footage.
- Parameters: design in Figma, motion in a motion tool, grade in a colour tool (one self-reported case).
- Consequences: full control of timing and placement.
- Insight: a rebuilt UI can show an ideal state, which raises an honesty obligation (my inference).
- Failure modes: the film showing states the app cannot reach; check each state against the shipping build.
- Basis: a portfolio self-report (Contra); the honesty check is mine.

**Self-lit screen exposure**
- Definition: handle a bright screen that over-exposes against the room.
- Parameters: either light the room up to the screen or replace the screen in post with a keyed overlay.
- Consequences: readable screen and visible surroundings.
- Insight: the camera sees a bright small window and a dark room.
- Failure modes: a clipped screen; check the waveform on the screen area.
- Basis: documented in a dated write-up (Fumberger); the waveform check is mine.

**Cursor and finger as performers**
- Definition: treat the pointer's path or the finger's gesture as acting.
- Parameters: cursor speed and hesitation; touch hotspots in store previews.
- Consequences: intent and tension read without dialogue.
- Insight: hesitation shows doubt.
- Failure modes: an aimless cursor or a finger hiding the target; check by watching with the interface blurred and asking what the cursor wants.
- Basis: documented in film use (Frame.io, Searching, Missing) and in Apple's hotspot allowance; the check is mine.

**Plausible content, hero first**
- Definition: keep on-screen numbers and text plausible, and put effort into the screens the script needs.
- Parameters: numbers within a believable range; background screens with only a few moving elements.
- Consequences: screens that go unnoticed unless they carry a beat.
- Insight: random filler breaks belief.
- Failure modes: impossible values or scrolling gibberish; check each hero screen against the scene's story beat.
- Basis: documented in two interviews (Eszenyi, Højlund).

**Message in frame**
- Definition: put message text into the shot beside the actor instead of cutting to a phone.
- Parameters: open negative space, plain sans-serif, flat still bubbles or none.
- Consequences: the actor's face and the message share one shot.
- Insight: text is staging, not a cutaway.
- Failure modes: text covering the performance or drifting with the device; check by freezing a frame and asking whether the face is clear.
- Basis: documented (Frame.io; Zhou via snippet).

#### Services
**Performance episode**
- Definition: show one instance of the service performed well.
- Parameters: a specific person, place and moment.
- Consequences: the service becomes an event the viewer can imagine.
- Insight: an episode needs a before and an after.
- Failure modes: an episode with no stake; check by asking what the person would lose without the service.
- Basis: a defined technique (Mittal via Clow and colleagues); the check is mine.

**Performance documentation made personal**
- Definition: turn performance data into a view that concerns one person or object.
- Parameters: data tied to a single home, in the source case a home's own voice.
- Consequences: data becomes relevant.
- Insight: a statistic is abstract until it is about you.
- Failure modes: a number nobody can place; check by asking whose number it is.
- Basis: technique defined (Mittal via Clow and colleagues); the Haven mapping is mine.

**Physical representation**
- Definition: show a tangible part of the operation.
- Parameters: the airplane, the vehicle, the counter.
- Consequences: a concrete anchor.
- Insight: a proxy only works if it is part of the service.
- Failure modes: a generic stock object; check by asking whether the competitor could show the same thing.
- Basis: defined technique (Mittal via Clow and colleagues).

**Time device**
- Definition: use a built-in clock of the service (a countdown, a before and after) as the story clock.
- Parameters: one visible duration with stakes.
- Consequences: the service is the structure of the film.
- Insight: services unfold in time, so time is their surface.
- Failure modes: a countdown with no consequence; check by asking what changes at zero.
- Basis: the Uber case is documented only in outline (Creative Salon); the card is my inference.

**Personification**
- Definition: give the intangible a voice or a character.
- Parameters: a voiced home, a mascot.
- Consequences: a relatable stand-in.
- Insight: a character carries attitude that a policy cannot.
- Failure modes: a mascot with nothing to do with the service; check by asking what the character does that the service does.
- Basis: a vendor blog lists mascots for intangible brands (Foxy); the voiced home is documented in outline (Creative Salon).

#### In-scene placement
**Character-extension placement**
- Definition: build the product into a character's costume or props so it carries identity.
- Parameters: the costume designer and brand co-develop pieces.
- Consequences: the product reads as the character, not as an ad.
- Insight: the strongest placement is a design decision made before the shoot.
- Failure modes: an ornament that could be swapped for any other; check by asking what the character loses without it.
- Basis: documented in summary (Creative Salon, Tiffany and Netflix).

**Camera-ready silhouette**
- Definition: choose products that hold up on camera.
- Parameters: clean silhouette, legible from several angles, multiple units, reliable across takes.
- Consequences: fewer resets and clearer reads.
- Insight: the constraint is logistical as much as visual.
- Failure modes: intricate detail that vanishes at distance; check the product at the widest shot.
- Basis: a seller's checklist (Hollywood Branded).

**Dwell budget**
- Definition: limit the time the camera holds on a placed object to what the scene needs.
- Parameters: working default, hold it only as long as a character would look at it.
- Consequences: the placement reads as part of the scene.
- Insight: a shot that lingers a beat too long reads as an ad break.
- Failure modes: a lingering insert or an object labelled toward the camera; check by cutting the product shot and seeing whether the scene still works.
- Basis: a practitioner remark in a snippet (Social Samosa); the parameter is my working default.


