# Performance review: testing what a viewer feels, not only what the geometry says

A piece can pass every constraint and still read wrong. On the "Flight is Freedom" storyboard film the checks confirmed
that a fingertip tracked a paper corner and that the dart stayed in frame, and missed that the grip looked strange, the
throw felt sideways and the title interrupted the glide. This file is the procedure that catches those.

Contents: 1 Risk tests, 2 Acting checks at a contact or release, 3 Joins reviewed as pairs, 4 Which review took place,
5 Shot-aware checks, 6 Viewing size and comfort, 7 Revisions and the revision package, 8 Provenance.

## 1. Risk tests replace the single motion test

Before building, list every distinct risk in the piece and give each a short, cheap test with a pass condition written
down first. One hard moment proving the method is not enough for a film with several kinds of difficulty.

| Kind of risk | Cheap test | Pass condition, written before rendering |
|---|---|---|
| A contact (press, brace, pinch) | 1 to 2 s close on the contact | Pads on the surface, the right digit in front, no sliding |
| A grip that must read | One held pose, close, plus its silhouette | A stranger can say how it is held |
| A release, throw or hand-off | A strip of the 6 frames each side of release | `handoff()` and `follow_through()` pass; the last held and first free frames read as one motion |
| A shot join | The outgoing last frame beside the incoming first | `cut_match()` shows only the jumps you intended |
| A material doing something (fold, pour, tear) | 2 s of it | The material answers as its row in materials.md says |
| A look (hatching, grain, line) | One full-size frame and one phone-size frame | Subject separates; texture does not fight the subject |
| Lettering | The title frame at phone size | Readable; on screen long enough to read |

Run them at preview size. A failed risk test changes the plan or the scope before the full pass, and is reported.

## 2. Acting checks at a contact or release

Geometry answers "is it touching". These answer "does it read".

1. **Last held frame.** Is the grip still a grip? Fingers that have already opened, or a hand that has stopped, give the release away early.
2. **First free frame.** Does the object continue the hand's motion? `handoff(holder_pos, object_pos, release_frame, fps)`
   compares the holder's velocity with the object's: a ratio far from 1, or a direction more than about 20 degrees off, reads as launched by nothing.
3. **Silhouette at contact.** Fill the hand and object as one black shape. Can you still tell what is held and where?
4. **Occlusion.** Which digit is in front of the object and which behind? A pinch needs one of each. Everything in front, or everything behind, reads as resting on, not holding.
5. **Follow-through.** `follow_through(holder_pos, release_frame, fps)`: the holder keeps moving and slows; it does not stop on the release frame.
6. **Opening.** Fingers open across the release (one frame before to three after), leading digits first, not all on one frame.
7. **Direction in depth.** If the throw goes away from or toward the camera, scale, overlap and shadow must say so; otherwise it reads as sideways.

These came out of the grip-to-release lab (three takes of one throw: a fist that stops dead, the same fist releasing at
peak speed, and a pinch with wrist and follow-through). All three pass the contact geometry. Only the checks above tell them apart.

## 3. Joins reviewed as pairs

Never review a shot alone at its ends. For each cut, put the last frame out beside the first frame in (`check_shots`
writes these sheets) and compare the subject's position, size, pitch, screen direction, apparent speed and the background
value. `cut_match(a, b)` lists which properties jump.

- A match cut wants no jumps.
- A deliberate change of shot size wants a clear one (a full step), with direction and speed kept.
- A title or lettering that arrives while the subject is moving is a continuous overlay on that shot, not a new shot:
  keep the subject's motion unbroken under it, bring the letters in on their own track, and give the letters reading time
  after the motion has eased, not during it.

## 4. Which review took place

State it in the report, every time, because the three are not equal:

- **Stills and strips** (what an agent without playback has): poses, contact, silhouette, spacing. Not rhythm or feel.
- **Timed playback by a person:** rhythm, weight, whether a release feels free. The only way to judge feel.
- **Frame-stepping by a person** with a scrubber: the exact frame where something reads wrong.

When only stills were reviewed, ask the person for one specific judgement instead of a general opinion:
"on which frame does the plane feel free of the hand?"

## 5. Shot-aware checks

`check_shots(path, shots, boxes)` takes the shot list (frame ranges, intended holds, approved exits) and the subject's box
from scene data. It keeps three kinds of result apart:

- **File health:** decodes, frame count, blank frames, frozen runs, flash risk. Objective.
- **Per shot:** frozen runs outside the declared holds, the subject outside the safe area outside the approved exits,
  contrast at the start, middle and end, strobing measured on the box.
- **Per join:** the pair sheet.

A global foreground estimate is meaningless on full-frame scenery (it once flagged all 564 frames of a film as touching
an edge) and across cuts. Do not report those numbers for such shots.

## 6. Viewing size and comfort

- `at_size(path, out, width=390, frame=f)` for the frame with the smallest subject, the finest line and the lightest
  lettering. Check again on the delivery copy, after compression.
- Flash: no more than three flashes in any one second (`flash_risk_seconds` in the file health). Avoid large, fast
  alternations of contrast over much of the frame.
- Camera shake: short and decaying, never on lettering. Parallax and spin: avoid sustained, full-frame, fast motion.
- If the piece will be seen by a general audience or in a product, offer a lower-motion version: holds for moves, cuts
  for spins, no shake.

## 7. Revisions and the revision package

Record each note as: shot, frame range, asset or element, the change asked for, and the version it was fixed in. A note
on the throw then tells you which shots to re-render and which exports to replace.

Send a revision as a package:

1. The master file and a delivery copy.
2. Numbered stills of the changed moments.
3. A short list of changes, each tied to its note.
4. `compare([old, new], frames, out)`: old and new at the same frame numbers, so the difference is judged directly.

## 8. Provenance

Keep one table in the scene sheet: element, where it came from (storyboard, physical reference, drawn in code, generated,
licensed), licence or reuse terms, and where the notice is kept. Fill it when an asset is brought in, not at the end.
