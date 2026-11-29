"""How far does the eye's code tell things apart beyond colour and texture? (2026-11-29 09:14; docs/VISION.md 09:13,
09:14. A measure, nothing learning.)

The words-out benches (experiments/keys_lab.py, chunk_lab.py) ended on the eye: in its code the photographs of dogs
are hardly more alike than any photographs. Before the eye is worked on, a measure of what it holds, beside codes
that know only colour and arrangement. For the photographs of the hosted brain's childhood (64 x 64, as the eye has
them), and for things named in their captions (dog, cat, pizza, ...):

  lift     for each photograph of the thing, among its ten nearest photographs in the code, the share that are also
           of the thing, over that share at chance (the thing's share of all photographs). 1: the code does not
           put such photographs together at all.

Codes: the eye's (the prepared cortex: `cortex.whole`, as the brain sees a photograph whole); the pixels
themselves (each photograph less the mean photograph); the pixels at 8 x 8 (arrangement of colour only); a colour
histogram (4 x 4 x 4 bins: colour only, no arrangement). Each code less its mean, at unit length.

    python experiments/eye_lab.py
"""
import json, os, pickle, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

DIR = os.path.expanduser("~/datasets/spokencoco")
N = int(os.environ.get("N", 6000))
THINGS = "dog,cat,pizza,horse,bird,bed,tree,house,train,giraffe,bus,elephant,man,woman,table,car,boat,plane,sheep,cake".split(",")
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
unit = lambda X: X / (np.linalg.norm(X, axis=-1, keepdims=True) + 1e-8)  # noqa: E731

rng = np.random.default_rng(0)  # the childhood as experiments/live_childhood.py chose it
utts = [u for u in map(json.loads, open(os.path.join(DIR, "cochlea.jsonl"))) if u["split"] == "train" and u["rows"] >= 50]
count, words_of = {}, {}
for u in utts:
    count[u["speaker"]] = count.get(u["speaker"], 0) + 1
    words_of.setdefault(u["image"], set()).update(u["text"].lower().split())
who = sorted(count, key=count.get, reverse=True)[1]
by_image = {}
for u in utts:
    if u["speaker"] == who:
        by_image.setdefault(u["image"], []).append(u)
images = sorted(by_image)
images = [images[i] for i in rng.permutation(len(images))][1000:][:N]
CROPS = os.environ.get("CROPS", "0") != "0"
if not CROPS:
    codes = np.load("out/live_raised/childhood.npz")["codes"].astype(np.float32)[: len(images)]
    row_of = {i: r for r, i in enumerate(json.load(open(os.path.expanduser("~/datasets/coco_thumbs/train2017_ids.json"))))}
    thumbs = np.load(os.path.expanduser("~/datasets/coco_thumbs/train2017_64.npy"), mmap_mode="r")
    pix = np.stack([np.asarray(thumbs[row_of[i]]) for i in images]).astype(np.float32) / 255  # n x 64 x 64 x 3
else:
    # (2026-11-29 09:17) CROPS=1: the thing as the eye has it when it LOOKS at it: COCO's outlined things cut out square
    # and a little wider (~/datasets/cococrops, made by experiments/world/coco_crops.py), each 64 x 64; the thing
    # named is the crop's own word. The eye's code is worked out here by the same cortex, whole, as above.
    THINGS = "dog,cat,pizza,horse,bird,bed,giraffe,bus,elephant,car,boat,airplane,sheep,cake,cow,zebra,chair,couch,truck,bicycle".split(",")
    rows_ = [json.loads(line) for line in open(os.path.expanduser("~/datasets/cococrops/pictures.jsonl"))]
    rows_ = [r for r in rows_ if r["word"] in THINGS]
    rows_ = [rows_[i] for i in rng.permutation(len(rows_))[:N]]
    crops = np.load(os.path.expanduser("~/datasets/cococrops/pictures_64.npy"), mmap_mode="r")
    pix = np.stack([np.asarray(crops[r["row"]]) for r in rows_]).astype(np.float32) / 255
    cortex = pickle.load(open("out/bench/cortex_ph_d_s0.pkl", "rb"))
    codes = np.stack([cortex.whole(x, 4) for x in pix]).astype(np.float32)
    images = list(range(len(rows_)))
    words_of = {i: {r["word"]} for i, r in enumerate(rows_)}
small = pix.reshape(len(pix), 8, 8, 8, 8, 3).mean(axis=(2, 4)).reshape(len(pix), -1)
q = np.minimum((pix * 4).astype(int), 3)
hist = np.zeros((len(pix), 64), np.float32)
idx = (q[..., 0] * 16 + q[..., 1] * 4 + q[..., 2]).reshape(len(pix), -1)
for i in range(len(pix)):
    hist[i] = np.bincount(idx[i], minlength=64)
CODES = {"the eye's code (prepared cortex)": codes, "pixels, 64 x 64": pix.reshape(len(pix), -1), "pixels, 8 x 8 (colour arrangement)": small, "colour histogram (colour only)": hist}
has = {w: np.array([bool({w, w + "s"} & words_of[i]) for i in images]) for w in THINGS}
say(f"{len(images)} photographs of the childhood; things: " + ", ".join(f"{w} {int(h.sum())}" for w, h in has.items()))
rows = {}
for name, X in CODES.items():
    X = unit(X - X.mean(0))
    near = np.zeros((len(X), 10), int)
    for a in range(0, len(X), 1000):
        S = X[a: a + 1000] @ X.T
        S[np.arange(len(S)), np.arange(a, a + len(S))] = -np.inf
        near[a: a + 1000] = np.argpartition(-S, 10, axis=1)[:, :10]
    rows[name] = {w: float(h[near[h]].mean() / h.mean()) for w, h in has.items() if h.sum() >= 20}
    say(f"{name:38s} lift: " + ", ".join(f"{w} {v:.1f}" for w, v in rows[name].items()) + f" | median {np.median(list(rows[name].values())):.2f}")
