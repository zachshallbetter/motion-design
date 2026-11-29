# Material and physical response

What an object is made of decides how it answers every force put on it. Fill the Materials line of the scene sheet from
this file, then animate causes (a hand, a throw, a release) and let the material produce the response.
Values are starting points for believable motion, not measurements. Helpers named here are in `scripts/motion_tools.py`.

Contents: 1 Four questions, 2 Material table, 3 Sheet materials: creasing, folding, turning, 4 Throwing,
5 Flight: lift, drag, trim, turning, 6 Falling and landing, 7 Liquids and soft solids, 8 Scale and slowing, 9 Checks.

## 1. Four questions per object

1. Does air matter? `terminal_velocity(mass_g, area_cm2)` under a few m/s means air governs the motion.
2. How does it bend: not at all, along creases only, as a drape, or as a wobble?
3. How does it start and stop: how much lead-in, how much overshoot, how long to settle?
4. What happens at contact: bounce, slide, stick, crumple, splash, and what sound?

## 2. Material table

| Material | Weight | In air | Bends | Starts and stops | Contact |
|---|---|---|---|---|---|
| Tissue | 20 g/m2 | Floats, drifts on any draught | Drapes, no memory | Instantly; trails far behind the hand | Lands silently, settles slowly |
| Paper | 80 g/m2 (A4 is 5 g) | Flat: sways down at about 1 m/s. Folded: glides | Along creases; curls slightly between them; reopens about 20 degrees | Follows the hand at once, flaps lag a few frames | Soft tick, slides a little, no bounce |
| Card | 300 g/m2 | Tumbles, falls faster | Needs force; creases crack; reopens more | Slight lead-in | Clack, small bounce, skids |
| Foil | 45 g/m2 | Flutters | Holds any bend, almost no springback | Instantly | Crinkle, stays where it lands |
| Cloth | 150 g/m2 | Billows, drags | Drapes and folds on itself; waves travel along it | Strong lag and follow-through | Collapses into a pile |
| Leaf | about 100 g/m2 | Sways, spins, spirals | Slight curl | Instantly | Silent, may slide |
| Rubber | 1.1 g/cm3 | Ignores air | Stretches and snaps back | Squash on impact | High bounce (0.8), several bounces |
| Wood | 0.6 g/cm3 | Ignores air | Rigid | Clear lead-in for big pieces | Knock, bounce 0.4, tumbles |
| Metal | 7.8 g/cm3 | Ignores air | Rigid (thin sheet dents and stays) | Slow to start, slow to stop, no overshoot | Ring, bounce 0.5, long slide or roll |
| Glass | 2.5 g/cm3 | Ignores air | Rigid | As metal | Clink, or breaks |
| Plastic | 1.0 g/cm3 | Light pieces drift | Flexes and returns | Quick | Clatter, bounce 0.5, skitters |
| Bread, pastry | 0.3 g/cm3 | Crumbs drift slightly | Tears with a ragged edge | Quick | Thud, no bounce, sheds crumbs |
| Jelly | 1.0 g/cm3 | Ignores air | Wobbles at one frequency | Lags, then overshoots repeatedly | Squash, long settle |
| Thick liquid | 1.1 g/cm3 | Ignores air | Flows slowly; strings and necks | Slow to start, keeps creeping | Mounds, then levels slowly |
| Thin liquid | 1.0 g/cm3 | Breaks into drops | Flows at once | Sloshes | Splashes into a crown and droplets |

Mass sets inertia: doubling the mass with the same push halves the acceleration, so heavy things need visible lead-in and
stop with a long ease and no bounce-back, while light things reach speed in a frame or two.

## 3. Sheet materials: creasing, folding, turning

- **A sheet does not stretch.** Every facet keeps its edge lengths at every frame. Test this on the scene data.
- **Creasing.** A crease is made by a pressing pass along the fold line: a quick sweep from the middle outward, about 0.2 to 0.4 s.
  After it, the line is a hinge. Before it, the sheet bows in a curve and will not hold an edge.
- **Folding.** The flap is a rigid panel turning on the hinge, through an arc in space, never a flat slide or a scale.
  It accelerates off the surface, is fastest near vertical, and lands with a small give. Mid-fold the free edge leads or bows slightly.
- **Springback.** Released unpressed, a paper flap reopens about 20 degrees with one small wobble; card more, foil almost none
  (`crease(u, target, springback, pressed, t_since)`). Pressed folds lie flat.
- **Thickness.** Layers stack. Each fold adds height, later creases sit beside earlier layers, not through them, and thick
  stacks resist folding and gape more. Draw upper layers above lower ones by a real offset.
- **Two sides.** Give the faces different tones so the viewer can follow which side is up.
- **Turning a sheet over.** It is lifted by one edge, pivots on the opposite edge or in the hand, and the free part lags and
  bows before it lands. It does not spin about its centre in mid-air.
- **Order.** Hands do one fold at a time, usually the dominant side second. Simultaneous symmetric folds are a departure.
- **Stiffness rises steeply with thickness** (roughly with its cube), so card needs slower, more forceful moves than paper.

## 4. Throwing

1. Wind-up: the object moves back and slightly down, 0.2 to 0.4 s, easing out to a brief stop.
2. Drive: acceleration along a slightly rising arc over about 0.15 s. The object stays attached to the hand's path.
3. Release: the object leaves with the hand's velocity at that frame, in that direction. Nothing speeds up after release.
4. Follow-through: the hand continues and decelerates; the object is now governed only by gravity and air.

Typical release speeds: a gentle paper-plane toss 3 to 5 m/s, a firm one 6 to 10 m/s, a tossed ball 5 to 10 m/s.
A light object thrown hard loses speed quickly; a dense one keeps it.

## 5. Flight: lift, drag, trim, turning

- **Lift** acts across the direction of travel and grows with the square of speed. Below `glide_speed(mass_g, wing_area_cm2)`
  the wing cannot hold the weight and the nose drops.
- **Drag** acts against travel and also grows with the square of speed, so a fast launch sheds speed quickly at first.
- **Glide ratio** is distance forward per unit of height lost once settled: about 3 to 6 for a paper dart, more for broad gliders.
  In `glide()` it is `cl / cd`.
- **The launch decides the path.** Faster than trim speed: it climbs, slows near the top, dips, and repeats in shrinking
  swells (the phugoid; period is about 0.45 s for each m/s of trim speed) before settling into a steady sink.
  At trim speed: a straight, slightly descending line. Slower: a sag, then a dive to regain speed.
- **Pitch follows the path,** with the nose a few degrees above it in slow flight. Speed is highest at the bottom of each swell.
- **Turning.** A bank comes first; the path then curves toward the low wing and the nose drops a little. No flat sideways slides.
- **Shape.** Narrow nose-heavy darts are fast and straight. Broad light wings are slow, floaty and wander. Bent-up trailing
  edges raise the nose; a bent wingtip turns it.
- **Wobble.** Small roll and yaw oscillations of a few degrees at 1 to 3 Hz, damping out, read as real air.
- **Room to fly.** A settled glide needs height and time: at least one full swell (about 0.45 s per m/s of trim speed) and
  a release 1 to 2 m above whatever it will land on. Launched from a surface it lands within about a second. Stage the release
  from a hand, a ledge or a window, or let the shot end during the climb on purpose.
- **Landing.** The nose touches first, the tail drops, and it slides a short distance with almost no bounce.

`glide(p0, v0, t, mass_g, wing_area_cm2, cl, cd)` returns position, velocity and pitch for all of this from the release state.

## 6. Falling and landing

- Dense objects: `ballistic`. Spacing grows every frame, then bounce heights fall by the restitution each time.
- Flat light sheets: `flutter_fall`. A side-to-side sway with the sheet tilted most while crossing the middle, sinking near
  terminal velocity. Tumbling end over end happens for narrow strips and card.
- Crumbs and droplets: ballistic with a little drag, landing on the surface with size-dependent bounce (small ones stop dead).
- On landing, anything with layers or loose parts keeps moving for a few frames after the body stops.

## 7. Liquids and soft solids

- Thick liquids neck into strands that thin in the middle and break at different lengths, leaving a drop on each end.
- The surface of a container heaves when something enters or leaves, then levels; thick liquids level slowly.
- Coatings run toward the lowest point and gather into a drip before falling.
- Soft solids wobble at one frequency; larger pieces wobble more slowly. Use `spring` with low damping.

## 8. Scale and slowing

- A scene built at 1:N reads as a miniature unless falling and swinging are slowed by about the square root of N
  (`miniature_slowdown`).
- If real speed is too fast to follow, slow the whole shot uniformly and list it as a departure. Slowing only gravity,
  or only the subject, makes weight read wrong.

## 9. Checks

| Check | How |
|---|---|
| Rigid things keep their dimensions | Edge lengths of each facet or sprite constant on every frame |
| Light things do not fall on a clean arc | Vertical speed levels off near `terminal_velocity` |
| Nothing gains speed after release | Speed after the release frame only changes by gravity and air |
| A glide breathes | Height and speed trade against each other; neither is constant |
| Folds give | The angle after landing differs from the target unless pressed |
| Mass shows | Heavier objects have longer lead-in and smaller overshoot than lighter ones in the same piece |
