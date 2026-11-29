"""Grip-to-release lab: three takes of one throw, same camera and artwork. Frame-pure: frame(take, i) depends only on its arguments."""
import sys, os, math, functools, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "skill", "motion-design", "scripts"))
import motion_tools as mt
from hand import Hand
from rast import View, render, tube
FPS, N, SIZE = 24, 120, (800, 450)
H = Hand("right"); IX = H.names.index
VIEW = lambda size: View(size, 108.0, (3.0, 1.0))
E = mt.EASE
def seg(f, a, b, ease=E["in_out"]):
    u = min(1.0, max(0.0, (f - a) / (b - a))); return ease(u)
def lerp(a, b, u): return np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * u
# ---------------- dart: local frame, grip point at the origin, nose toward +X, keel in the z = 0 plane
GRIP = np.array([2.0, -1.5, 0.0])
def dart_mesh(pos, pitch_deg):
    V = np.array([[-14, 0, 0], [14, 0, 0], [-14, -2.8, 0], [-14, 1.3, 5.6], [-14, 1.3, -5.6]], float) - GRIP
    p = math.radians(pitch_deg); R = np.array([[math.cos(p), -math.sin(p), 0], [math.sin(p), math.cos(p), 0], [0, 0, 1]])
    return V @ R.T + np.asarray(pos, float), np.array([[0, 1, 2], [0, 3, 1], [0, 1, 4]])
# ---------------- hand: fingers along angle phi in the X-Y plane, back of the hand toward the camera
def hand_world(phi, curl, spread, thumb_in, G, tips=("index-finger-tip", "middle-finger-tip"), off=(0, 0, 0.9)):
    V, J = H.pose(curl, spread, thumb_in); p = math.radians(phi)
    R = np.stack([[math.sin(p), -math.cos(p), 0], [0, 0, 1.0], [-math.cos(p), -math.sin(p), 0]], 1)
    tip = np.mean([J[IX(t)] for t in tips], 0); t = np.asarray(G, float) - R @ tip + np.asarray(off, float)
    return V @ R.T + t, J @ R.T + t
# ---------------- the three takes: state(take, f) -> dict
RELEASE = {"A": 54, "B": 51, "C": 53}            # last frame the dart is still held
FIST = (0.75, 0.92, 0.92, 0.92, 0.92)
def hand_state(take, f):
    """Grip point of the hand, hand angle, forearm angle, finger pose. f may be fractional (used for velocities)."""
    hx, hy, rot_ = mt.moving_hold(f, FPS, amp=0.25, period=3.4, seed=1); live = np.array([hx, hy, 0.0])
    if take in "AB":                               # the film's throw: a rigid arm that slides, eases to a dead stop
        G0, Gw, Ge = np.array([-14.0, 0, 0]), np.array([-26.0, 0, 0]), np.array([34.0, 10.6, 0])
        G = lerp(G0, Gw, seg(f, 30, 46)); G = lerp(G, Ge, seg(f, 48, 54)) if f > 48 else G
        if f > 78: G = lerp(G, [22.0, 4.0, 0], seg(f, 78, 104))
        return dict(G=G + live * (f < 30), phi=62.0, alpha=62.0, curl=FIST, spread=0.0, thumb=0.45, fist=True)
    # take C: wrist cocks, the arm swings through an arc, the fingers open across the release, the hand follows through
    K = [(-14, 0), (-33, -6), (2, 5.5), (27, 3.5), (19, -3)]                       # ready, wound up, release zone, follow-through, settle
    def path(u):                                    # Catmull-Rom through wound-up .. follow-through, u in 0..1
        P0, P1, P2, P3 = [np.array(k, float) for k in (K[0], K[1], K[2], K[3])]; Q = [P1, P2, P3]; t = u * 2; i = min(1, int(t)); t -= i
        a = [P0, P1, P2, P3, np.array(K[4], float)]; p0, p1, p2, p3 = a[i], a[i + 1], a[i + 2], a[i + 3]
        return 0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3)
    if f <= 46: g = lerp(K[0], K[1], seg(f, 30, 46)); phi = 62 + 14 * seg(f, 32, 46); alpha = 62 + 20 * seg(f, 30, 46)
    elif f <= 48: g = np.array(K[1], float) + [-0.6 * (f - 46) / 2, -0.3 * (f - 46) / 2]; phi = 76 + 2 * (f - 46) / 2; alpha = 82.0
    elif f <= 60:
        tau = (f - 48) / 12.0; u = _drive(tau); g = path(u); phi = 78 - 34 * mt.EASE["in_out"](min(1, tau / 0.62)); alpha = 82 - 44 * mt.EASE["in_out"](tau)
    else:
        w = mt.spring((f - 60) / FPS, 1.5, 0.55); g = lerp(K[3], K[4], seg(f, 60, 92)); phi = 44 + 9 * seg(f, 60, 96) + 2.5 * (1 - w); alpha = 38 + 12 * seg(f, 60, 96)
    r = RELEASE["C"]; o1 = seg(f, r - 1, r + 3, E["out"]); o2 = seg(f, r + 1, r + 6, E["out"]); relax = seg(f, 66, 100)
    curl = (0.30 * (1 - o1) + 0.12 * relax, 0.36 * (1 - o1) + 0.16 * relax, 0.40 * (1 - o1) + 0.2 * relax, 0.72 * (1 - o2) + 0.26 * relax, 0.82 * (1 - o2) + 0.3 * relax)
    return dict(G=np.array([g[0], g[1], 0.0]) + live * (f < 30), phi=phi, alpha=alpha, curl=curl, spread=0.08 + 0.3 * o1 - 0.12 * relax, thumb=0.62 * (1 - o1) + 0.15 * relax, fist=False)
@functools.lru_cache(None)
def _drive_table():
    t = np.linspace(0, 1, 2001); v = t ** 2 * (1 - t) ** 2.4; c = np.cumsum(v); return t, c / c[-1]
def _drive(tau): t, c = _drive_table(); return float(np.interp(tau, t, c))
def held_dart(take, f):
    s = hand_state(take, f)
    if s["fist"]: return s["G"] + np.array([1.0, 4.9, 0.0]), 8.0          # sits on top of the fist, as it did in the film
    return s["G"].copy(), 8.0 + (s["phi"] - 62.0) * 0.55                    # pinched: turns with the fingers
@functools.lru_cache(None)
def release_state(take):
    r = RELEASE[take]; p1, a1 = held_dart(take, r); p0, _ = held_dart(take, r - 1)
    v = (p1 - p0) * FPS
    if take == "A": v = np.array([430.0 * math.cos(math.radians(10)), 430.0 * math.sin(math.radians(10)), 0])   # launched at a speed the stopped hand never had
    return p1, v, a1
def dart_state(take, f):
    r = RELEASE[take]
    if f <= r: p, a = held_dart(take, f); return p, a, True
    p0, v0, a0 = release_state(take); t = (f - r) / FPS
    (x, y), (vx, vy), pitch = mt.glide((float(p0[0]), float(p0[1])), (float(v0[0]), float(v0[1])), t, mass_g=5.0, wing_area_cm2=150.0, cl=0.4, cd=0.1)
    u = min(1.0, (f - r) / 3.0); return np.array([x, y, 0.0]), a0 + (pitch + 3.0 - a0) * u, False
def frame(take, i, size=SIZE, ss=2):
    big = (size[0] * ss, size[1] * ss); view = VIEW(big); s = hand_state(take, i)
    Vh, Jh = hand_world(s["phi"], s["curl"], s["spread"], s["thumb"], s["G"]) if not s["fist"] else hand_world(s["phi"], s["curl"], s["spread"], s["thumb"], s["G"], tips=("index-finger-phalanx-proximal",), off=(0, 0, 0))
    W = Jh[IX("wrist")]; a = math.radians(s["alpha"]); d = np.array([math.cos(a), math.sin(a), 0.0])
    arm = tube(W + d * 1.5, W - d * 60, 3.3, 5.6); cuff = tube(W + d * 0.2, W - d * 3.2, 3.9, 4.1)
    p, pitch, held = dart_state(take, i); Vd, Fd = dart_mesh(p, pitch)
    img = render(view, [(arm[0], arm[1], 128, None, 3), (cuff[0], cuff[1], 108, None, 4), (Vh, H.F, 214, None, 1), (Vd, Fd, 250, 226, 2)])
    return img.resize(size, 1)
def metrics(take):
    """Scene-data facts for the page: release frame, first free frame, hand and dart speed around release, grip gap."""
    out = {"release": RELEASE[take], "free": RELEASE[take] + 1, "hand_speed": [], "dart_speed": []}
    for f in range(N):
        g0, g1 = hand_state(take, f - 1)["G"], hand_state(take, f)["G"]; d0, d1 = dart_state(take, f - 1)[0], dart_state(take, f)[0]
        out["hand_speed"].append(round(float(np.linalg.norm(g1 - g0)) * FPS)); out["dart_speed"].append(round(float(np.linalg.norm(d1 - d0)) * FPS))
    return out
if __name__ == "__main__":
    from PIL import Image
    fs = [28, 46, 50, 52, 53, 54, 55, 56, 58, 62, 70, 100]; sheet = Image.new("RGB", (800 * 6, 450 * 6))
    for r, take in enumerate("ABC"):
        m = metrics(take); print(take, "release", m["release"], "hand", m["hand_speed"][44:62], "dart", m["dart_speed"][50:60])
        for c, f in enumerate(fs): sheet.paste(frame(take, f, ss=1), ((c % 6) * 800, (r * 2 + c // 6) * 450))
    sheet.resize((2400, 1350)).save("sheet.jpg", quality=85)
