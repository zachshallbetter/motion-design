"""Helpers from the motion-design skill (v2.8): camera, easing, timeline, physics, and tools for inspecting motion from still frames."""
import numpy as np
from PIL import Image

class Camera:
    """Floor-aware camera. sin_pitch = height/width of a circle lying on the floor in the reference image."""
    def __init__(self, origin_xy, sin_pitch, dist=2600.0):
        self.ox, self.oy = origin_xy            # screen position of the world origin (on the floor)
        self.sp, self.cp, self.d = sin_pitch, (1 - sin_pitch ** 2) ** 0.5, dist
    def project(self, X, Y, Z):                 # X right, Y up, Z toward the camera
        k = self.d / (self.d - Z)               # size from distance
        return self.ox + X * k, self.oy - k * (Y * self.cp - Z * self.sp), k


def bezier(x1, y1, x2, y2):
    """CSS-style cubic-bezier easing. Returns f(t) for t in 0..1."""
    def f(t):
        t = min(1.0, max(0.0, t)); lo, hi = 0.0, 1.0
        for _ in range(26):
            u = (lo + hi) / 2
            if 3 * (1 - u) ** 2 * u * x1 + 3 * (1 - u) * u * u * x2 + u ** 3 < t: lo = u
            else: hi = u
        u = (lo + hi) / 2
        return 3 * (1 - u) ** 2 * u * y1 + 3 * (1 - u) * u * u * y2 + u ** 3
    return f

EASE = {"in_out": bezier(.42, 0, .58, 1), "out": bezier(0, 0, .2, 1), "in": bezier(.4, 0, 1, 1),
        "overshoot": bezier(.34, 1.56, .64, 1), "anticipate": bezier(.36, 0, .66, -.56)}

def spring(t, freq=3.0, damping=0.35):
    """0 -> 1 with a decaying overshoot. t in seconds since the move ended."""
    import math
    w = 2 * math.pi * freq
    return 1 - math.exp(-damping * w * t) * math.cos(w * math.sqrt(max(1e-6, 1 - damping ** 2)) * t)

class Timeline:
    """Named events in seconds. add('fold', 0.5, 1.2); add('press', dur=0.3, after='fold', offset=-0.1) overlaps by 0.1 s."""
    def __init__(self, fps=30): self.fps, self.ev = fps, {}
    def add(self, name, start=0.0, dur=1.0, after=None, offset=0.0):
        if after is not None: start = self.ev[after][0] + self.ev[after][1] + offset
        self.ev[name] = (start, dur); return self
    def p(self, name, frame, ease=None):          # progress 0..1 of an event at a frame
        a, d = self.ev[name]; t = min(1.0, max(0.0, (frame / self.fps - a) / d))
        return ease(t) if ease else t
    def active(self, name, frame): a, d = self.ev[name]; return a <= frame / self.fps < a + d
    def since(self, name, frame): a, d = self.ev[name]; return frame / self.fps - (a + d)   # seconds since it ended
    def end(self): return max(a + d for a, d in self.ev.values())

def ballistic(p0, v0, t, g=981.0, floor=0.0, bounce=0.0, friction=0.6):
    """Position (x, y, z) at time t for something launched at p0 with velocity v0 (cm, cm/s, Y up). Returns (pos, at_rest)."""
    x, y, z = p0; vx, vy, vz = v0
    for _ in range(12):
        disc = vy * vy + 2 * g * max(y - floor, 0.0); tl = (vy + disc ** 0.5) / g
        if t < tl: return (x + vx * t, y + vy * t - 0.5 * g * t * t, z + vz * t), False
        x, z, t, y = x + vx * tl, z + vz * tl, t - tl, floor
        vy = bounce * disc ** 0.5; vx *= friction; vz *= friction
        if vy < 8.0: break
    return (x, floor, z), True


def strip(frames, path, height=640):            # consecutive frames side by side, large enough to read
    fs = [f.resize((int(f.width * height / f.height), height)) for f in frames]
    out = Image.new("RGB", (sum(f.width for f in fs), height), "white"); x = 0
    for f in fs: out.paste(f, (x, 0)); x += f.width
    out.save(path, quality=88)

def onion(frames, path):                        # darkest-pixel overlay; only meaningful with a still camera
    a = np.stack([np.asarray(f.convert("RGB")) for f in frames]).min(0)
    Image.fromarray(a).save(path, quality=88)

def frame_faults(prev, cur, background=255, edge=3):
    """Returns a list of problems for one rendered frame (RGB PIL images)."""
    c = np.asarray(cur.convert("L")).astype(int); faults = []
    if c.std() < 2: faults.append("blank")
    if prev is not None and np.abs(c - np.asarray(prev.convert("L")).astype(int)).mean() < 0.02: faults.append("frozen")
    fg = np.abs(c - background) > 12
    if fg[:edge].any() or fg[:, :edge].any() or fg[:, -edge:].any(): faults.append("subject touches top or side edge")
    return faults

def sprite_audit(path):
    """Transparency and margin report for one supplied image."""
    im = Image.open(path).convert("RGBA"); a = np.asarray(im)[..., 3]; bb = im.getbbox()
    return {"size": im.size, "has_alpha": bool((a < 250).any()), "bbox": bb,
            "margin_px": None if bb is None else (bb[0], bb[1], im.width - bb[2], im.height - bb[3])}


# ---------------- classic animation devices ----------------
def stagger(n, each=0.06, start=0.0):
    """Start times for n items that follow one another: the offset between items is what makes a group feel alive."""
    return [start + i * each for i in range(n)]

def on_twos(frame, step=2):
    """Hold each pose for `step` frames (2 = 'on twos'). Use for a hand-made, snappy texture; keep camera moves on ones."""
    return frame - frame % step

def hitstop(frame, impact, hold=3):
    """Time remap that freezes for `hold` frames at an impact, then carries on. Feed the result to your frame function."""
    return frame if frame < impact else impact if frame < impact + hold else frame - hold

def squash(amount):
    """Scale factors (sx, sy) that keep area constant. amount > 0 squashes (wider, shorter); amount < 0 stretches."""
    s = 1.0 + amount
    return s, 1.0 / s

def motion_blur(frame_at, i, samples=8, shutter=0.5):
    """frame_at(t) -> PIL image for a fractional frame time t. Averages sub-frames across `shutter` of a frame
    (0.5 is the film-standard 180 degree shutter). Use on fast moves only; it costs `samples` renders per frame."""
    acc = None
    for k in range(samples):
        a = np.asarray(frame_at(i + shutter * ((k + 0.5) / samples - 0.5)).convert("RGB"), dtype=np.float32)
        acc = a if acc is None else acc + a
    return Image.fromarray((acc / samples).astype(np.uint8))

def smear(sprite, vx, vy, strength=1.0):
    """One-frame smear: stretches an RGBA sprite along its screen velocity (pixels per frame). For the one or two fastest frames of a move."""
    import math
    speed = math.hypot(vx, vy)
    if speed < 1: return sprite
    ang = math.degrees(math.atan2(-vy, vx))
    r = sprite.rotate(-ang, expand=True, resample=Image.BICUBIC)
    r = r.resize((max(1, int(r.width + strength * speed)), r.height), Image.BICUBIC)
    return r.rotate(ang, expand=True, resample=Image.BICUBIC)

def multiples(sprite_at, i, count=3, spacing=1.0, falloff=0.5):
    """Trailing ghost copies ('multiples' or 'doubles'). sprite_at(t) -> (RGBA sprite, (cx, cy)). Returns a list of
    (sprite, centre) oldest first, with fading opacity, to paste before the current one."""
    out = []
    for k in range(count, 0, -1):
        sp, c = sprite_at(i - k * spacing); sp = sp.copy()
        sp.putalpha(sp.getchannel("A").point(lambda v, o=falloff ** k: int(v * o))); out.append((sp, c))
    return out


# ---------------- a camera that can be placed, aimed, tilted and moved ----------------
class LookAtCamera:
    """Perspective camera for shots that tilt, follow or cut between views. Scene units (cm), X right, Y up, Z toward the default viewer.
    cam = LookAtCamera((1080, 1920), pos=(0, 60, 120), target=(0, 5, 0), fov=35);  x, y, k = cam.project(X, Y, Z)
    k is pixels per scene unit at that depth, so draw sizes come from distance."""
    def __init__(self, size, pos, target, fov=35.0, roll=0.0):
        self.w, self.h = size; self.fov, self.roll = fov, roll; self.set(pos, target)
    def set(self, pos, target, fov=None, roll=None):
        import math
        if fov is not None: self.fov = fov
        if roll is not None: self.roll = roll
        self.pos, self.target = np.array(pos, float), np.array(target, float)
        f = self.target - self.pos; f = f / np.linalg.norm(f); r = np.cross(f, [0.0, 1.0, 0.0])
        r = np.array([1.0, 0.0, 0.0]) if np.linalg.norm(r) < 1e-6 else r / np.linalg.norm(r); u = np.cross(r, f)
        c, s = math.cos(math.radians(self.roll)), math.sin(math.radians(self.roll))
        self.f, self.r, self.u = f, r * c + u * s, u * c - r * s
        self.focal = 0.5 * self.h / math.tan(math.radians(self.fov) / 2); return self
    def project(self, X, Y, Z):
        d = np.array([X, Y, Z], float) - self.pos; z = float(d @ self.f)
        if z <= 1e-6: return None                                   # behind the camera
        k = self.focal / z
        return self.w / 2 + float(d @ self.r) * k, self.h / 2 - float(d @ self.u) * k, k
    def depth(self, X, Y, Z): return float((np.array([X, Y, Z], float) - self.pos) @ self.f)   # sort back to front by this, largest first
    def frame_box(self, points):
        """Screen bounding box of scene points as fractions of the frame: (x0, y0, x1, y1). Use for safe-area and subject-size tests."""
        p = [self.project(*q) for q in points]; p = [q for q in p if q]
        xs, ys = [q[0] / self.w for q in p], [q[1] / self.h for q in p]
        return min(xs), min(ys), max(xs), max(ys)

def shot_at(shots, t, ease=None, follow=None, lag=0.0, follow_prev=None):
    """Camera state at time t from keyed shots: shots = [(time_s, {"pos": (..), "target": (..), "fov": 35, "cut": False}), ...].
    Moves between keys are eased (never linear); a key with "cut": True is jumped to. `follow` (a scene point) replaces the
    target; with lag 0..1 the target trails toward it from follow_prev, so the camera does not lock rigidly to the subject."""
    ease = ease or EASE["in_out"]; shots = sorted(shots, key=lambda s: s[0])
    if t <= shots[0][0]: a = b = shots[0]; u = 0.0
    elif t >= shots[-1][0]: a = b = shots[-1]; u = 0.0
    else:
        i = max(k for k in range(len(shots)) if shots[k][0] <= t); a, b = shots[i], shots[i + 1]
        u = 0.0 if b[1].get("cut") else ease((t - a[0]) / (b[0] - a[0]))
    mix = lambda key, d=None: tuple(np.atleast_1d(np.array(a[1].get(key, d), float)) * (1 - u) + np.atleast_1d(np.array(b[1].get(key, d), float)) * u)
    pos, target, fov = mix("pos"), mix("target"), float(mix("fov", (35.0,))[0])
    if follow is not None:
        target = tuple(np.array(follow, float)) if follow_prev is None else tuple(np.array(follow_prev, float) * lag + np.array(follow, float) * (1 - lag))
    return {"pos": pos, "target": target, "fov": fov}

def crop_check(frame, centre, size=(400, 400), background=255):
    """Close crop around a contact point, with a test that the subject is actually in it. A crop of empty background proves nothing."""
    x, y = centre; w, h = size; box = (int(x - w / 2), int(y - h / 2), int(x + w / 2), int(y + h / 2)); c = frame.crop(box)
    share = float((np.abs(np.asarray(c.convert("L")).astype(int) - background) > 12).mean())
    return c, {"box": box, "foreground_share": round(share, 3), "ok": 0.03 < share < 0.97}


# ---------------- from the owner's Motion Design Taxonomy ----------------
EASE["linear"] = lambda t: min(1.0, max(0.0, t))            # loaders, scrolling, mechanical drift only
EASE["standard"] = bezier(.4, 0, .2, 1)                     # between two on-screen states

def frames_per_beat(fps, bpm):
    """fps x 60 / BPM. 24 fps at 120 BPM is 12 frames per beat; land hits on beats or exact subdivisions."""
    return fps * 60.0 / bpm

def surprise_lead(fps):
    """Frames to show a cause before its impact so it lands as a surprise: about a fifth of a second (Avery's rule)."""
    return max(2, round(0.2 * fps))

def miniature_slowdown(scale):
    """Time stretch for falling or swinging things in a scene built at 1:scale so it reads full size: sqrt(scale). 1:12 -> about 3.5x."""
    return scale ** 0.5

def parallax_shift(camera_move, depth, focus_depth=1.0):
    """Screen shift of a layer for a sideways camera move: inversely related to its distance. Nearer layers move more; breaking that order reads as a mistake."""
    return camera_move * focus_depth / max(depth, 1e-6)

def silhouette(frame, path=None, background=255, size=(135, 240), subject="any", threshold=14):
    """Thumbnail of the frame with the subject as solid black: the pose and the subject must read at this size.
    subject="lighter" or "darker" keeps only pixels on that side of the background, which drops a soft shadow on a
    dark ground (or a glow on a light one). Returns (image, share_of_frame)."""
    g = np.asarray(frame.convert("L").resize(size)).astype(int) - background
    fg = g > threshold if subject == "lighter" else (g < -threshold if subject == "darker" else np.abs(g) > threshold)
    im = Image.fromarray(np.where(fg, 0, 255).astype(np.uint8))
    if path: im.save(path)
    return im, round(float(fg.mean()), 3)

class Markers:
    """A master timeline of named beats. Hang every event off a marker, not an absolute time, so moving one marker
    retimes everything after it.  m = Markers(fps=30); m.beat('setup', 0.0); m.beat('action', 1.2); m.beat('reaction', after='action', gap=0.8)
    m.t('action') -> seconds;  m.f('action') -> frame;  m.move('action', +0.3) shifts it and every beat defined relative to it."""
    def __init__(self, fps=30): self.fps, self.b = fps, {}
    def beat(self, name, t=None, after=None, gap=0.0): self.b[name] = (t, after, gap); return self
    def t(self, name):
        t, after, gap = self.b[name]
        return t if after is None else self.t(after) + gap
    def f(self, name): return int(round(self.t(name) * self.fps))
    def move(self, name, dt):
        t, after, gap = self.b[name]; self.b[name] = (t + dt, None, 0.0) if after is None else (t, after, gap + dt); return self
    def p(self, start, end, frame, ease=None):
        a, b = self.t(start), self.t(end); u = min(1.0, max(0.0, (frame / self.fps - a) / max(b - a, 1e-9)))
        return ease(u) if ease else u
    def ev(self, marker, offset=0.0, dur=1.0):
        """An event hung off a marker: e = m.ev('action', offset=-0.1, dur=0.6);  e(frame, ease) -> progress 0..1."""
        def prog(frame, ease=None):
            u = min(1.0, max(0.0, (frame / self.fps - (self.t(marker) + offset)) / max(dur, 1e-9)))
            return ease(u) if ease else u
        return prog


# ---------------- v2.5: material response, flight, holds, strobing, simple 3D facets ----------------
# Starting points, not measurements. areal = g per m2 for sheets, density = g per cm3 for solids.
# stiff 0..1 (how much it resists bending), bounce = restitution, settle = damping ratio of its wobble,
# springback = degrees a fold or bend reopens when released, air = how strongly air acts on it (0 none, 1 dominated).
MATERIALS = {
    "tissue":      dict(areal=20,   stiff=.02, bounce=.00, settle=.9,  springback=40, air=1.0),
    "paper":       dict(areal=80,   stiff=.15, bounce=.05, settle=.6,  springback=20, air=.85),
    "card":        dict(areal=300,  stiff=.45, bounce=.15, settle=.5,  springback=35, air=.5),
    "foil":        dict(areal=45,   stiff=.10, bounce=.02, settle=.8,  springback=3,  air=.8),
    "cloth":       dict(areal=150,  stiff=.02, bounce=.00, settle=.95, springback=0,  air=.7),
    "leaf":        dict(areal=100,  stiff=.20, bounce=.03, settle=.7,  springback=10, air=.9),
    "rubber":      dict(density=1.1, stiff=.20, bounce=.80, settle=.15, springback=90, air=.05),
    "wood":        dict(density=0.6, stiff=.90, bounce=.40, settle=.4,  springback=0,  air=.05),
    "metal":       dict(density=7.8, stiff=1.0, bounce=.55, settle=.1,  springback=0,  air=.0),
    "glass":       dict(density=2.5, stiff=1.0, bounce=.60, settle=.1,  springback=0,  air=.0),
    "plastic":     dict(density=1.0, stiff=.60, bounce=.55, settle=.3,  springback=5,  air=.1),
    "bread":       dict(density=0.3, stiff=.50, bounce=.10, settle=.7,  springback=0,  air=.1),
    "jelly":       dict(density=1.0, stiff=.05, bounce=.30, settle=.12, springback=90, air=.0),
    "thick liquid": dict(density=1.1, stiff=0,  bounce=.00, settle=.9,  springback=0,  air=.0),
    "thin liquid": dict(density=1.0, stiff=0,   bounce=.05, settle=.4,  springback=0,  air=.0),
}

def sheet_mass(areal_gsm, w_cm, h_cm):
    """Mass in grams of a sheet. A4 at 80 gsm is about 5 g."""
    return areal_gsm * w_cm * h_cm / 1e4

def terminal_velocity(mass_g, area_cm2, cd=1.2, rho=1.225):
    """Fall speed in cm/s once drag balances weight. A flat A4 sheet face-down: about 100 cm/s; a steel ball: far beyond the frame.
    If this is below a few metres per second, the thing must not fall on a plain gravity arc."""
    return 100 * (2 * (mass_g / 1000) * 9.81 / (rho * cd * area_cm2 / 1e4)) ** 0.5

def glide_speed(mass_g, wing_area_cm2, cl=0.4, rho=1.225):
    """Trim airspeed in cm/s where lift equals weight. A 5 g paper dart with 150 cm2 of wing: about 365 cm/s."""
    return 100 * (2 * (mass_g / 1000) * 9.81 / (rho * (wing_area_cm2 / 1e4) * cl)) ** 0.5

_GLIDE = {}
def glide(p0, v0, t, mass_g=5.0, wing_area_cm2=150.0, cl=0.4, cd=0.1, floor=None, dt=1 / 240, rho=1.225):
    """Flight of a light winged thing in the X-Y plane: gravity, lift across the motion, drag against it. p0 (x, y) in cm,
    v0 (vx, vy) in cm/s. Returns (x, y), (vx, vy), pitch_deg at time t; pitch follows the flight path.
    Thrown faster than glide_speed() it climbs, slows, dips and settles (the phugoid, period about 0.45 s per m/s of trim
    speed); thrown slower it sinks and noses down. cl/cd is the glide ratio once settled (4 here). Deterministic and cached."""
    import math
    key = (tuple(p0), tuple(v0), mass_g, wing_area_cm2, cl, cd, floor, dt)
    path = _GLIDE.setdefault(key, [(p0[0] / 100, p0[1] / 100, v0[0] / 100, v0[1] / 100)])
    n = int(round(t / dt)); k = 0.5 * rho * (wing_area_cm2 / 1e4) / (mass_g / 1000)
    while len(path) <= n:
        x, y, vx, vy = path[-1]; v = math.hypot(vx, vy) + 1e-9
        ax = k * v * (-cd * vx - cl * vy); ay = -9.81 + k * v * (-cd * vy + cl * vx)
        vx, vy = vx + ax * dt, vy + ay * dt; x, y = x + vx * dt, y + vy * dt
        if floor is not None and y * 100 <= floor: y, vx, vy = floor / 100, vx * 0.6, 0.0
        path.append((x, y, vx, vy))
    x, y, vx, vy = path[n]
    return (x * 100, y * 100), (vx * 100, vy * 100), math.degrees(math.atan2(vy, vx))

def flutter_fall(p0, t, mass_g=5.0, area_cm2=620.0, sway_cm=18.0, period=0.9, seed=0):
    """A flat light sheet dropped: it sinks near terminal velocity while sliding side to side and rocking, never on a clean arc.
    Returns (x, y), tilt_deg. The sheet is fastest sideways and most tilted as it crosses the middle of each swing."""
    import math
    vt = terminal_velocity(mass_g, area_cm2); ph = 2 * math.pi * (t / period) + seed * 1.7
    y = p0[1] - vt * 0.8 * t - 0.12 * sway_cm * (1 - math.cos(2 * ph))
    return (p0[0] + sway_cm * math.sin(ph), y), 35 * math.cos(ph)

def crease(u, target_deg=180.0, springback_deg=20.0, pressed=False, t_since=0.0, freq=4.0, damping=0.5):
    """Fold angle for stiff sheet material. u is the eased 0..1 progress of the fold; after it lands (t_since seconds ago) the
    flap reopens by springback_deg with a small damped wobble unless it is pressed flat. Sharper, pressed creases hold; soft ones gape."""
    a = target_deg * u
    if u >= 0.999 and not pressed: a -= springback_deg * spring(t_since, freq, damping)
    return a

def strobe_risk(move_px, extent_px):
    """A move strobes when the subject jumps more than about half its own length along the travel in one frame with no blur.
    Returns the ratio; above 0.5 add motion blur, a smear or multiples, or slow the move."""
    return round(move_px / max(extent_px, 1e-6), 2)

def moving_hold(i, fps=30, amp=1.5, period=3.2, seed=0):
    """A hold that stays alive: a slow, tiny drift (dx, dy in px, rot in degrees) so a pause is not a dead freeze."""
    import math
    a = 2 * math.pi * i / (fps * period) + seed
    return amp * math.sin(a), amp * 0.6 * math.sin(a * 1.31 + 1.0), 0.15 * amp * math.sin(a * 0.77 + 2.0)

def draw_facets(img, cam, facets, light=(-0.4, 0.8, 0.5), ambient=0.55, outline=None, near=1.0):
    """Flat-shaded polygons in 3D, painted back to front, for folded paper, boxes, cards and other faceted subjects.
    facets = [{"pts": [(x, y, z), ...], "front": (r, g, b), "back": (r, g, b)}]. Each facet is shaded by one scene light and shows
    its back colour when it faces away from the camera, so the two sides of a sheet read. Facets with any corner closer than
    `near` to the camera are dropped, so nothing behind or against the lens fills the frame. Ordering is by facet centre: fine
    for separate convex pieces, wrong for stacked layers or surfaces that cross, which need a depth buffer written for the job."""
    from PIL import ImageDraw
    L = np.array(light, float); L /= np.linalg.norm(L); d = ImageDraw.Draw(img); order = []
    for f in facets:
        P = np.array(f["pts"], float); c = P.mean(0)
        if min(cam.depth(*q) for q in P) < near: continue
        order.append((cam.depth(*c), f, P, c))
    for _, f, P, c in sorted(order, key=lambda o: -o[0]):
        n = np.cross(P[1] - P[0], P[2] - P[0]); ln = np.linalg.norm(n)
        if ln < 1e-9: continue
        n /= ln; facing = float(n @ (cam.pos - c)) > 0; col = f["front"] if facing else f.get("back", f["front"])
        if not facing: n = -n
        sh = ambient + (1 - ambient) * max(0.0, float(n @ L)); q = [cam.project(*p) for p in P]
        if any(v is None for v in q): continue
        d.polygon([(v[0], v[1]) for v in q], fill=tuple(int(min(255, ch * sh)) for ch in col), outline=outline)
    return img

def ground_shadow_pts(points, light=(-0.4, 0.8, 0.5), floor=0.0):
    """Project scene points onto the floor along the light direction, for a shadow shaped like the subject (draw it as a
    dark polygon before the subject, softer and fainter the higher the subject is)."""
    L = np.array(light, float); out = []
    for x, y, z in points:
        s = (y - floor) / max(L[1], 1e-6); out.append((x - L[0] * s, floor, z - L[2] * s))
    return out


def subject_contrast(frame, box, pad=0.6):
    """Does the subject separate from what is behind it? box = (x0, y0, x1, y1) in pixels, from scene data (for example
    LookAtCamera.frame_box on the subject's points). Compares brightness inside the box with a ring around it.
    Returns {"diff": 0..255, "ratio": contrast ratio, "ok": bool}. Under about 30 of difference (ratio under 1.5) the subject
    is disappearing: change its value, the background's, or add an edge. Run it at each beat on the final file."""
    g = np.asarray(frame.convert("L")).astype(float); h, w = g.shape
    x0, y0, x1, y1 = [int(round(v)) for v in box]; px, py = int((x1 - x0) * pad) + 2, int((y1 - y0) * pad) + 2
    X0, Y0, X1, Y1 = max(0, x0 - px), max(0, y0 - py), min(w, x1 + px), min(h, y1 + py)
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(w, x1), min(h, y1)
    if x1 <= x0 or y1 <= y0: return {"diff": 0.0, "ratio": 1.0, "ok": False}
    inner = g[y0:y1, x0:x1]; m = np.ones((Y1 - Y0, X1 - X0), bool); m[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] = False
    ring = g[Y0:Y1, X0:X1][m]
    if ring.size == 0: return {"diff": 0.0, "ratio": 1.0, "ok": False}
    bgv = float(np.median(ring)); far = inner[np.abs(inner - bgv) >= np.percentile(np.abs(inner - bgv), 70)]
    sv = float(np.median(far)); lin = lambda v: ((v / 255 + 0.055) / 1.055) ** 2.4 if v / 255 > 0.04045 else v / 255 / 12.92
    a, b = sorted((lin(sv), lin(bgv))); ratio = (b + 0.05) / (a + 0.05)
    return {"diff": round(abs(sv - bgv), 1), "ratio": round(ratio, 2), "ok": abs(sv - bgv) >= 30 and ratio >= 1.5}


def handoff(holder_pos, object_pos, release_frame, fps, tolerance=0.2):
    """Does a released, thrown or handed-off object leave with the motion its holder gave it? holder_pos(f) and object_pos(f)
    return scene positions (any units) for a possibly fractional frame; release_frame is the last frame the object is held.
    Compares the holder's velocity on the last held frame with the object's on the first free frame.
    Returns speeds, their ratio, the angle between the two directions in degrees, and ok. A ratio far from 1 or a large angle
    means the object was launched by nothing visible: it will read as pasted on however clean the contact geometry is."""
    import math
    h0, h1 = np.asarray(holder_pos(release_frame - 1), float), np.asarray(holder_pos(release_frame), float)
    o0, o1 = np.asarray(object_pos(release_frame), float), np.asarray(object_pos(release_frame + 1), float)
    vh, vo = (h1 - h0) * fps, (o1 - o0) * fps; sh, so = float(np.linalg.norm(vh)), float(np.linalg.norm(vo))
    ratio = so / max(sh, 1e-6); ang = math.degrees(math.acos(float(np.clip(vh @ vo / max(sh * so, 1e-9), -1, 1)))) if sh > 1e-6 and so > 1e-6 else 180.0
    return {"holder_speed": round(sh, 1), "object_speed": round(so, 1), "ratio": round(ratio, 2), "angle_deg": round(ang, 1),
            "ok": abs(ratio - 1) <= tolerance and ang <= 20}

def follow_through(holder_pos, release_frame, fps, frames=6):
    """After a release the holder should keep moving and slow down, not stop dead. Returns the holder's speed on each of the
    next frames and ok when it is still above a fifth of its release speed two frames later and falling by the end."""
    sp = [float(np.linalg.norm(np.asarray(holder_pos(f), float) - np.asarray(holder_pos(f - 1), float))) * fps for f in range(release_frame, release_frame + frames + 1)]
    return {"speeds": [round(v, 1) for v in sp], "ok": sp[0] > 1e-6 and sp[2] > 0.2 * sp[0] and sp[-1] < sp[0]}

def cut_match(a, b):
    """Continuity across a cut. a and b describe the subject on the last frame out and the first frame in:
    {"pos": (x, y) as fractions of the frame, "size": fraction of frame height, "angle": degrees, "dir": (dx, dy) screen
    direction of travel, "speed": frame heights per second, "bg": mean background value 0..255}. Returns each difference and the
    properties that jump: screen direction reversed, size changing by under a shot-size step yet over a tenth, speed more than
    doubling or halving, background value jumping by more than 60. A match cut wants none of them; a deliberate contrast names which."""
    import math
    da, db = np.asarray(a["dir"], float), np.asarray(b["dir"], float); out = {}; jumps = []
    out["direction_reversed"] = bool(da @ db < 0); out["pos_shift"] = round(float(np.hypot(b["pos"][0] - a["pos"][0], b["pos"][1] - a["pos"][1])), 2)
    out["size_ratio"] = round(b["size"] / max(a["size"], 1e-6), 2); out["angle_change"] = round(abs(b["angle"] - a["angle"]), 1)
    out["speed_ratio"] = round(b["speed"] / max(a["speed"], 1e-6), 2); out["bg_change"] = round(abs(b["bg"] - a["bg"]), 1)
    if out["direction_reversed"]: jumps.append("direction")
    if 0.1 < abs(math.log(out["size_ratio"])) < 0.4: jumps.append("size (too small a change to read as a new shot size)")
    if out["speed_ratio"] > 2 or out["speed_ratio"] < 0.5: jumps.append("speed")
    if out["angle_change"] > 25: jumps.append("angle")
    if out["bg_change"] > 60: jumps.append("background value")
    out["jumps"] = jumps; return out
