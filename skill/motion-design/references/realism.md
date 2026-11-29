# Realism gate: physical actions

Realism comes from physical behaviour, not texture. An idealised version (rigid rings, straight
edges, uniform thickness, a matte unlit surface) reads as fake however good the maps are. The first
spiral peel built for Peel failed exactly this way.

## Before modelling

1. **Gather 3–5 reference photos** of the real action: from the user, or a quick image search. If
   none can be had, describe from knowledge what the real thing does (weight, timing, what stays
   together, what scatters), write that into the scene sheet as unverified, and tell the user.
2. **Name the cause.** Every event needs a physical reason in the shot: leaves don't spill because a
   lid lifts; the container tips or is tapped. Put the cause in the storyboard row.
3. **Write down what the material keeps**, one line, into the style card. For example: "a one-strip
   orange peel keeps the sphere's shape and stretches apart like a pulled spring, each loop near its
   original radius, curved across its width, with the stem cap on top and the blossom cup on the
   fruit."
4. **List the end pieces and the exposed surface**: caps, cups, torn edges, and what's underneath
   once the cover is off.

## While modelling

- **Keep length**: a strip that uncurls or stretches trades radius for rise,
  `r' = r · sqrt(1 − (pitch / 2πr)²)`. Otherwise it grows and reads as rubber.
- **Keep thickness and irregularity**: real thickness (a peel is roughly a tenth of the fruit's
  radius), ragged cut lines, slight wobble. One cut line is shared by both neighbours.
- **Shape what's exposed**: model the surface beneath with its real relief (grooves along seams
  measured from its texture, dimples at the poles), since it reads in silhouette.
- **Invisible seams before the action**: pieces cut from one surface share vertices exactly (a whole
  number of samples per turn or row), and still-attached parts use the exact analytic normal.
- **Pieces from one shape function**: when a solid splits (segments, slices), build the pieces from
  the same function as the whole, so the swap at progress 0 is invisible.

## Test under one broad light

Before the final look, render the first moments of the action in a separate project (copy the
files, since HyperFrames' file server returns 404 for symlinks) with only the key light and a
mid-grey ground, using `render --start <s> --end <s>`. Watch for:
- the highlight travelling across the surface as it turns,
- the underside (matte pith, the back of a label) turning into view,
- shadows opening between the moving part and the body,
- anything clipped, floating or intersecting.

Fix what the test shows, then apply the final lighting.
