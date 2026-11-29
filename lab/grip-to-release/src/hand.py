"""Skinned hand from the WebXR generic-hand asset (W3C Software Licence). Built for this job."""
import json, struct, numpy as np, os
EXT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ext")
FING = ["thumb", "index-finger", "middle-finger", "ring-finger", "pinky-finger"]
def _acc(j, bin_, i):
    a = j["accessors"][i]; bv = j["bufferViews"][a["bufferView"]]
    n = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}[a["type"]]
    dt = {5126: "<f4", 5121: "u1", 5123: "<u2", 5125: "<u4"}[a["componentType"]]
    off = bv.get("byteOffset", 0) + a.get("byteOffset", 0)
    stride = bv.get("byteStride")
    if stride and stride != n * np.dtype(dt).itemsize:
        raw = np.frombuffer(bin_, "u1", stride * a["count"], off).reshape(a["count"], stride)[:, :n * np.dtype(dt).itemsize]
        return np.frombuffer(raw.tobytes(), dt).reshape(a["count"], n)
    return np.frombuffer(bin_, dt, a["count"] * n, off).reshape(a["count"], n)
def rot(axis, ang):
    a = np.asarray(axis, float); a = a / (np.linalg.norm(a) + 1e-12); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + np.sin(ang) * K + (1 - np.cos(ang)) * K @ K
class Hand:
    def __init__(self, side):
        b = open(os.path.join(EXT, side + ".glb"), "rb").read(); l = struct.unpack("<I", b[12:16])[0]
        j = json.loads(b[20:20 + l]); bin_ = b[20 + l + 8:]
        pr = j["meshes"][0]["primitives"][0]; at = pr["attributes"]
        V = _acc(j, bin_, at["POSITION"]).astype(float); self.F = _acc(j, bin_, pr["indices"]).reshape(-1, 3).astype(int)
        JI = _acc(j, bin_, at["JOINTS_0"]).astype(int); JW = _acc(j, bin_, at["WEIGHTS_0"]).astype(float)
        sk = j["skins"][0]; ibm = _acc(j, bin_, sk["inverseBindMatrices"]).reshape(-1, 4, 4).transpose(0, 2, 1).astype(float)
        names = [j["nodes"][n]["name"] for n in sk["joints"]]; self.names = names
        # mesh node may carry a transform; bind-space verts -> world rest = sum w * inv(ibm)*ibm*v = v (in mesh space)
        JP = np.array([np.linalg.inv(m)[:3, 3] for m in ibm])
        W = np.zeros((len(V), len(names)));
        for k in range(4): np.add.at(W, (np.arange(len(V)), JI[:, k]), JW[:, k])
        W /= W.sum(1, keepdims=True)
        ix = names.index
        f = JP[ix("middle-finger-phalanx-proximal")] - JP[ix("wrist")]; f /= np.linalg.norm(f)
        s = JP[ix("index-finger-metacarpal")] - JP[ix("pinky-finger-metacarpal")]; s -= f * (s @ f); s /= np.linalg.norm(s)
        up = np.cross(f, s) if side == "right" else np.cross(s, f)
        z = -f; x = np.cross(up, z); B = np.stack([x, up, z])            # rows: canonical axes
        o = JP[ix("wrist")]
        self.nv = len(V); self.JP = (JP - o) @ B.T * 100.0; self.side = side
        self.V = np.concatenate([(V - o) @ B.T * 100.0, self.JP]); self.Wv = W; W = self.W = np.concatenate([W, np.eye(len(names))])
        self.thumb_tri = None
        dom = self.Wv.argmax(1); th = np.array([n.startswith("thumb") for n in names])[dom]
        self.thumb_face = th[self.F].all(1)
    def pose(self, curl=(0, 0, 0, 0, 0), spread=0.0, thumb_in=0.0):
        """curl per finger 0..1 (1 = fist). Returns vertices (cm) in the hand frame: wrist at 0, fingers toward -Z, back of hand +Y."""
        n = len(self.names); R = [np.eye(3)] * n; T = [np.zeros(3)] * n; ix = self.names.index; up = np.array([0, 1.0, 0])
        for fi, fn in enumerate(FING):
            chain = [fn + s for s in (["-metacarpal", "-phalanx-proximal", "-phalanx-distal", "-tip"] if fn == "thumb" else
                     ["-metacarpal", "-phalanx-proximal", "-phalanx-intermediate", "-phalanx-distal", "-tip"])]
            ids = [ix(c) for c in chain]; d = self.JP[ids[-1]] - self.JP[ids[1]]; d /= np.linalg.norm(d)
            if fn == "thumb":
                tgt = self.JP[ix("index-finger-phalanx-proximal")] - self.JP[ids[-1]] - 2.0 * up; tgt -= d * (tgt @ d); tgt /= np.linalg.norm(tgt)
                ax = np.cross(d, tgt); amp = [0.9 * thumb_in + 0.25 * curl[0], 0.7 * curl[0], 0.9 * curl[0]]; start = 0
            else:
                ax = np.cross(up, d); amp = [1.4 * curl[fi], 1.7 * curl[fi], 1.1 * curl[fi]]; start = 1
            Rc, Tc = np.eye(3), np.zeros(3)
            if fn != "thumb" and spread:                                   # fan about the knuckle, around the up axis
                sg = (fi - 2.2) * spread * (1 if self.side == "right" else -1); Rs = rot(up, -sg * 0.22); p = self.JP[ids[1]]
                Rc, Tc = Rs, p - Rs @ p
            for k, jid in enumerate(ids):
                kk = k - start
                if 0 <= kk < 3 and amp[kk]:
                    Rl = rot(ax, amp[kk]); p = self.JP[jid]; Rc, Tc = Rc @ Rl, Rc @ (p - Rl @ p) + Tc
                if k >= start: R[jid], T[jid] = Rc, Tc
        out = np.zeros_like(self.V)
        for jid in range(n):
            w = self.W[:, jid:jid + 1]
            if w.any(): out += w * (self.V @ R[jid].T + T[jid])
        return out[:self.nv], out[self.nv:]
def place(V, pos, yaw=0.0, pitch=0.0, roll=0.0):
    """Hand-frame vertices into the scene. yaw about Y (0 = fingers toward -Z), pitch lifts the fingers, roll about the forearm."""
    M = rot([0, 1, 0], yaw) @ rot([1, 0, 0], pitch) @ rot([0, 0, 1], roll)
    return V @ M.T + np.asarray(pos, float)
