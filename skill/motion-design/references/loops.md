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
- **Verify** with `scripts/verify.sh <file> --loop`: it compares the first and last frames with the
  median of several neighbouring pairs across the piece. The manual version:

```bash
ffmpeg -v error -y -i out.mp4 -frames:v 1 first.png
ffmpeg -v error -y -sseof -0.04 -i out.mp4 -frames:v 1 last.png
ffmpeg -v error -y -i out.mp4 -vf "select='eq(n\,30)+eq(n\,31)'" -fps_mode passthrough adj-%d.png
python3 -I -W ignore -c "
from PIL import Image, ImageChops
def d(a, b):
    px = list(ImageChops.difference(Image.open(a).convert('RGB'), Image.open(b).convert('RGB')).getdata())
    return round(sum(map(sum, px)) / (len(px) * 3), 2)
print('seam', d('first.png', 'last.png'), 'ordinary step', d('adj-1.png', 'adj-2.png'))"
```

A still loop should give a seam near 0. A moving loop should give a seam about the size of the
ordinary step. A seam designed as an impact is judged by eye, from the last few frames and the first
few side by side.
