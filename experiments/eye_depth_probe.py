"""Depth with a reason to differ: a second layer of the eye that learns from video in order, with a trace.
(2026-11-29 09:20; docs/VISION.md 09:16, 09:20; docs/RESEARCH_VISION_VIDEO.md; Földiák 1991, Wallis & Rolls 1997.)

The eye's code is one layer of 256 filters on 5 x 5 windows of pixels (out/bench/cortex_ph_d_s0.pkl): it puts the
crops of a thing together by colour and texture (zebras 14 times chance) and hardly by shape (dogs 1.6). A second
layer developed on still photographs added almost nothing (VISION.md, 2026-11-17: "depth that adds something needs
a reason to differ from the layer below; the candidate is learning ... the next view of the same thing"). Here the
second layer is developed on frames of video (Wikimedia Commons, 10 a second, the middle square at 64 x 64) and the
reason to differ is time: a kind that has been answering in the last frames is readier to answer now (a trace of
its own recent activity, fading by ETA a frame, added to its drive in spreads of the drive), so the kind that took
a thing in one frame tends to take it in the next, as it turns and bends, and learns its next view.

  VARIANT=photos   the second layer developed on still photographs in no order (as on the 17th)
  VARIANT=order    on clips of video in order, no trace
  VARIANT=trace    on clips of video in order, with the trace
  VARIANT=shuffled the same frames with the trace, the order shuffled (a trace with nothing to follow)

The first layer is the eye's own and is not changed. Measured with experiments/eye_lab.py's lift (the crops of
twenty things, 64 x 64, as the eye has them when it looks at a thing): the second layer's code alone, and both
layers' codes together; beside the first layer alone (3.22; dogs 1.6, cats 2.1).

    VARIANT=trace python experiments/eye_depth_probe.py
"""
import json, os, pickle, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from organic.cortex2 import Layer2  # noqa: E402

VARIANT, SEED = os.environ.get("VARIANT", "trace"), int(os.environ.get("SEED", 0))
STEPS, CLIP, ETA, BETA = int(os.environ.get("STEPS", 16000)), int(os.environ.get("CLIP", 40)), float(os.environ.get("ETA", 0.8)), float(os.environ.get("BETA", 1.0))
N = int(os.environ.get("N", 6000))
VD = os.path.expanduser("~/datasets/commons_video")
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
unit = lambda X: X / (np.linalg.norm(X, axis=-1, keepdims=True) + 1e-8)  # noqa: E731
rng = np.random.default_rng(SEED)

base = pickle.load(open(f"out/bench/cortex_ph_d_s{SEED}.pkl", "rb"))
L1 = base.layers[0]
L2 = Layer2(L1.kinds, 256, 3, 1, groups=16, fan_in=32, seed=SEED + 1, scaled=False)
below = lambda img: L1.respond(np.asarray(img, np.float32))  # noqa: E731  (the first layer's pooled map)

# --- what the second layer develops on
if VARIANT == "photos":
    thumbs = np.load(os.path.expanduser("~/datasets/coco_thumbs/train2017_64.npy"), mmap_mode="r")
    dev = np.load("out/bench/photos_dev_rows.npy")
    frames = lambda: (np.asarray(thumbs[dev[int(i)]], np.float32) / 255 for i in rng.integers(len(dev), size=STEPS))  # noqa: E731
    settle = [np.asarray(thumbs[dev[int(i)]], np.float32) / 255 for i in rng.choice(len(dev), 800, replace=False)]
else:
    store = np.memmap(os.path.join(VD, "frames_64.u8"), np.uint8, "r").reshape(-1, 64, 64, 3)
    vids = [v for v in map(json.loads, open(os.path.join(VD, "videos.jsonl"))) if v["frames"] >= CLIP + 20]
    vids = [vids[i] for i in rng.permutation(len(vids))[: STEPS // CLIP + 20]]
    starts = [v["start"] + int(rng.integers(10, v["frames"] - CLIP)) for v in vids]
    order = [s + k for s in starts for k in range(CLIP)][:STEPS]
    if VARIANT == "shuffled":
        order = [order[i] for i in rng.permutation(len(order))]
    frames = lambda: (np.asarray(store[i], np.float32) / 255 for i in order)  # noqa: E731
    settle = [np.asarray(store[order[i]], np.float32) / 255 for i in rng.choice(len(order), min(800, len(order)), replace=False)]
L2.settle((below(x) for x in settle), rng)
say(f"{VARIANT}: the second layer's decorrelation settled on {len(settle)} frames")

# --- development: winner-take-all with the conscience (Layer2.learn), and with the trace as a readiness
trace = [np.zeros(len(w)) for w in L2.W]
for n, img in enumerate(frames()):
    rate = 0.05 * (1 - n / STEPS) + 0.005
    if VARIANT not in ("trace", "shuffled"):
        L2.learn(below(img), rng, rate=rate)
    else:
        if VARIANT != "photos" and n % CLIP == 0 and VARIANT == "trace":
            trace = [np.zeros(len(w)) for w in L2.W]  # a new clip: nothing carries over from another video
        _, _, seen = L2._drive(below(img))
        for g, (v, e) in enumerate(seen):
            v, e = v.reshape(-1, v.shape[2]), e.ravel()
            strong = np.nonzero(e > 0.3 * e.max())[0] if e.max() > 1e-6 else []
            if not len(strong):
                continue
            W, wins, won = L2.W[g], L2.wins[g], np.zeros(len(L2.W[g]))
            for i in rng.choice(strong, min(32, len(strong)), replace=False):
                d = W @ v[i]
                c = int(np.argmax(d - 0.3 * (wins / (wins.mean() + 1e-8) - 1) + BETA * float(d.std()) * trace[g]))
                wins[c] += 1
                won[c] += 1
                w = W[c] + rate * (v[i] - W[c])
                W[c] = w / np.linalg.norm(w)
            trace[g] = ETA * trace[g] + (1 - ETA) * won / max(won.sum(), 1)
            trace[g] = trace[g] / (trace[g].max() + 1e-8)
    if (n + 1) % 4000 == 0:
        say(f"   {n + 1} frames; wins min/max {int(min(w.min() for w in L2.wins))}/{int(max(w.max() for w in L2.wins))}")
pickle.dump(L2, open(f"out/bench/eye_depth_L2_{VARIANT}_s{SEED}.pkl", "wb"))

# --- the measure: the crops' lift, as experiments/eye_lab.py CROPS=1
THINGS = "dog,cat,pizza,horse,bird,bed,giraffe,bus,elephant,car,boat,airplane,sheep,cake,cow,zebra,chair,couch,truck,bicycle".split(",")
r2 = np.random.default_rng(0)
rows_ = [json.loads(line) for line in open(os.path.expanduser("~/datasets/cococrops/pictures.jsonl"))]
rows_ = [r for r in rows_ if r["word"] in THINGS]
rows_ = [rows_[i] for i in r2.permutation(len(rows_))[:N]]
crops = np.load(os.path.expanduser("~/datasets/cococrops/pictures_64.npy"), mmap_mode="r")


def grid_code(m, grid=4):
    h, w, c = m.shape
    gh, gw = h // grid, w // grid
    p = m[: gh * grid, : gw * grid].reshape(grid, gh, grid, gw, c).mean(axis=(1, 3)).ravel()
    return p / (np.linalg.norm(p) + 1e-8)


C1, C2 = [], []
for r in rows_:
    x = np.asarray(crops[r["row"]], np.float32) / 255
    m1 = L1.respond(x, pooled=False)
    C1.append(grid_code(m1))
    C2.append(grid_code(L2.respond(below(x), pooled=False)))
C1, C2 = np.array(C1, np.float32), np.array(C2, np.float32)
labels = np.array([r["word"] for r in rows_])
has = {w: labels == w for w in THINGS}


def lift(X):
    X = unit(X - X.mean(0))
    near = np.zeros((len(X), 10), int)
    for a in range(0, len(X), 1000):
        S = X[a: a + 1000] @ X.T
        S[np.arange(len(S)), np.arange(a, a + len(S))] = -np.inf
        near[a: a + 1000] = np.argpartition(-S, 10, axis=1)[:, :10]
    return {w: float(h[near[h]].mean() / h.mean()) for w, h in has.items() if h.sum() >= 20}


for name, X in (("the first layer alone", C1), ("the second layer alone", C2), ("both layers", np.concatenate([C1, C2], axis=1))):
    d = lift(X)
    say(f"{VARIANT:8s} {name:22s} lift: " + ", ".join(f"{w} {v:.1f}" for w, v in d.items()) + f" | median {np.median(list(d.values())):.2f} | dog {d['dog']:.2f} cat {d['cat']:.2f} chair {d['chair']:.2f} couch {d['couch']:.2f}")
