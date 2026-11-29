# Pretzel example (reference only)

Source of the final version (v9) of a 22.8 s, 1080x1920 cut-out animation built with Python, Pillow, NumPy, SciPy and ffmpeg.
It will not run as is: the image paths point at one session's uploads, and each script imports the one before it.

Where to find each pattern:

| Pattern | File | Look for |
|---|---|---|
| Fit broken pieces onto the whole photo (position, rotation, scale) | fit.py, fit2.py | `search`, `score_map` |
| Assembled states with torn ends showing only beside removed pieces | build.py | `state` |
| Choosing an order so the whole object can be dipped when an end is exposed | build2.py, build3.py | `whole_ok`, `opening` |
| Hand-held motion, anticipation and settle on a dip, several bites | build4.py | `dipy`, `hold`, the `K` key-frame table |
| Cup fill levels, drip stages | build6.py | `cup_at`, `drips` |
| Bite edges and painted cheese coat from material textures | build7.py, build9.py | `ragged`, `COATn` |
| Fitting what enters a container to its opening | build9.py | `fit` |
| 3D volume: camera, depth order, floor shadows, landing crumbs | build9.py | `P3`, `ground_shadow`, `crumbs_draw`, `scene` |
| Relighting turned sprites from silhouette normals | build9.py | `normals`, `relit` |
| Splashes with strings, floor splats, heaving surface | build10.py | `cheese_draw`, `wobble` |
| Synthesized effects driven by the event list | sound.py | `events.json` |
| Larger check frames | closeup.py | |

Known weaknesses left in it: stretched-photo liquid, synthesized sound, the cup and its cheese are not relit, and the code is a chain of patches.
