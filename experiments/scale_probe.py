"""Does more experience keep helping, and does a bigger link? (2026-11-28 15:52; Kris: "if training is converging to
these values of performance or greatly increasing dataset and time of training would keep increasing performance
same with model size")

The one part of the page's brain that can be given far more than it has had: typed letters tied to sight. Every
caption of COCO's training photographs as written (about 590,000 captions of 118,000 photographs; the page's brain
has had 8,927), runs of 3 and 4 letters hashed to UNITS units, tied to the photograph's code by Hebb's rule in one
pass exactly as the one-pass measure does (experiments/letters_link_check.py: the bag less its running mean, at
unit length). First one caption a photograph, new photographs all the way; then the photographs' other captions
(more telling, nothing new to see). Read along the way on 1,000 photographs never seen: the caption among them for
its photograph. Three sizes of link at once (UNITS), and beside the Hebbian link a second-order reader on the
smallest (ridge regression from the same bags to the same codes, the sums kept along the way): what the same code
and the same units would give a reader that is not ours.

The photographs' codes (the eye's cortex and relay, as the page's eye gives them) are worked out once and kept:
out/bench/coco_codes_s{SEED}.f16.

    python experiments/scale_probe.py
"""
import json, os, pickle, sys, time, zlib
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

DIR = os.path.expanduser("~/datasets/spokencoco")
SEED, TEST = int(os.environ.get("SEED", 0)), int(os.environ.get("TEST", 1000))
SIZES = [int(x) for x in os.environ.get("UNITS", "2048,8192,32768").split(",")]
AT = [1000, 2000, 5000, 10000, 20000, 50000, 100000]
MAXP = int(os.environ.get("MAXP", 0))
unit = lambda X: X / (np.linalg.norm(X, axis=-1, keepdims=True) + 1e-8)  # noqa: E731
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731

rng = np.random.default_rng(SEED)
row_of = {i: r for r, i in enumerate(json.load(open(os.path.expanduser("~/datasets/coco_thumbs/train2017_ids.json"))))}
thumbs = np.load(os.path.expanduser("~/datasets/coco_thumbs/train2017_64.npy"), mmap_mode="r")
texts = {}
for u in map(json.loads, open(os.path.join(DIR, "cochlea.jsonl"))):
    if u["split"] == "train" and u["image"] in row_of:
        texts.setdefault(u["image"], []).append(u["text"].lower().strip())
images = sorted(texts)
images = [images[i] for i in rng.permutation(len(images))]
if MAXP:
    images = images[: TEST + MAXP]
test_i, life_i = images[:TEST], images[TEST:]
say(f"{len(images)} photographs with {sum(len(texts[i]) for i in images)} captions as written; {len(test_i)} held out")

# the photographs' codes, once
path = f"out/bench/coco_codes_s{SEED}{f'_{len(images)}' if MAXP else ''}.f16"
if not os.path.exists(path):
    cortex = pickle.load(open(f"out/bench/cortex_ph_d_s{SEED}.pkl", "rb"))
    V = np.lib.format.open_memmap(path + ".tmp", "w+", np.float16, (len(images), 4096))
    for n, i in enumerate(images):
        V[n] = cortex.whole(np.asarray(thumbs[row_of[i]], np.float32) / 255, 4)
        if n % 10000 == 0:
            say(f"codes: {n} of {len(images)}")
    V.flush()
    del V, cortex
    os.replace(path + ".tmp", path)
V = np.load(path, mmap_mode="r")
V_test = np.asarray(V[:TEST], np.float32)
say("the photographs' codes")


def bags(captions, units):
    X = np.zeros((len(captions), units), np.float32)
    for k, c in enumerate(captions):
        t = (" " + c + " ").encode()
        for n in (3, 4):
            for a in range(len(t) - n + 1):
                X[k, zlib.crc32(t[a: a + n]) % units] += 1
    return X


rec = lambda r: " ".join(f"R@{k} {np.mean(r < k):.3f}" for k in (1, 5, 10))  # noqa: E731
test_caps = [texts[i][0] for i in test_i]
Xt = {u: bags(test_caps, u) for u in SIZES}
M = {u: np.zeros((u, 4096), np.float32) for u in SIZES}
mean = {u: np.zeros(u, np.float64) for u in SIZES}
u0 = SIZES[0]
G, B = np.zeros((u0, u0), np.float64), np.zeros((u0, 4096), np.float64)  # the second-order reader's sums, on the smallest link


def read(n, what):
    line = []
    for u in SIZES:
        S = unit(unit(Xt[u] - mean[u].astype(np.float32)) @ M[u]) @ V_test.T
        r = (S > np.diag(S)[None, :]).sum(0)
        line.append(f"{u} units: {rec(r)}, median rank {np.median(r) + 1:.0f}")
    W = np.linalg.solve(G + 1.0 * (np.trace(G) / u0) * np.eye(u0), B).astype(np.float32)
    S = unit(unit(Xt[u0] - mean[u0].astype(np.float32)) @ W) @ V_test.T
    r = (S > np.diag(S)[None, :]).sum(0)
    say(f"after {n} captions ({what}): " + " | ".join(line) + f" | second-order reader on {u0} units: {rec(r)}, median rank {np.median(r) + 1:.0f}")


def learn(captions, codes, seen):
    for u in SIZES:
        X = bags(captions, u)
        A = np.empty_like(X)
        for k in range(len(X)):  # the bag less the running mean of the bags so far, at unit length
            mean[u] += (X[k] - mean[u]) / (seen + k + 1)
            A[k] = X[k] - mean[u]
        A = unit(A)
        M[u] += A.T @ codes
        if u == u0:
            G[:] += A.T.astype(np.float64) @ A
            B[:] += A.T.astype(np.float64) @ codes


seen, step = 0, 500
marks = [a for a in AT if a < len(life_i)] + [len(life_i)]
for a in range(0, len(life_i), step):  # new photographs, one caption each
    idx = life_i[a: a + step]
    learn([texts[i][0] for i in idx], np.asarray(V[TEST + a: TEST + a + len(idx)], np.float32), seen)
    seen += len(idx)
    if any(seen - len(idx) < m <= seen for m in marks):
        read(seen, "each of a photograph never seen before")
for extra in range(1, 5):  # the same photographs' other captions: more telling, nothing new to see
    for a in range(0, len(life_i), step):
        pairs = [(k, texts[i][extra]) for k, i in enumerate(life_i[a: a + step]) if len(texts[i]) > extra]
        if pairs:
            learn([c for _, c in pairs], np.asarray(V[TEST + a: TEST + a + step], np.float32)[[k for k, _ in pairs]], seen)
            seen += len(pairs)
    read(seen, f"with {extra} more caption{'s' if extra > 1 else ''} of each photograph")
