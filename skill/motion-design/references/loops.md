# Loops

For anything that autoplays and repeats: store previews, site heroes, social loops.

- **The last frame flows into frame 0.** Close on the opening's copy and layout, and return every
  animated property to its start value.
- **Periodic motion**: spin a whole number of turns per loop, and build "random" drift and tumble from
  sines whose frequencies are whole multiples of 1/loop-length:
  `sin(2π · n · t / LOOP + phase)` for integer n.
- **Never loop a one-way event by playing it backwards.** Spilled leaves flying back into a caddy,
  or a peel rewinding onto a fruit, reads fake at once. Return through a different, believable
  action: the lid closes over a fresh state, a hand-free sweep or gather, a cut on motion, a fade
  through a held moment, or a drop-in that resets the scene (the seam as an event, below).
- **Make the seam an event**: an object can fall during the last 1–2s and land on frame 0 (squashed),
  with the bounce continuing after it. The cut reads as the impact.
- **Verify** with `scripts/verify.sh <file> --loop`. It compares the first and last decoded frames
  with the median of up to eight neighbouring pairs. It records each sampled frame's timestamp and
  the source hash, and writes the images to a fresh directory on each run.
- A jump beyond the measured threshold makes `--loop` exit 1. Use
  `--loop-expect designed` when the brief calls for an intentional cut at the seam. Incomplete
  frame evidence exits 2 in either mode.

A still loop should give a seam near 0. A moving loop should give a seam about the size of the
ordinary step. The pixel difference is a heuristic. Judge an impact cut by eye, with the last few
frames and the first few side by side.
