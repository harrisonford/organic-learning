"""What does depth buy the eye? Four stages whose view grows, developed by soft competition, one after the other.
(2026-11-29 10:15; docs/VISION.md 10:13, 10:15; docs/RESEARCH_EYE_DEPTH.md "The proposed next probe". A probe with fixed
widths, flagged: the organ that follows is to grow.)

S1   the eye's own 256 filters on 5 x 5 colour windows (out/bench/cortex_ph_d_s0.pkl), unchanged
C1   max pooling 3 x 3, stride 2                                  views:  S1 5 px
S2   512 kinds on 3 x 3 windows (16 groups of 32, each hearing 64 S1 channels chosen by correlation)   S2 11 px
C2   max pooling 3 x 3, stride 2
S3   1,024 kinds (32 groups of 32, each hearing 128 S2 channels)                                       S3 23 px
C3   max pooling 3 x 3, stride 2
S4   2,048 kinds (64 groups of 32, each hearing 256 S3 channels)                                       S4 47 px
At each stage the window is standardised channel by channel (running statistics settled on 400 pictures) and set
to unit length; a kind's response is its drive above the mean of its group's kinds there, rectified.

Development, stage after stage, each frozen before the next (ARM=dev): for each picture, WINDOWS windows at chance
places; in each group the kinds' drives u go through a softmax at temperature TAU (soft winner-take-all); every kind
moves by eta * y * (x - u * w) (SoftHebb's rule), the winner with y, the others with -y (anti-Hebbian: pushed away
from what another won), weights kept at unit length; a kind that wins too often is handicapped (the conscience the
eye's first layer has). ARM=random: the same stack with the weights at chance, nothing developed (the control).
The pictures: what the eye sees when it looks somewhere: a window of half a COCO photograph (held out from every
measure), enlarged to 64 x 64, as organic/stream.py's eye has it.

Measured as experiments/eye_lab.py: the crops' lift (6,000 crops of twenty things, 64 x 64), for each stage's own
code (S1 and S2 as a 4 x 4 grid of each kind's mean, S3 as 2 x 2, S4 pooled whole) and all together.

    ARM=dev python experiments/eye_stack_probe.py
"""
import json, os, pickle, sys, time
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

ARM, SEED = os.environ.get("ARM", "dev"), int(os.environ.get("SEED", 0))
UPDATES, WINDOWS, TAU = int(os.environ.get("UPDATES", 5000)), int(os.environ.get("WINDOWS", 64)), float(os.environ.get("TAU", 0.1))
N = int(os.environ.get("N", 6000))
WIDTH, FAN = (512, 1024, 2048), (64, 128, 256)
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
unit = lambda X: X / (np.linalg.norm(X, axis=-1, keepdims=True) + 1e-8)  # noqa: E731
rng = np.random.default_rng(SEED)

L1 = pickle.load(open(f"out/bench/cortex_ph_d_s{SEED}.pkl", "rb")).layers[0]


def pool(m):
    """Max over 3 x 3, stride 2."""
    v = sliding_window_view(m, (3, 3), axis=(0, 1))[::2, ::2]
    return v.max(axis=(-2, -1))


class Stage:
    def __init__(self, c_in, width, fan, seed):
        r = np.random.default_rng(seed)
        self.width, self.fan, self.c_in = width, fan, c_in
        self.G = width // 32
        self.reach = [np.sort(r.choice(c_in, fan, replace=False)) for _ in range(self.G)]  # replaced by correlation in settle
        self.W = unit(r.standard_normal((self.G, 32, 9 * fan)).astype(np.float32))
        self.wins = np.zeros((self.G, 32))
        self.mu, self.sd = np.zeros(c_in, np.float32), np.ones(c_in, np.float32)

    def settle(self, maps, r):
        """Each channel's mean and spread; each group's channels: one at chance and those most correlated with it."""
        X = np.concatenate([m.reshape(-1, m.shape[-1])[r.choice(m.shape[0] * m.shape[1], 64)] for m in maps])
        self.mu, self.sd = X.mean(0), X.std(0) + 1e-3
        C = np.corrcoef(((X - self.mu) / self.sd).T)
        C[np.isnan(C)] = 0
        for g in range(self.G):
            seed_ch = int(r.integers(self.c_in))
            self.reach[g] = np.sort(np.argsort(-C[seed_ch])[: self.fan])

    def windows(self, m, g, where=None):
        x = (m[..., self.reach[g]] - self.mu[self.reach[g]]) / self.sd[self.reach[g]]
        v = sliding_window_view(x, (3, 3), axis=(0, 1))  # h, w, fan, 3, 3
        if where is not None:
            v = v[where[0], where[1]]
        return unit(v.reshape(*v.shape[: -3], -1))

    def respond(self, m):
        out = []
        for g in range(self.G):
            u = self.windows(m, g) @ self.W[g].T
            out.append(np.maximum(u - u.mean(-1, keepdims=True), 0))
        return np.concatenate(out, axis=-1).astype(np.float32)

    def learn(self, m, r, eta):
        h, w = m.shape[0] - 2, m.shape[1] - 2
        where = (r.integers(h, size=WINDOWS), r.integers(w, size=WINDOWS))
        for g in range(self.G):
            X = self.windows(m, g, where)  # WINDOWS x d
            W, wins = self.W[g], self.wins[g]
            U = X @ W.T  # WINDOWS x 32
            handicap = 0.3 * (wins / (wins.mean() + 1e-8) - 1)
            Y = np.exp((U - handicap - (U - handicap).max(1, keepdims=True)) / TAU)
            Y /= Y.sum(1, keepdims=True)
            win = np.argmax(U - handicap, axis=1)
            S = -Y
            S[np.arange(len(X)), win] = Y[np.arange(len(X)), win]  # the winner Hebbian, the others anti-Hebbian
            np.add.at(wins, win, 1)
            W += eta * (S.T @ X - (S * U).sum(0)[:, None] * W) / len(X)
            self.W[g] = unit(W)


def s1_map(img):
    return L1.respond(np.asarray(img, np.float32), pooled=False)


stages = [Stage(256, WIDTH[0], FAN[0], SEED + 11), Stage(WIDTH[0], WIDTH[1], FAN[1], SEED + 12), Stage(WIDTH[1], WIDTH[2], FAN[2], SEED + 13)]


def maps_of(img, upto=3):
    m = s1_map(img)
    out = [m]
    for st in stages[:upto]:
        m = st.respond(pool(m))
        out.append(m)
    return out


# --- pictures to develop on: what the eye sees when it looks somewhere (half a COCO photograph, enlarged)
thumbs = np.load(os.path.expanduser("~/datasets/coco_thumbs/train2017_64.npy"), mmap_mode="r")
dev = np.load("out/bench/photos_dev_rows.npy")


def glance():
    from PIL import Image
    img = np.asarray(thumbs[dev[int(rng.integers(len(dev)))]])
    r0, c0 = rng.integers(0, 33, 2)
    return np.asarray(Image.fromarray(img[r0: r0 + 32, c0: c0 + 32]).resize((64, 64), Image.BILINEAR), np.float32) / 255


for k, st in enumerate(stages):
    sample = [maps_of(glance(), k)[-1] for _ in range(400)]
    st.settle([pool(m) for m in sample], rng)
    if ARM == "dev":
        for n in range(UPDATES):
            st.learn(pool(maps_of(glance(), k)[-1]), rng, eta=0.05 * (1 - n / UPDATES) + 0.005)
        used = st.wins.ravel()
        say(f"S{k + 2} developed: {UPDATES} pictures, {WINDOWS} windows each; wins of its kinds: min {int(used.min())}, median {int(np.median(used))}, max {int(used.max())}; never: {int((used == 0).sum())} of {used.size}")
    else:
        say(f"S{k + 2} left at chance")
pickle.dump(stages, open(f"out/bench/eye_stack_{ARM}_s{SEED}.pkl", "wb"))

# --- the measure
THINGS = "dog,cat,pizza,horse,bird,bed,giraffe,bus,elephant,car,boat,airplane,sheep,cake,cow,zebra,chair,couch,truck,bicycle".split(",")
r2 = np.random.default_rng(0)
rows_ = [json.loads(line) for line in open(os.path.expanduser("~/datasets/cococrops/pictures.jsonl"))]
rows_ = [r for r in rows_ if r["word"] in THINGS]
rows_ = [rows_[i] for i in r2.permutation(len(rows_))[:N]]
crops = np.load(os.path.expanduser("~/datasets/cococrops/pictures_64.npy"), mmap_mode="r")


def grid_code(m, grid):
    h, w, c = m.shape
    gh, gw = h // grid, w // grid
    p = m[: gh * grid, : gw * grid].reshape(grid, gh, grid, gw, c).mean(axis=(1, 3)).ravel()
    return p / (np.linalg.norm(p) + 1e-8)


codes = [[], [], [], []]
for r in rows_:
    ms = maps_of(np.asarray(crops[r["row"]], np.float32) / 255)
    for k, (m, grid) in enumerate(zip(ms, (4, 4, 2, 1))):
        codes[k].append(grid_code(m, grid))
codes = [np.array(c, np.float32) for c in codes]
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


for name, X in (("S1 (the eye's own)", codes[0]), ("S2", codes[1]), ("S3", codes[2]), ("S4", codes[3]), ("all four", np.concatenate(codes, axis=1)), ("S3 and S4", np.concatenate(codes[2:], axis=1))):
    d = lift(X)
    say(f"{ARM:6s} {name:20s} lift: " + ", ".join(f"{w} {v:.1f}" for w, v in d.items()) + f" | median {np.median(list(d.values())):.2f} | " + " ".join(f"{w} {d.get(w, float('nan')):.2f}" for w in ("dog", "cat", "chair", "couch")))
