"""Small depth-buffered renderer for the lab: orthographic side view, flat tone shading, ink outlines."""
import numpy as np
from PIL import Image, ImageFilter
LIGHT = np.array([-0.35, 0.75, 0.56]); LIGHT /= np.linalg.norm(LIGHT)
class View:
    def __init__(self, size, width_cm, centre): self.w, self.h = size; self.s = size[0] / width_cm; self.c = centre
    def xy(self, P): P = np.asarray(P, float); return np.stack([(P[..., 0] - self.c[0]) * self.s + self.w / 2, self.h / 2 - (P[..., 1] - self.c[1]) * self.s], -1)
def render(view, meshes, bg=(238, 232, 218)):
    """meshes: list of (V (n,3), F (m,3), base_tone 0..255, two_sided_back_tone or None, obj_id). Returns RGB image."""
    w, h = view.w, view.h; z = np.full((h, w), -1e9); tone = np.zeros((h, w), np.float32); oid = np.zeros((h, w), np.int16)
    for V, F, base, back, k in meshes:
        P = view.xy(V); Z = V[:, 2]; T = V[F]; n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); ln = np.linalg.norm(n, axis=1) + 1e-12; n /= ln[:, None]
        smooth = back is None
        if smooth:                                   # closed surfaces: per-vertex normals for clean tone bands
            vn = np.zeros_like(V); [np.add.at(vn, F[:, j], n * ln[:, None]) for j in range(3)]; vn /= np.linalg.norm(vn, axis=1)[:, None] + 1e-12
            vd = vn @ LIGHT; cen = V.mean(0)
        for fi in range(len(F)):
            a, b, c = F[fi]; x0, y0 = P[a]; x1, y1 = P[b]; x2, y2 = P[c]
            xa, xb = int(max(0, np.floor(min(x0, x1, x2)))), int(min(w - 1, np.ceil(max(x0, x1, x2))))
            ya, yb = int(max(0, np.floor(min(y0, y1, y2)))), int(min(h - 1, np.ceil(max(y0, y1, y2))))
            if xa > xb or ya > yb: continue
            den = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
            if abs(den) < 1e-9: continue
            xs = np.arange(xa, xb + 1) + 0.5; ys = (np.arange(ya, yb + 1) + 0.5)[:, None]
            l0 = ((y1 - y2) * (xs - x2) + (x2 - x1) * (ys - y2)) / den; l1 = ((y2 - y0) * (xs - x2) + (x0 - x2) * (ys - y2)) / den; l2 = 1 - l0 - l1
            m = (l0 >= -1e-4) & (l1 >= -1e-4) & (l2 >= -1e-4)
            if not m.any(): continue
            zz = l0 * Z[a] + l1 * Z[b] + l2 * Z[c]; sub = z[ya:yb + 1, xa:xb + 1]; m &= zz > sub
            if not m.any(): continue
            if smooth:
                d = np.abs(l0 * vd[a] + l1 * vd[b] + l2 * vd[c]) if False else (l0 * vd[a] + l1 * vd[b] + l2 * vd[c])
                lvl = 0.60 + 0.40 * np.where(d < 0.12, 0.0, np.where(d < 0.5, 0.55, 1.0)); val = (base * lvl)[m]
            else:
                nn = n[fi]; facing = nn[2] > 0; col = base if facing else back
                if not facing: nn = -nn
                d = max(0.0, float(nn @ LIGHT)); val = col * (0.66 + 0.34 * (0.0 if d < 0.2 else (0.55 if d < 0.55 else 1.0)))
            sub[m] = zz[m]; tone[ya:yb + 1, xa:xb + 1][m] = val; oid[ya:yb + 1, xa:xb + 1][m] = k
    img = np.empty((h, w, 3), np.float32); img[:] = bg; cov = oid > 0
    img[cov] = tone[cov][:, None] * np.array([1.0, 0.985, 0.955])
    e = np.zeros((h, w), bool)
    e[:, 1:] |= oid[:, 1:] != oid[:, :-1]; e[1:] |= oid[1:] != oid[:-1]
    zc = np.where(cov, z, 0); e[:, 1:] |= (np.abs(zc[:, 1:] - zc[:, :-1]) > 1.6) & cov[:, 1:] & cov[:, :-1]; e[1:] |= (np.abs(zc[1:] - zc[:-1]) > 1.6) & cov[1:] & cov[:-1]
    ink = Image.fromarray((e * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)); ink = np.asarray(ink).astype(np.float32) / 255
    img = img * (1 - ink[..., None] * 0.9) + np.array([46, 42, 40]) * ink[..., None] * 0.9
    return Image.fromarray(img.clip(0, 255).astype(np.uint8))
def tube(a, b, ra, rb, n=14):
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; d /= np.linalg.norm(d); u = np.cross(d, [0, 0, 1.0]); u /= np.linalg.norm(u); v = np.cross(d, u)
    ang = np.linspace(0, 2 * np.pi, n, endpoint=False); ring = np.cos(ang)[:, None] * u + np.sin(ang)[:, None] * v
    V = np.concatenate([a + ring * ra, b + ring * rb, [a], [b]]); F = []
    for i in range(n):
        j = (i + 1) % n; F += [(i, j, n + i), (j, n + j, n + i), (2 * n, j, i), (2 * n + 1, n + i, n + j)]
    return V, np.array(F)
