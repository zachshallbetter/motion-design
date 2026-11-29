# Repair index, by symptom

Look up what the viewer said, then check the likely causes in order. Each fix names the check that confirms it.

| The viewer says | Likely causes | Check | Fix |
|---|---|---|---|
| "It feels weightless" | Constant speed; no lead-in or settle; falls on a clean arc; nothing reacts to it | Speed per frame across the move; `terminal_velocity` | Ease by mass, add overshoot or settle, let air act on light things, add a reaction in what it touches |
| "The hand looks detached" | Sleeve or wrist ends inside the frame; no contact shadow; hand and object move on different curves | Frame edges plan; crop at the contact | Run the arm out of frame, add contact shadow, parent the object to the hand until release |
| "The grip looks strange" | All digits on one side; fingertips not on the surface; object resting on, not held | Silhouette and occlusion at contact | One digit in front and one behind, pads flattened on the surface, object turns with the fingers |
| "The throw feels sideways" | No depth cue; release direction differs from the hand's path | `handoff()` angle; scale and shadow across the shot | Scale, overlap and shadow change along the path; release along the hand's direction |
| "It leaves the hand too early or too late" | Release frame not at the hand's peak speed; fingers open on the wrong frame | `handoff()`, hand speed plot | Release at peak speed, open fingers from one frame before |
| "It pops out of the hand" | Object's first free speed differs from the hand's | `handoff()` ratio | Give the object the hand's velocity at release |
| "The hand just stops" | No follow-through | `follow_through()` | Carry on along the arc, decelerate, settle |
| "The title feels pasted on" | Subject's motion breaks at the title; lettering arrives during the move; position, size or speed jump at the join | `cut_match()`, pair sheet | Make the title an overlay on the continuing shot; ease the subject first, then bring letters in |
| "The cut jumps" | Direction reversed; size change too small; speed or background value jumps | `cut_match()` | Keep direction; change size by a full step or not at all; match speed |
| "I lost the plane" | Subject too close in value to the background; too small; edge-on to camera | `subject_contrast`, `at_size` | Change a value or add an edge, enlarge, turn the subject or the camera |
| "It flickers" or "it's busy" | Texture boiling too fast or too strongly; texture as strong as the subject | Phone-size frame; step three frames | Slow the boil (every 3 to 4 frames), lower its contrast, keep it off the subject |
| "It stutters" | Strobing; mixed cadence within one move; duplicated frame at a loop seam | `strobe_risk_frames` | Blur, smear or slow the move; one cadence per action; drop the duplicate frame |
| "It floats above the table" | Margin in the sprite; floor at the wrong height; shadow detached | Contact crop | Trim, set the floor through the base, attach the shadow |
| "Everything moves at once" | No hierarchy between primary, secondary and ambient motion | Mute layers one at a time | One primary move per beat; background recedes while the subject acts |
| "The background distracts" | Background motion during the key action | Watch the eye path on a strip | Hold the background during the action; let it react after |
| "I didn't see how it got from that to that" | A state was skipped | Object-state map | Show the missing state or cut on an action that implies it |
| "It's too fast to follow" | Real speed on a small subject; no hold before or after | Frames the action occupies | Slow the whole shot uniformly, add a hold either side |
| "It looks like a different film" | Style parameters mixed; an added element more polished | Style row of the verify table | One material vocabulary; restyle the odd element |
| "The paper looks like rubber" | Bending between creases; stretching facets | Edge-length test | Rigid panels on hinges; springback on landing |
| "The words go too quickly" | Reading time too short; letters still moving while read | 0.25 s per word plus 0.5 s | Finish the motion, then hold for the reading time |
