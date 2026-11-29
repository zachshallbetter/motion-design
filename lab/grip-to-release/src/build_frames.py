import sys, os, json, time, multiprocessing as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import scene
def one(a):
    t, i = a; scene.frame(t, i).save(f"frames/{t}_{i:03d}.jpg", quality=80, optimize=True); return 1
if __name__ == "__main__":
    os.makedirs("frames", exist_ok=True); t0 = time.time()
    with mp.Pool(2) as p: p.map(one, [(t, i) for t in "ABC" for i in range(scene.N)], chunksize=8)
    json.dump({t: scene.metrics(t) for t in "ABC"}, open("metrics.json", "w"))
    print("done", round(time.time() - t0), "s")
