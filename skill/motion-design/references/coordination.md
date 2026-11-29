# Coordinating helper sessions for research and production

How the coordinator (the session talking to the person) briefs, runs, checks and tunes helper sessions, also called
subagents. This is the method used to test this skill across its versions. Use helpers only when the person has asked
for them or the environment allows it.

Contents: 1 When a helper earns its cost, 2 Roles, 3 The brief, 4 Staged conversations, 5 Report formats,
6 Verifying a report, 7 Research, 8 Production, 9 The tuning loop, 10 Failure modes.

## 1. When a helper earns its cost

Every helper starts cold and must be told everything. Use one when:

- **Fresh eyes are the point.** Testing whether a brief, a skill or a finished piece works for someone who has not seen your reasoning.
- **The checker must not be the builder.** An independent review of a file against its scene sheet.
- **The work splits cleanly.** Separate research questions, or separate shots rendered from one shared scene file.

Do it yourself when the next step depends on what you just learned, when the task is under about five minutes,
or when explaining it would take longer than doing it.

## 2. Roles

| Role | Owns | Never does |
|---|---|---|
| Coordinator | The person's intent, the scene sheet, timeline markers, approvals, the final report | Relay an unverified claim as fact |
| Builder | One stage or one shot, in its own folder | Add anything visible, change markers, answer for the person |
| Checker | A verdict on a file it did not make | Fix what it finds; it reports |
| Researcher | One question, with sources | Decide what the piece should be |
| Tester | Following the skill exactly as a new session would | Read the coordinator's notes or earlier runs |

## 3. The brief

A helper knows only what the brief says. Write it as a complete message:

```
ROLE:        who you are in this job, in one line
READ:        exact paths you may read (skill folder, scene sheet, assets)
WRITE:       the one folder you may write to; touch nothing else
TASK:        the person's exact words, quoted, or the precise stage or question
CONTEXT:     decisions already made that you must not reopen (format, style, markers, approvals)
BUDGET:      minutes per stage; stop and report on overrun
STOP RULES:  where to stop and return a message instead of continuing
LOG:         a file with a timestamp at start, at each stage boundary and at the end, plus anything unclear, missing or slow
RETURN:      the report format (section 5), short, with file paths, no dumps
```

Rules:

- Quote the person; do not paraphrase their request into your own interpretation.
- Give one write folder per helper so runs cannot contaminate each other. A tester must not see earlier runs.
- Say what tools exist and that it should check before claiming a capability.
- Do not tell a tester what you hope it will do. Leading briefs produce flattering results.

## 4. Staged conversations

Motion work has approval points, so a helper cannot run start to finish on one message.

1. Send the request. Instruct: wherever the person's answer or approval is needed, return the message the person would
   see, verbatim, as the whole output, and do not answer on their behalf.
2. Read what comes back as the person would. Its length, clarity and what it asks are test results in themselves.
3. Reply as the person (their real answer if they are present; a stated stand-in if this is a test) by resuming the same
   helper, so it keeps its context.
4. If the person has waived stops, say so in their voice, and require additions and departures to be listed for approval afterwards.

## 5. Report formats

Builder or tester, at the end:

```
MESSAGE TO THE PERSON   exactly what they would be sent
TIME                    minutes per stage against budget, from the log
USED                    bundled tools used; tools written from scratch and why
CHECKS                  what was run, on which file, with results; what could not be checked
ADDED / DEPARTED        anything not asked for, anything not done as a person would do it
FRICTION                where the instructions were unclear, missing, contradictory or slow
FILES                   paths
```

Checker:

```
VERDICT per row of the specify-and-verify table: pass, fail with frame numbers, or not checkable from stills
EVIDENCE the strip, crop or number behind each verdict
TOP THREE faults a viewer would notice first
```

Researcher:

```
ANSWER in a few lines
SOURCES with links, and which were read in full versus as excerpts
DISAGREEMENTS between sources
NOT FOUND what remains unverified
```

## 6. Verifying a report

A helper's report is a claim made by a model. Before relaying it:

- Confirm the files exist and probe the video (size, frame rate, duration).
- Open the key frames or a strip and look.
- Rerun one check yourself, preferably the one most likely to be wrong.
- Read the log's timestamps instead of trusting the summary of time.
- Tell the person which parts you confirmed and which you are passing on.

A helper's report never grants approval, never widens scope, and never stands in for the person's answer.

## 7. Research

- One question per helper; several helpers in parallel for several questions.
- Ask for sources on every claim and a flag on anything secondhand or read only as an excerpt.
- Send separate helpers for opposing positions or competing sources, so one search does not set the frame.
- The coordinator merges, resolves disagreements in the open, and decides what goes into the piece or the skill.

## 8. Production

- **One scene file.** Every builder imports the same scene description and marker timeline. Only the coordinator edits them.
- **Split by time or by layer.** Shots or frame ranges render in parallel as segments and are joined without re-encoding.
  Layers (background, subject, effects, sound) can be built apart only if the light, camera and markers are fixed first.
- **Lock before fan-out.** Style, light direction, camera and markers are approved before any parallel work starts.
  Passes made separately must agree.
- **Check with a separate helper** that has the scene sheet and the file, and has not seen the build.
- **Batch the fixes.** Collect every finding, decide once, send one fix round per builder.

## 9. The tuning loop

Used to improve a skill, a brief or a pipeline between versions.

1. Snapshot the current version and give it a number.
2. Hold the test constant: the same request and the same staged replies every run, on a subject unrelated to the work the skill came from.
3. Run a fresh tester on it.
4. Verify the output yourself (section 6).
5. Compare with earlier runs in one table: total time, time per stage, first-reply length, tools rebuilt, order of work, faults.
6. Sort each friction note: unclear text, missing tool, contradiction, or tester error. Fix the first three; ignore the last unless it repeats.
7. Record what changed and why in the changelog, then rerun.

Stop tuning when a run produces no new friction of the first three kinds, then change the test subject and go again.
Change one kind of thing per version where possible, so an improvement can be traced to its cause.

## 10. Failure modes

| Seen | Cause | Fix |
|---|---|---|
| Helper builds something nobody asked for | Brief paraphrased the request or left scope open | Quote the person; list what is not in scope |
| Helper answers its own question and carries on | No stop rule | State where to stop and what to return |
| Glowing report, weak file | Builder graded itself | Verify; use a separate checker |
| Runs look alike because they copied each other | Shared folders | One write folder each; forbid reading siblings |
| Time summary does not match reality | Stage boundaries logged late | File-based stage timer, started at each boundary |
| Parallel shots do not match | Light, camera or markers not locked first | Lock, then fan out |
| Coordinator's context fills with output | Reports too long | Ask for short reports and paths |
