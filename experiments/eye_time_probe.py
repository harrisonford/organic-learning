"""Time at the top of the four-stage eye: a thing turning in front of it, learned above the stage that sees it whole.
(2026-11-29 10:41; docs/VISION.md 10:39, 10:41; docs/RESEARCH_EYE_DEPTH.md "Where the temporal signal enters".)

The four-stage eye (experiments/eye_stack_probe.py) lifts dogs and cats by its shape alone: its developed stages do
no better than the same stages at chance. The survey puts learning that matters at the top and in time: a
population above S4 learns, from objects turned in the hand in front of a camera (CORe50: 50 objects in 10 kinds,
11 sessions in other rooms and light), to answer alike to what follows in time. Here, as on the 27th with the
one-stage eye (experiments/core50_slow_probe.py), and now on the deep stack's top:

  the top code   S3 (2 x 2 grid) and S4 (pooled whole) of the developed stack, whitened to its 512 strongest
                 directions on the training sessions (a fixed decorrelation, as the eye's relay)
  order          KINDS cells learn by Hebb's rule on a trace of their own answer (Foldiak 1991) with the subspace
                 rule's decay (Oja 1989); videos in a random order, frames in their order, the trace cleared at a
                 new video: on whitened input this finds what changes slowly (slow feature analysis)
  shuffled       the same frames shuffled, the same trace (a trace with nothing to follow)
  plain          in order, no trace

Measured on the held-out sessions (3, 7, 10): for each frame the nearest frame from another session, is it the same
object (chance 0.02), the same kind (chance 0.10); and on the COCO crops (experiments/eye_lab.py's lift), whether
what was learned from turning objects carries to photographs of other things.

    python experiments/eye_time_probe.py
"""
import json, os, pickle, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))

KINDS, KEEP, RATE, DIM = int(os.environ.get("KINDS", 256)), float(os.environ.get("KEEP", 0.7)), float(os.environ.get("RATE", 0.5)), int(os.environ.get("DIM", 512))
STACK = os.environ.get("STACK", "dev")
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
unit = lambda X: X / (np.linalg.norm(X, axis=-1, keepdims=True) + 1e-8)  # noqa: E731

os.environ.setdefault("N", "6000")
import importlib.util  # noqa: E402
spec = importlib.util.spec_from_file_location("stack", os.path.join(os.path.dirname(__file__), "eye_stack_probe.py"))
src = open(spec.origin).read().split("# --- pictures to develop on")[0]
S = {"__file__": spec.origin, "__name__": "stack"}
exec(compile(src, "eye_stack_probe", "exec"), S)
import __main__  # noqa: E402  (the stages were pickled from eye_stack_probe.py run as the main script)
__main__.Stage = S["Stage"]
S["stages"][:] = pickle.load(open(f"out/bench/eye_stack_{STACK}_s0.pkl", "rb"))


def grid_code(m, grid):
    h, w, c = m.shape
    gh, gw = h // grid, w // grid
    p = m[: gh * grid, : gw * grid].reshape(grid, gh, grid, gw, c).mean(axis=(1, 3)).ravel()
    return p / (np.linalg.norm(p) + 1e-8)


def top(img):
    ms = S["maps_of"](img)
    return np.concatenate([grid_code(ms[2], 2), grid_code(ms[3], 1)]).astype(np.float32)


C50 = os.path.expanduser("~/datasets/core50")
videos = [json.loads(line) for line in open(os.path.join(C50, "frames.jsonl"))]
frames = np.memmap(os.path.join(C50, "frames_64.u8"), np.uint8, "r").reshape(-1, 64, 64, 3)
TEST_SESSIONS = {3, 7, 10}


def rows(vs, every=10):
    return np.array([(v["start"] + i, v["object"], (v["object"] - 1) // 5, v["session"], k) for k, v in enumerate(vs) for i in range(0, v["frames"], every)])


train_v = [v for v in videos if v["session"] not in TEST_SESSIONS]
test_v = [v for v in videos if v["session"] in TEST_SESSIONS]
TR, TE = rows(train_v), rows(test_v)
cache = f"out/bench/eye_time_codes_{STACK}_s0.npz"
if os.path.exists(cache):
    z = np.load(cache)
    Xtr, Xte, Xcr, labels = z["tr"], z["te"], z["cr"], z["labels"]
else:
    Xtr = np.stack([top(np.asarray(frames[i], np.float32) / 255) for i in TR[:, 0]])
    say(f"{len(Xtr)} training frames through the stack")
    Xte = np.stack([top(np.asarray(frames[i], np.float32) / 255) for i in TE[:, 0]])
    THINGS = "dog,cat,pizza,horse,bird,bed,giraffe,bus,elephant,car,boat,airplane,sheep,cake,cow,zebra,chair,couch,truck,bicycle".split(",")
    r2 = np.random.default_rng(0)
    rr = [json.loads(line) for line in open(os.path.expanduser("~/datasets/cococrops/pictures.jsonl"))]
    rr = [r for r in rr if r["word"] in THINGS]
    rr = [rr[i] for i in r2.permutation(len(rr))[:6000]]
    crops = np.load(os.path.expanduser("~/datasets/cococrops/pictures_64.npy"), mmap_mode="r")
    Xcr = np.stack([top(np.asarray(crops[r["row"]], np.float32) / 255) for r in rr])
    labels = np.array([r["word"] for r in rr])
    np.savez(cache, tr=Xtr, te=Xte, cr=Xcr, labels=labels)
say(f"codes: {len(Xtr)} training frames, {len(Xte)} held-out, {len(Xcr)} crops; {Xtr.shape[1]} numbers each")

# the fixed decorrelation: the training frames' DIM strongest directions, each scaled to unit variance
mu = Xtr.mean(0)
d, E = np.linalg.eigh(np.cov((Xtr - mu).T))
E, d = E[:, ::-1][:, :DIM], d[::-1][:DIM]
Z = (E / np.sqrt(d + 1e-3 * d[0])).astype(np.float32)
wh = lambda X: unit((X - mu) @ Z)  # noqa: E731
Wtr, Wte, Wcr = wh(Xtr), wh(Xte), wh(Xcr)


def elsewhere(Zc, meta):
    obj, kind, sess = meta[:, 1], meta[:, 2], meta[:, 3]
    so = sk = 0
    for c in range(0, len(Zc), 1024):
        Sm = Zc[c: c + 1024] @ Zc.T
        Sm[sess[c: c + 1024, None] == sess[None, :]] = -np.inf
        j = np.argmax(Sm, axis=1)
        so += int((obj[j] == obj[c: c + 1024]).sum())
        sk += int((kind[j] == kind[c: c + 1024]).sum())
    return so / len(Zc), sk / len(Zc)


has = {w: labels == w for w in sorted(set(labels))}


def lift(X):
    X = unit(X - X.mean(0))
    near = np.zeros((len(X), 10), int)
    for a in range(0, len(X), 1000):
        Sm = X[a: a + 1000] @ X.T
        Sm[np.arange(len(Sm)), np.arange(a, a + len(Sm))] = -np.inf
        near[a: a + 1000] = np.argpartition(-Sm, 10, axis=1)[:, :10]
    return {w: float(h[near[h]].mean() / h.mean()) for w, h in has.items() if h.sum() >= 20}


def show(label, te, cr):
    o, k = elsewhere(te, TE)
    d_ = lift(cr)
    say(f"{label:34s} CORe50, another session: same object {o:.3f}, same kind {k:.3f} | COCO crops: median lift {np.median(list(d_.values())):.2f}, dog {d_['dog']:.2f}, cat {d_['cat']:.2f}")


show("the top code, as it comes", unit(Xte - mu), Xcr)
show(f"the top code, whitened ({DIM})", Wte, Wcr)
SEED = int(os.environ.get("SEED", 0))  # (2026-11-29 11:07) the slow stage's birth and the videos' order; the codes are the same
rng = np.random.default_rng(31 + SEED)
order = np.concatenate([np.nonzero(TR[:, 4] == k)[0] for k in rng.permutation(len(train_v))])
shuffled = rng.permutation(order)
for arm, seq, trace in (("order", order, True), ("shuffled", shuffled, True), ("plain", order, False)):
    r = np.random.default_rng(SEED)
    W = unit(r.standard_normal((KINDS, DIM)).astype(np.float32))
    tr, last = np.zeros(KINDS, np.float32), -1
    for n, i in enumerate(seq):
        x = Wtr[i]
        if arm != "shuffled" and TR[i, 4] != last:
            tr[:] = 0
        last = TR[i, 4]
        y = W @ x
        tr = KEEP * tr + (1 - KEEP) * y if trace else y
        rate = RATE * (1 - n / len(seq)) + RATE / 10
        W += rate * np.outer(tr, x - y @ W)
    show(f"a slow stage on top, {arm}", unit(Wte @ W.T), unit(Wcr @ W.T))
