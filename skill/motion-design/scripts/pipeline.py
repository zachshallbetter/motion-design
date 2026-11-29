"""One-call commands for the motion-design skill: preflight, stage timer, storyboard sheet, parallel render, video checks.

Typical use, from a scene file that defines a module-level  frame(i) -> PIL.Image (RGB, any size with the right aspect):

    from pipeline import *
    preflight()                                              # what this machine can do, with real timings
    stage("start", "full pass", 10)                          # file-based timer; also: python pipeline.py start "full pass" 10
    render(frame, n=300, fps=30, size=(360, 640), path="preview.mp4")          # fast preview, all cores
    print(check_video("preview.mp4", strips={"throw": (237, 255)}))            # faults + strips to look at
    render(frame, n=300, fps=30, size=(1080, 1920), path="final.mp4", start=120, end=180)   # one segment only
    stage("stop")
"""
import os, shutil, subprocess, time, json, inspect, multiprocessing as mp
import numpy as np
from PIL import Image, ImageDraw


def preflight(test_frame=None):
    """Prints and returns what is available. Pass a frame function to time one real frame."""
    info = {"cores": workers_available(), "host_cores": os.cpu_count(), "ffmpeg": bool(shutil.which("ffmpeg")), "ffprobe": bool(shutil.which("ffprobe")),
            "gpu": bool(shutil.which("nvidia-smi")), "node": bool(shutil.which("node")), "blender": bool(shutil.which("blender"))}
    for mod in ("PIL", "numpy", "scipy", "cv2", "cairo", "skia", "moderngl"):
        try: __import__(mod); info[mod] = True
        except Exception: info[mod] = False
    if test_frame is not None:
        t = time.time(); test_frame(0); info["seconds_per_frame"] = round(time.time() - t, 3)
    for k, v in info.items(): print(f"{k:18} {v}")
    return info


class Stopwatch:
    """Stage budgets in minutes. start(name) ... stop() prints elapsed against the budget; over() says whether to stop and report."""
    def __init__(self, budgets): self.b, self.t0, self.name, self.log = dict(budgets), None, None, []
    def start(self, name): self.name, self.t0 = name, time.time(); print(f"[{name}] budget {self.b.get(name, '?')} min")
    def elapsed(self): return (time.time() - self.t0) / 60
    def over(self): return self.elapsed() > self.b.get(self.name, 1e9)
    def stop(self):
        m = self.elapsed(); self.log.append((self.name, round(m, 1), self.b.get(self.name)))
        print(f"[{self.name}] took {m:.1f} min of {self.b.get(self.name, '?')}{'  OVER BUDGET' if self.over() else ''}"); return m


def storyboard(panels, captions, path, cols=None, panel_size=None):
    """panels: PIL images (rough sketches are the point), one per beat in the brief, in the brief's aspect. Writes one captioned sheet."""
    if panel_size is None:
        pw, ph = panels[0].size; panel_size = (480, int(480 * ph / pw)) if pw >= ph else (int(480 * pw / ph), 480)
    cols = cols or (3 if panel_size[0] >= panel_size[1] else 4)
    w, h = panel_size; rows = (len(panels) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (w + 10) + 10, rows * (h + 46) + 10), (38, 38, 42)); d = ImageDraw.Draw(sheet)
    for i, (p, c) in enumerate(zip(panels, captions)):
        x, y = 10 + (i % cols) * (w + 10), 10 + (i // cols) * (h + 46)
        sheet.paste(p.convert("RGB").resize((w, h)), (x, y)); d.text((x + 4, y + h + 6), f"{i + 1}. {c}"[:44], fill=(235, 235, 235))
    sheet.save(path, quality=88); return path


def workers_available():
    """Cores this process may actually use: the smaller of the host count, the scheduler affinity and any container CPU quota."""
    n = os.cpu_count() or 1
    try: n = min(n, len(os.sched_getaffinity(0)))
    except Exception: pass
    try:
        q = open("/sys/fs/cgroup/cpu.max").read().split()
        if q[0] != "max": n = min(n, max(1, int(float(q[0]) / float(q[1]) + 0.5)))
    except Exception: pass
    return max(1, min(n, 8))


_FN, _SIZED = None, False
def _init(fn):
    global _FN, _SIZED; _FN = fn; _SIZED = "size" in inspect.signature(fn).parameters
def _one(args):
    i, size = args; im = (_FN(i, size=size) if _SIZED else _FN(i)).convert("RGB")
    if im.size != size: im = im.resize(size, Image.LANCZOS)
    return im.tobytes()

def render(frame_fn, n, fps, size, path, start=0, end=None, workers=None, crf=18):
    """Renders frames start..end of frame_fn(i) to an mp4. frame_fn must be a module-level function.
    If it is declared frame_fn(i, size=...), the output size is passed in, so preview and final share one function.
    Workers default to the cores this process may really use (workers_available), not the host count.
    Writes to a temporary name and renames on success; on any failure the temporary file is removed and ffmpeg is stopped."""
    end = n if end is None else end; w, h = size; tmp = path + ".tmp.mp4"; t = time.time()
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(fps), "-i", "-",
                           "-c:v", "libx264", "-crf", str(crf), "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    jobs = [(i, (w, h)) for i in range(start, end)]; workers = workers or workers_available(); ok = False
    try:
        if workers > 1:
            with mp.get_context("fork").Pool(workers, initializer=_init, initargs=(frame_fn,)) as pool:
                for b in pool.imap(_one, jobs, chunksize=4): ff.stdin.write(b)
        else:
            _init(frame_fn)
            for j in jobs: ff.stdin.write(_one(j))
        ff.stdin.close()
        if ff.wait() != 0: raise RuntimeError("ffmpeg failed")
        os.replace(tmp, path); ok = True
    finally:
        if not ok:
            try: ff.kill()
            except Exception: pass
            if os.path.exists(tmp): os.remove(tmp)
    dt = time.time() - t
    print(f"rendered {end - start} frames at {w}x{h} in {dt:.1f} s ({dt / max(1, end - start):.2f} s/frame) -> {path}"); return path


def probe(path):
    """Size, frame rate, frame count, codec and pixel format of a video file."""
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                          "stream=width,height,r_frame_rate,nb_read_packets,codec_name,pix_fmt", "-of", "json", path], capture_output=True, text=True).stdout
    s = json.loads(out)["streams"][0]; num, den = s["r_frame_rate"].split("/")
    return {"w": int(s["width"]), "h": int(s["height"]), "fps": float(num) / float(den), "frames": int(s.get("nb_read_packets", 0)), "codec": s["codec_name"], "pix_fmt": s["pix_fmt"]}

def _stream(path, height):
    """Yields frames one at a time as uint8 arrays (h, w, 3). Nothing but the current frame is held in memory."""
    pr = probe(path); w, h = int(round(pr["w"] * height / pr["h"] / 2) * 2), height
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    try:
        while True:
            buf = ff.stdout.read(w * h * 3)
            if len(buf) < w * h * 3: break
            yield np.frombuffer(buf, np.uint8).reshape(h, w, 3)
    finally:
        ff.stdout.close(); ff.kill(); ff.wait()

def _pick(path, frames, height):
    """Decodes only the listed frames, in one pass."""
    pr = probe(path); w, h = int(round(pr["w"] * height / pr["h"] / 2) * 2), height; want = sorted(set(int(f) for f in frames))
    sel = "+".join(f"eq(n\\,{f})" for f in want)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"select={sel},scale={w}:{h}", "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3); return {f: a[i] for i, f in enumerate(want[:len(a)])}

def file_health(path):
    """Decode-level facts only, with no visual judgement: frame count, duration, blank frames, frozen runs, cuts, and flash risk
    (seconds containing more than three large brightness swings, the common photosensitivity limit). Streams the file."""
    pr = probe(path); prev = None; blank, diffs, lum = [], [], []
    for i, f in enumerate(_stream(path, 180)):
        g = f.astype(np.int16).mean(2)
        if g.std() < 2: blank.append(i)
        if prev is not None: diffs.append(float(np.abs(g - prev).mean()))
        lum.append(float(g.mean())); prev = g
    n = len(lum); d = np.array(diffs) if diffs else np.zeros(0); med = float(np.median(d)) if len(d) else 0.0
    cuts = [i + 1 for i in range(len(d)) if d[i] > max(12.0, 8 * med)]
    frozen, s, pv = [], None, None
    for i in [k + 1 for k in range(len(d)) if d[k] < 0.02] + [None]:
        if s is None: s = pv = i
        elif i is not None and i == pv + 1: pv = i
        else:
            if s is not None and pv - s + 1 >= 6: frozen.append((s, pv))
            s = pv = i
    fps = pr["fps"]; L = np.array(lum); sw = np.abs(np.diff(L)) > 25.5; flash = []
    for sec in range(int(n / fps) + 1):
        a, b = int(sec * fps), int((sec + 1) * fps)
        if sw[a:b].sum() > 6: flash.append(sec)                     # a flash is two swings (up and back), so three flashes are six
    return {"frames": n, "fps": round(fps, 2), "seconds": round(n / fps, 2), "size": (pr["w"], pr["h"]), "blank_frames": blank,
            "frozen_runs_6plus": frozen, "cuts": cuts, "flash_risk_seconds": flash}

def check_video(path, strips=None, out_dir=None, background=None, strip_height=640, holds=(), subject="any", strip_frames=8, cuts=None, full_bleed=False):
    """File health plus, for shots with a small subject on a plain ground, the subject tests (edge contact, size, speed, strobing).
    Streams the file, so long or large clips do not fill memory. strips = {"name": (first_frame, last_frame)} writes a readable
    strip for each, decoding only those frames. holds = [(first, last), ...] are intended holds, left out of the frozen report.
    subject="lighter" or "darker" counts only pixels on that side of the background as the subject. Cuts are detected, or
    passed as cuts=[first frame of each new shot]. full_bleed=True skips the subject tests: use check_shots or
    subject_contrast with scene-data boxes there. For anything with more than one shot, prefer check_shots."""
    rep = file_health(path); n = rep["frames"]
    rep["frozen_runs_6plus"] = [r for r in rep["frozen_runs_6plus"] if not any(a <= r[0] and r[1] <= b for a, b in holds)]
    cutset = set(rep["cuts"] if cuts is None else cuts); rep["cuts"] = sorted(cutset)
    if full_bleed:
        for k in ("strobe_risk_frames", "frames_touching_edge", "fastest_move_pct_per_frame", "foreground_share_min_max"): rep[k] = "skipped (full_bleed)"
    else:
        bg = background; edge, strobe, share = [], [], []; best = (0.0, 0); pc = None
        for i, f in enumerate(_stream(path, 360)):
            g = f.astype(np.int16).mean(2)
            if bg is None: bg = float(np.median(g))
            fg = (g - bg > 14) if subject == "lighter" else ((bg - g > 14) if subject == "darker" else np.abs(g - bg) > 14)
            if fg[:2].any() or fg[-2:].any() or fg[:, :2].any() or fg[:, -2:].any(): edge.append(i)
            share.append(float(fg.mean()))
            if fg.any():
                ys, xs = np.nonzero(fg); c = (xs.mean(), ys.mean()); ext = max(1, np.ptp(xs), np.ptp(ys))
                if pc is not None and i not in cutset:
                    mv = float(np.hypot(c[0] - pc[0], c[1] - pc[1]))
                    if mv / ext > 0.5: strobe.append(i)
                    if mv / g.shape[0] * 100 > best[0]: best = (round(mv / g.shape[0] * 100, 2), i)
                pc = c
            else: pc = None
        rep.update({"strobe_risk_frames": strobe[:40], "frames_touching_edge": (edge[0], edge[-1], len(edge)) if edge else None,
                    "fastest_move_pct_per_frame": best if n > 1 else None, "foreground_share_min_max": (round(min(share), 3), round(max(share), 3)) if share else None})
    rep["strips"] = []
    if strips:
        out_dir = out_dir or os.path.dirname(os.path.abspath(path)); want = {}
        for name, (f0, f1) in strips.items(): want[name] = np.linspace(f0, min(f1, n - 1), min(strip_frames, f1 - f0 + 1)).astype(int)
        got = _pick(path, np.concatenate(list(want.values())), strip_height)
        for name, idx in want.items():
            row = np.concatenate([got[int(i)] for i in idx if int(i) in got], axis=1)
            q = os.path.join(out_dir, f"strip_{name}.jpg"); Image.fromarray(row).save(q, quality=88); rep["strips"].append(q)
    return rep


def check_shots(path, shots, boxes=None, safe=0.9, out_dir=None):
    """Shot-aware checks for a multi-shot film. shots = [{"name": "throw", "first": 96, "last": 143, "holds": [(96, 101)],
    "exits": [(138, 143)]}, ...]: each shot's frame range, its intended holds, and the frames where the subject is allowed
    to leave the frame. boxes(frame_number) -> (x0, y0, x1, y1) in final-file pixels, or None, is the subject's box from scene
    data (LookAtCamera.frame_box or your own projection). For every shot it reports frozen runs outside the holds, frames where
    the subject box leaves the safe area outside the approved exits, subject contrast at the first, middle and last frame, and
    strobing measured on the box, never across a cut. It also writes one sheet per join (last frame out, first frame in) so
    joins are reviewed as pairs. File health is reported separately under "file"."""
    from motion_tools import subject_contrast
    health = file_health(path); pr = probe(path); W, H = pr["w"], pr["h"]; out_dir = out_dir or os.path.dirname(os.path.abspath(path)); rep = {"file": health, "shots": [], "joins": []}
    mx, my = W * (1 - safe) / 2, H * (1 - safe) / 2
    for s in shots:
        a, b = s["first"], s["last"]; holds = s.get("holds", ()); exits = s.get("exits", ())
        r = {"name": s.get("name", f"{a}-{b}"), "frames": (a, b), "frozen": [x for x in health["frozen_runs_6plus"] if a <= x[0] <= b and not any(h0 <= x[0] and x[1] <= h1 for h0, h1 in holds)],
             "blank": [x for x in health["blank_frames"] if a <= x <= b], "unexpected_cuts": [c for c in health["cuts"] if a < c <= b]}
        if boxes:
            out, strobe, prev = [], [], None
            for f in range(a, b + 1):
                bx = boxes(f)
                if bx is None: prev = None; continue
                allowed = any(e0 <= f <= e1 for e0, e1 in exits)
                if not allowed and (bx[0] < mx or bx[1] < my or bx[2] > W - mx or bx[3] > H - my): out.append(f)
                c = ((bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2); ext = max(1.0, bx[2] - bx[0], bx[3] - bx[1])
                if prev is not None and np.hypot(c[0] - prev[0], c[1] - prev[1]) / ext > 0.5: strobe.append(f)
                prev = c
            r["outside_safe_area"] = (out[0], out[-1], len(out)) if out else None; r["strobe_risk_frames"] = strobe[:20]
            keys = [f for f in (a, (a + b) // 2, b) if boxes(f) is not None]; got = _pick(path, keys, H) if keys else {}
            r["contrast"] = {f: subject_contrast(Image.fromarray(got[f]), boxes(f)) for f in keys if f in got}
        rep["shots"].append(r)
    for s0, s1 in zip(shots, shots[1:]):
        got = _pick(path, [s0["last"], s1["first"]], 540)
        if len(got) == 2:
            q = os.path.join(out_dir, f"join_{s0.get('name', s0['last'])}__{s1.get('name', s1['first'])}.jpg")
            Image.fromarray(np.concatenate([got[s0["last"]], got[s1["first"]]], axis=1)).save(q, quality=88); rep["joins"].append(q)
    return rep


def compare(paths, frames, out, height=360, labels=None):
    """Old and new takes at matching frame numbers, one row per file, for judging a revision directly. Returns the sheet path."""
    rows = []
    for p in paths:
        got = _pick(p, frames, height); rows.append(np.concatenate([got[f] for f in sorted(got)], axis=1))
    w = min(r.shape[1] for r in rows); sheet = Image.fromarray(np.concatenate([r[:, :w] for r in rows], axis=0)); d = ImageDraw.Draw(sheet)
    for i, lab in enumerate(labels or [os.path.basename(p) for p in paths]): d.text((6, i * height + 6), lab, fill=(255, 60, 60))
    sheet.save(out, quality=88); return out


def at_size(path_or_image, out, width=390, frame=0):
    """The frame as a phone would show it (390 px wide by default), saved at that size: check the smallest subject, the finest
    line and the lightest lettering here, and again on the delivery copy."""
    im = path_or_image if isinstance(path_or_image, Image.Image) else Image.fromarray(_pick(path_or_image, [frame], probe(path_or_image)["h"])[frame])
    im = im.resize((width, int(im.height * width / im.width)), Image.LANCZOS); im.save(out, quality=90); return out


def deliver(path, out=None, max_mb=20, height=None):
    """A copy sized for sending: re-encodes the finished file at rising compression until it is under max_mb (grain and
    hatching textures make very large files). height=720 also scales it down. Keep the original as the master. Returns (path, MB)."""
    out = out or path.replace(".mp4", "_share.mp4"); vf = ["-vf", f"scale=-2:{height}"] if height else []
    for crf in (23, 26, 29, 32, 35):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, *vf, "-c:v", "libx264", "-crf", str(crf), "-preset", "fast",
                        "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-c:a", "aac", out + ".tmp.mp4"], check=True)
        mb = os.path.getsize(out + ".tmp.mp4") / 1e6
        if mb <= max_mb: break
    os.replace(out + ".tmp.mp4", out); return out, round(mb, 1)


def join(paths, out):
    """Joins files without re-encoding. They must share size, frame rate, codec and pixel format; this is checked first and
    a mismatch raises with the differing values. Use after re-rendering one segment."""
    sig = [{k: v for k, v in probe(q).items() if k != "frames"} for q in paths]
    bad = [(paths[i], s) for i, s in enumerate(sig) if s != sig[0]]
    if bad: raise ValueError(f"cannot join without re-encoding: {paths[0]} is {sig[0]} but {bad[0][0]} is {bad[0][1]}")
    lst = out + ".txt"; open(lst, "w").write("".join(f"file '{os.path.abspath(q)}'\n" for q in paths))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out + ".tmp.mp4"], check=True)
    os.replace(out + ".tmp.mp4", out); os.remove(lst); return out


def grab(path, frames, out_dir=None, prefix="frame"):
    """Full-size stills from a rendered file by frame number, for looking at exact moments. Returns the paths written."""
    out_dir = out_dir or os.path.dirname(os.path.abspath(path)); out = []
    for f in frames:
        q = os.path.join(out_dir, f"{prefix}_{f:04d}.jpg")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-vf", f"select=eq(n\\,{f})", "-vframes", "1", "-q:v", "2", q], check=True); out.append(q)
    return out


def stage(action, name=None, budget=None, log="stage_log.json"):
    """A stage timer that survives between commands, because it lives in a file (stage_log.json in the current folder).
    stage("start", "storyboard", 5) ... stage("stop"); stage("pause") and stage("resume") around any interruption;
    stage("report") prints every stage against its budget. It measures wall time from start to stop, less pauses, so start a
    stage before its first action, thinking included. Also runnable:  python pipeline.py start storyboard 5 | pause | resume | stop | report"""
    d = json.load(open(log)) if os.path.exists(log) else []; now = time.time()
    def close(e):
        if "paused_at" in e: e["paused"] = e.get("paused", 0) + now - e.pop("paused_at")
        e["end"] = now
    def mins(e): return ((e.get("end") or e.get("paused_at") or now) - e["start"] - e.get("paused", 0)) / 60
    if action == "start":
        if d and "end" not in d[-1]: close(d[-1])
        d.append({"name": name, "budget": budget, "start": now}); print(f"[{name}] started, budget {budget} min")
    elif action == "pause" and d and "end" not in d[-1] and "paused_at" not in d[-1]: d[-1]["paused_at"] = now; print(f"[{d[-1]['name']}] paused")
    elif action == "resume" and d and "paused_at" in d[-1]:
        d[-1]["paused"] = d[-1].get("paused", 0) + now - d[-1].pop("paused_at"); print(f"[{d[-1]['name']}] resumed")
    elif action == "stop" and d and "end" not in d[-1]:
        close(d[-1]); m = mins(d[-1]); b = d[-1]["budget"]
        print(f"[{d[-1]['name']}] took {m:.1f} min of {b}{'  OVER BUDGET' if b and m > float(b) else ''}")
    elif action == "report":
        for e in d: print(f"{e['name']:14} {mins(e):5.1f} min of {e['budget']}")
    json.dump(d, open(log, "w")); return d

if __name__ == "__main__":
    import sys
    a = sys.argv[1:]; stage(a[0], a[1] if len(a) > 1 else None, float(a[2]) if len(a) > 2 else None)
