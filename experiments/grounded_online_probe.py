"""The one-voice ear in one pass: the kinds and the link to sight learning together, caption by caption
(docs/VISION.md 2026-11-27 18:40, said before it runs).

experiments/grounded_speech_probe.py with READER=top grows the ear in two stages: the kinds on one set of captions,
then, with the kinds held still, the Hebb link on another set heard with their photographs. A child does not hear
in two stages, and a live ear (docs/ASYNC.md, the live page) cannot. Here one reader's captions come once, each with
its photograph, in one order: the stretches of the caption go to the kinds as they are at that moment (and move
them: the same winner-take-all rule with a conscience, the first stretches founding the kinds), and the bag so
made is tied to the photograph's code by Hebb's rule at once (the bag centred by the running mean of the bags so
far, at unit length). Only the hearing cortex below the kinds (the eye's layer on the cochlea, and its relay) is
developed first, on the first FIRST captions' sound alone, as the eye's cortex is before a life.
Read at checkpoints, nothing learning: 1,000 photographs and captions of the same reader never heard or seen, the
caption among 1,000 for its photograph and back (R@1, 5, 10, the median rank), beside the two-stage ear's numbers
at as many pairs (VISION.md 17:36). At the end: the same with the bags tied to other photographs (a second link
kept beside the first: chance), and, as a measure only, the caption's written words from its bag.

    READER=top SEED=0 python experiments/grounded_online_probe.py
"""
import json, os, pickle, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from organic.cortex2 import Layer2, Relay  # noqa: E402

DIR = os.path.expanduser("~/datasets/spokencoco")
READER, SEED, TEST, FIRST = os.environ.get("READER", "top"), int(os.environ.get("SEED", 0)), int(os.environ.get("TEST", 1000)), int(os.environ.get("FIRST", 1000))
MAXU, DEV = int(os.environ.get("MAXU", 0)), int(os.environ.get("DEV", 16000))
KINDS, WINDOW, BANDS, HALF, SMOOTH, K23 = 128, 8, 8, 5, 5, int(os.environ.get("K23", 1024))  # K23: sound units of each sort (2026-11-28 13:55: is the ear short of units?)
CHECKS = [int(x) for x in os.environ.get("CHECKS", "1000,2500,5000,7500").split(",")]
# (2026-11-27 19:42) LIVE (seconds; 0: off, each caption known whole as before): nothing is known of a caption before it
# is heard. Each band is set against a running mean and spread of what was heard so far, and "quiet" is under a
# tenth of the loudest moment so far, all fading over LIVE seconds; the life's captions are one stream in the order
# heard, and a test caption is heard by an ear that has just heard the first FIRST captions (VISION.md 19:42).
LIVE = float(os.environ.get("LIVE", 0))
# (2026-11-27 21:04) RELAY=circuit: the hearing relay is the circuit of interneurons with its local rule
# (organic/cortex2.py RelayCircuit, the eye's rate; its synapses change once a caption, not once every 50 views) in
# place of the matrix settled in one batch:
# born random, it learns from the first FIRST captions' frames before the life and goes on learning from every
# caption of the life; held still when the test captions are heard (VISION.md 21:05).
RELAY = os.environ.get("RELAY", "batch")
# (2026-11-28 06:33) LAYER=born: the hearing cortex itself is born with the life; nothing is heard before it. In place
# of the decorrelation of its windows worked out from 800 clips, a circuit of interneurons with the relay's local
# rule (RelayCircuit on the 64 values of a window, at the papers' rate for tens of cells); in place of 16,000
# rounds on the first captions with a rate falling on a schedule, its kinds learn from each caption once it has
# been heard, by the same winner-take-all rule with a conscience, each kind's rate falling with its own wins (as
# the kinds above it). One window a frame, at a place chosen by chance: every such window to the circuit, and to
# the kinds when its contrast is over 0.3 of the strongest so far (fading as the ear's loudest moment does; with
# LIVE off, of the caption's strongest). With RELAY=circuit the relay too hears nothing before the life
# (VISION.md 2026-11-28 06:39).
LAYER = os.environ.get("LAYER", "")
# (2026-11-28 17:09) UNITS=fly: the sound units are not prototypes claimed one stretch at a time by a single winner, but
# what the fruit fly's mushroom body has (docs/RESEARCH_STRUCTURE.md): every unit reads a few of the stretch code's
# numbers, chosen by chance and never learned (FAN of them: the fly's Kenyon cells read 6-7 of about 150 inputs, one
# in twenty-three), and one inhibitory unit that sums the whole layer and holds it down, so that a set of units
# answers a stretch, not one (GAIN 48 settles at about 7% active whatever the input's strength; the fly's is
# 5-10%). Nothing in the layer is claimed, so nothing in it can be used up or overwritten; what learns is the link.
# A stretch's bag gets each active unit's activity (VISION.md 17:10).
UNITS, FAN, GAIN = os.environ.get("UNITS", ""), float(os.environ.get("FAN", 1 / 23)), float(os.environ.get("GAIN", 48))
# (2026-11-28 18:06) DUMP=<folder>: the stretches every caption gives the sound units (the runs of two and of three, as
# the units get them) are written out in the order heard, the held-out captions' as the ear is at the end, with the
# photographs' codes: so that other designs of the sound-unit layer can be tried on the very same sound in minutes
# (experiments/units_lab.py) without hearing the life again. Nothing in the run changes.
DUMP = os.environ.get("DUMP", "")
if DUMP:
    os.makedirs(DUMP, exist_ok=True)
    dump = {"P": open(os.path.join(DUMP, "pairs.f16"), "wb"), "T": open(os.path.join(DUMP, "triples.f16"), "wb"), "n": []}
t0 = time.time()


def say(*a):
    print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)


def unit(X):
    return X / (np.linalg.norm(X, axis=-1, keepdims=True) + 1e-8)


rng = np.random.default_rng(SEED)
utts = [u for u in map(json.loads, open(os.path.join(DIR, "cochlea.jsonl"))) if u["split"] == "train" and u["rows"] >= 50]
count = {}
for u in utts:
    count[u["speaker"]] = count.get(u["speaker"], 0) + 1
who = sorted(count, key=count.get, reverse=True)[int(READER[3:] or 1) - 1] if READER.startswith("top") else READER
utts = [u for u in utts if u["speaker"] == who]
grams = np.memmap(os.path.join(DIR, "cochlea_64.f16"), np.float16, "r").reshape(-1, 64)
row_of = {i: r for r, i in enumerate(json.load(open(os.path.expanduser("~/datasets/coco_thumbs/train2017_ids.json"))))}
thumbs = np.load(os.path.expanduser("~/datasets/coco_thumbs/train2017_64.npy"), mmap_mode="r")
by_image = {}
for u in utts:
    by_image.setdefault(u["image"], []).append(u)
images = sorted(by_image)
images = [images[i] for i in rng.permutation(len(images))]
test_u = [by_image[i][int(rng.integers(len(by_image[i])))] for i in images[:TEST]]
life_u = [by_image[i][int(rng.integers(len(by_image[i])))] for i in images[TEST:]][: MAXU or None]  # one caption a photograph, in this order
say(f"reader {READER}: {len(utts)} captions of {len(images)} photographs; the life: {len(life_u)} captions, each with its photograph, once; test {len(test_u)} never heard or seen")


def raw(u):
    return np.asarray(grams[u["start"]: u["start"] + u["rows"]], np.float32)


started = {}  # LIVE: what the ear holds of the sound so far when a caption begins (mean and spread a band, the loudest moment)


def hear(g, state):
    """The bands of g against what was heard before each frame and the frame itself; the state after."""
    from scipy.signal import lfilter
    k = 0.01 / LIVE
    mu0, var0 = (g[0], np.ones(g.shape[1], np.float32)) if state is None else state[:2]
    mu = lfilter([k], [1, k - 1], g, axis=0, zi=((1 - k) * mu0)[None])[0]
    var = lfilter([k], [1, k - 1], (g - mu) ** 2, axis=0, zi=((1 - k) * var0)[None])[0]
    return ((g - mu) / (np.sqrt(var) + 1e-3)).astype(np.float32), (mu[-1].astype(np.float32), var[-1].astype(np.float32))


def loudest(env, top):
    """The loudest moment so far at each frame of env, fading; the last."""
    k, ref = 0.01 / LIVE, np.empty_like(env)
    for t, e in enumerate(env):
        top = max(float(e), top * (1 - k))
        ref[t] = top
    return ref, top


def envelope(u):
    loud = np.convolve(raw(u).sum(axis=1), np.ones(WINDOW) / WINDOW, "valid")
    return np.convolve(loud, np.ones(SMOOTH) / SMOOTH, "same")


if LIVE:
    state, states = None, []
    for u in life_u:
        states.append(state)
        started[u["uttid"]] = state
        _, (mu, var) = hear(raw(u), state)
        state = (mu, var, loudest(envelope(u), 0.0 if state is None else state[2])[1])
    states.append(state)
    for u in test_u:
        started[u["uttid"]] = states[min(FIRST, len(life_u))]
    say(f"live ear: every band against the sound so far, fading over {LIVE:g} s; nothing of a caption known before it is heard")


def gram(u):
    g = raw(u)
    if LIVE:
        return hear(g, started[u["uttid"]])[0]
    return (g - g.mean(0)) / (g.std(0) + 1e-3)  # adapted to the voice


def clip(u):
    g = gram(u)
    s = int(rng.integers(0, max(1, len(g) - 100)))
    return g[s: s + 100][..., None]


class BornLayer(Layer2):
    """The hearing cortex born with the life (LAYER=born): its windows' correlations removed by a circuit that
    learns as the sound comes, its kinds learning from every caption heard."""

    def __init__(self, *a, **k):
        from organic.cortex2 import RelayCircuit
        super().__init__(*a, **k)
        self.circuit, self.at, self.top = RelayCircuit(self.window * self.window * self.in_ch, rate=1e-3, block=50, seed=SEED), None, 0.0

    def _drive(self, x):
        from organic.cortex2 import _contrast, _windows
        import scipy.linalg as sl
        v, e = _contrast(_windows(x, self.window))
        if self.at is None:  # the circuit's settled state as one matrix, until its synapses change
            c = self.circuit
            c.code(np.zeros((1, len(c.mu)), np.float32))
            self.at = (np.ascontiguousarray(sl.cho_solve(c._A, np.eye(len(c.mu), dtype=np.float32))), c.mu.copy(), np.float32(np.sqrt(c.var)))
        inv, mu, scale = self.at
        v = ((v - mu) / scale) @ inv
        v = v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-8)
        return v @ self.W[0].T, e, [(v, e)]

    def hear(self, x):
        """Learn from a caption that has just been heard: one window a frame."""
        from organic.cortex2 import _contrast, _windows
        raw_v, _ = _contrast(_windows(x, self.window))
        _, e, ((v, _),) = self._drive(x)  # the windows as the kinds get them, with the circuit as it was
        at = rng.integers(0, v.shape[1], len(v))
        t = np.arange(len(v))
        if LIVE:
            strong, k = np.empty(len(v), bool), 0.01 / LIVE
            for i, m in enumerate(e.max(axis=1)):
                self.top = max(float(m), self.top * (1 - k))
                strong[i] = e[i, at[i]] > 0.3 * self.top
        else:
            strong = e[t, at] > 0.3 * e.max()
        W, wins = self.W[0], self.wins[0]
        for s in v[t, at][strong]:
            c = int(np.argmax(W @ s - 0.3 * (wins / (wins.mean() + 1e-8) - 1)))
            wins[c] += 1
            w = W[c] + (1.0 / (1 + wins[c] / 5)) * (s - W[c])
            W[c] = w / np.linalg.norm(w)
        self.circuit.learn(raw_v[t, at])
        self.at = None


first = life_u[:FIRST]
if LAYER == "born":
    layer, first = BornLayer(1, KINDS, WINDOW, 1, seed=SEED), []
else:  # the hearing cortex below the kinds, from the first captions' sound alone (as grounded_speech_probe.py builds it)
    layer = Layer2(1, KINDS, WINDOW, 1, seed=SEED)
    layer.settle((clip(first[i]) for i in rng.choice(len(first), min(800, len(first)), replace=False)), rng)
    for n in range(DEV):
        layer.learn(clip(first[rng.integers(len(first))]), rng, rate=0.05 * (1 - n / DEV) + 0.005)


def frames(u, learning=False):
    x = gram(u)[..., None]
    r = layer.respond(x, pooled=False)
    if learning and LAYER == "born":
        layer.hear(x)  # after its answer to this caption is taken
    b = r.shape[1] // BANDS
    codes = r[:, : BANDS * b].reshape(r.shape[0], BANDS, b, KINDS).mean(axis=2).reshape(r.shape[0], -1)
    return codes, np.convolve(raw(u).sum(axis=1), np.ones(WINDOW) / WINDOW, "valid")[: len(codes)]


if RELAY == "circuit":
    from organic.cortex2 import RelayCircuit  # noqa: E402
    relay = RelayCircuit(KINDS * BANDS, rate=1e-4, block=50, seed=SEED)

    def through(c, learning):
        X = unit(c)
        C = unit(relay.code(X))  # the caption's frames with the synapses as they were when it began
        if learning:
            relay.learn(X)  # one block a caption (about 330 frames; blocks of 50 took 2 s a caption, the settled state worked out anew each block)
        return C

    for u in first:
        through(frames(u)[0], True)
else:
    relay = Relay(0.0005).settle(np.concatenate([unit(frames(first[i])[0])[::5] for i in rng.choice(len(first), min(400, len(first)), replace=False)]))

    def through(c, learning):
        return unit((unit(c) - relay.mu) @ relay.Z)
say("hearing cortex and its relay born with the life: nothing heard before it" if LAYER == "born" else f"hearing cortex and its relay, from the first {len(first)} captions' sound")


def stretches(u, learning=False):
    c, loud = frames(u, learning)
    C = through(c, learning)
    env = np.convolve(loud, np.ones(SMOOTH) / SMOOTH, "same")
    quiet = env < 0.1 * (loudest(env, 0.0 if started[u["uttid"]] is None else started[u["uttid"]][2])[0] if LIVE else env.max())
    troughs = [t for t in range(1, len(env) - 1) if env[t] == env[max(0, t - HALF): t + HALF + 1].min()]
    cuts = sorted(set(troughs) | {t for t in range(1, len(env)) if quiet[t] != quiet[t - 1]} | {0, len(env)})
    out = []
    for a, b in zip(cuts[:-1], cuts[1:]):
        if b - a < 5 or quiet[a:b].mean() > 0.5:
            if out:
                out[-1][1] = True
            continue
        h = (a + b) // 2
        out.append([np.concatenate([unit(C[a:h].mean(0)), unit(C[h:b].mean(0))]) / np.sqrt(2), False])
    return out


class Kinds:
    def __init__(self, n, dim):
        self.U, self.wins, self.founded = np.zeros((n, dim), np.float32), np.zeros(n), 0

    def __call__(self, s, learning):
        s = np.asarray(s, np.float32)  # (2026-11-27 23:41) at double precision every match copied the kinds: 65 ms a kind, most of a run
        if learning and self.founded < len(self.U):
            self.U[self.founded], self.wins[self.founded] = s, 1
            self.founded += 1
            return self.founded - 1
        f = self.founded
        c = int(np.argmax(self.U[:f] @ s - (0.3 * (self.wins[:f] / (self.wins[:f].mean() + 1e-8) - 1) if learning else 0)))
        if learning:
            self.wins[c] += 1
            w = self.U[c] + (1.0 / (1 + self.wins[c] / 5)) * (s - self.U[c])
            self.U[c] = w / (np.linalg.norm(w) + 1e-8)
        return c

    def many(self, S):
        return np.argmax(self.U[: self.founded] @ np.asarray(S, np.float32).T, axis=0)


class Expansion:
    """A wide layer that is wired by chance and held sparse by one inhibitory unit (UNITS=fly)."""

    def __init__(self, n, dim, seed):
        r = np.random.default_rng(seed)
        self.W = (r.random((n, dim)) < FAN).astype(np.float32)
        self.founded, self.active = n, []

    def many(self, S):
        """The activity of every unit for each stretch (rows): what is left of its drive above the layer's inhibition,
        which is GAIN times the layer's mean activity (settled by a few rounds)."""
        Dr = np.asarray(S, np.float32) @ self.W.T
        # (2026-11-28 19:29) the inhibition's resting point solved exactly. Until now thirty half-steps towards it were
        # taken, which swing and end anywhere when GAIN times the share active is over about three: the runs of 17:33
        # and 18:07 (UNITS=fly) were read from that and are void (docs/VISION.md 19:29; experiments/units_lab.py).
        g = GAIN / Dr.shape[1]
        S = -np.sort(-Dr, axis=1)
        I = g * np.cumsum(S, axis=1) / (1 + g * np.arange(1, Dr.shape[1] + 1))
        k = (S > I).sum(axis=1)
        A = np.maximum(Dr - np.where(k > 0, I[np.arange(len(Dr)), np.maximum(k - 1, 0)], 0.0).astype(np.float32)[:, None], 0)
        self.active.append(float((A > 0).mean()))
        return A / (np.linalg.norm(A, axis=1, keepdims=True) + 1e-8)


D = 2 * KINDS * BANDS
pairs, triples = (Expansion(K23, 2 * D, SEED), Expansion(K23, 3 * D, SEED + 1)) if UNITS == "fly" else (Kinds(K23, 2 * D), Kinds(K23, 3 * D))
if UNITS == "grown":  # (2026-11-28 20:35) the layer whose wiring comes about by use (organic/grown.py; VISION.md 20:33)
    from organic.grown import GrownLayer
    LINKS = float(os.environ.get("LINKS", 0.25))  # the share of the code's lines a unit keeps
    pairs, triples = GrownLayer(K23, 2 * D, SEED, fan=LINKS), GrownLayer(K23, 3 * D, SEED + 1, fan=LINKS)


def bag(u, learning):
    ss = stretches(u, learning)
    v, gap = [s for s, _ in ss], [g for _, g in ss]
    out = np.zeros(2 * K23, np.float32)
    P = [np.concatenate(v[i: i + 2]) / np.sqrt(2) for i in range(len(v) - 1) if not gap[i]]
    T = [np.concatenate(v[i: i + 3]) / np.sqrt(3) for i in range(len(v) - 2) if not (gap[i] or gap[i + 1])]
    if DUMP and (learning or dump.get("test")):
        dump["P"].write(np.asarray(P, np.float16).tobytes()), dump["T"].write(np.asarray(T, np.float16).tobytes())
        dump["n"].append([len(P), len(T)])
    if UNITS == "grown":
        if P:
            out[:K23] = pairs.bag(np.stack(P), learning)
        if T:
            out[K23:] = triples.bag(np.stack(T), learning)
        return out
    if UNITS == "fly":  # a set of units answers each stretch; nothing in the layer learns
        if P:
            out[:K23] = pairs.many(np.stack(P)).sum(0)
        if T:
            out[K23:] = triples.many(np.stack(T)).sum(0)
        return out
    if learning:
        for s in P:
            out[pairs(s, True)] += 1
        for s in T:
            out[K23 + triples(s, True)] += 1
    else:
        if P and pairs.founded:
            np.add.at(out, pairs.many(np.stack(P)), 1)
        if T and triples.founded:
            np.add.at(out, K23 + triples.many(np.stack(T)), 1)
    return out


cortex = pickle.load(open(f"out/bench/cortex_ph_d_s{SEED}.pkl", "rb"))
vrelay, cortex.relay = cortex.relay, None


def see(ids):
    out = np.empty((len(ids), vrelay.Z.shape[1]), np.float32)
    for a in range(0, len(ids), 500):
        X = np.stack([cortex.whole(np.asarray(thumbs[row_of[i]], np.float32) / 255, 4) for i in ids[a: a + 500]])
        out[a: a + 500] = unit((X - vrelay.mu) @ vrelay.Z)
    return out


V_life, V_test = see([u["image"] for u in life_u]), see([u["image"] for u in test_u])
del cortex
say("the photographs' codes")
rec = lambda r: " ".join(f"R@{k} {np.mean(r < k):.3f}" for k in (1, 5, 10))  # noqa: E731


def read(M, mean, name):
    Bt = np.stack([bag(u, False) for u in test_u])
    S = unit(unit(Bt - mean) @ M) @ V_test.T
    r_cap, r_img = (S > np.diag(S)[:, None]).sum(1), (S > np.diag(S)[None, :]).sum(0)
    say(f"{name}: photograph -> its caption among {len(test_u)}: {rec(r_img)}; caption -> its photograph: {rec(r_cap)}; median rank {np.median(r_img) + 1:.0f} / {np.median(r_cap) + 1:.0f}")
    return Bt


M, M_other = np.zeros((2 * K23, V_life.shape[1]), np.float32), np.zeros((2 * K23, V_life.shape[1]), np.float32)
mean, heard = np.zeros(2 * K23, np.float32), np.zeros((len(life_u), 2 * K23), np.float32)
other = rng.permutation(len(life_u))  # for the control link: each bag tied to another caption's photograph
for n, u in enumerate(life_u, 1):
    b = bag(u, True)
    heard[n - 1] = b
    mean += (b - mean) / n
    x = unit(b - mean)
    M += x[:, None] * V_life[n - 1][None, :]
    M_other += x[:, None] * V_life[other[n - 1]][None, :]
    if n in CHECKS or n == len(life_u):
        read(M, mean, f"after {n} captions (kinds founded {getattr(pairs, 'founded', K23)} + {getattr(triples, 'founded', K23)})")
        if LAYER == "born":  # does the hearing cortex come to rest? each kind against itself at the last reading
            now = layer.W[0].copy()
            if n != CHECKS[0]:
                cs = np.sort((now * last_W).sum(1))
                say(f"the hearing cortex's kinds against themselves at the last reading (cosine): lowest tenth {cs[len(cs) // 10]:.2f}, median {np.median(cs):.2f}; wins a kind {layer.wins[0].min():.0f} to {layer.wins[0].max():.0f}")
            last_W = now
        if RELAY == "circuit":  # (2026-11-28) is the circuit still settling? its evenness on held-out sound along the life
            Ce = np.concatenate([through(frames(u)[0], False)[::5] for u in test_u[:200]])
            de = np.clip(np.linalg.eigvalsh(np.cov(Ce.T.astype(np.float64))), 0, None)
            say(f"the circuit's code on held-out sound after {n} captions: participation ratio {de.sum() ** 2 / (de * de).sum():.0f} of {Ce.shape[1]}")
Bt = read(M_other, mean, "the bags tied to other photographs (the control)")
if DUMP:  # the held-out captions' stretches, as the ear is now; then the counts and the photographs' codes
    dump["test"] = True
    for u in test_u:
        bag(u, False)
    dump["P"].close(), dump["T"].close()
    np.savez(os.path.join(DUMP, "index.npz"), n=np.asarray(dump["n"]), life=len(life_u), V_life=V_life.astype(np.float16), V_test=V_test.astype(np.float16), dims=np.asarray([2 * D, 3 * D]))
    say(f"the stretches written to {DUMP}: {len(dump['n'])} captions")
if UNITS == "grown":
    for name, L in (("pairs", pairs), ("triples", triples)):
        say(f"the grown layer ({name}): " + "; ".join(f"{k} {v:.4g}" for k, v in L.state().items()))
    sys.exit(0)  # the measures below read the prototypes
if UNITS == "fly":
    say(f"the share of units active for a stretch: median {np.median(pairs.active):.3f} (pairs), {np.median(triples.active):.3f} (triples); 5th to 95th percentile {np.percentile(pairs.active, 5):.3f}-{np.percentile(pairs.active, 95):.3f}")
    sys.exit(0)  # the measures below read the prototypes
pickle.dump({"layer": layer, "relay": relay, "pairs": (pairs.U, pairs.wins, pairs.founded), "triples": (triples.U, triples.wins, triples.founded), "M": M, "mean": mean},
            open(f"out/bench/grounded_online_ear_s{SEED}_r{READER}{f'_live{LIVE:g}' if LIVE else ''}{'_circuit' if RELAY == 'circuit' else ''}{'_layerborn' if LAYER == 'born' else ''}{f'_k{K23}' if K23 != 1024 else ''}.pkl", "wb"))

# a measure only: the caption's written words from its bag (ridge from the bags as they were heard, to the words)
vocab = {}
for u in life_u:
    for w in set(u["text"].split()):
        vocab[w] = vocab.get(w, 0) + 1
vocab = {w: k for k, w in enumerate(sorted(w for w, c in vocab.items() if c >= 5))}


def words(us):
    W = np.zeros((len(us), len(vocab)), np.float32)
    for i, u in enumerate(us):
        for w in u["text"].split():
            if w in vocab:
                W[i, vocab[w]] += 1
    return W


Wa, Wt = words(life_u), words(test_u)
mw, Bc = Wa.mean(0), unit(heard - mean)
G = (Bc.T @ Bc).astype(np.float64)
P = unit(Bt - mean) @ np.linalg.solve(G + 1.0 * (np.trace(G) / len(G)) * np.eye(len(G)), Bc.T @ (Wa - mw)).astype(np.float32)
Sw = unit(P) @ unit(Wt - mw).T
r_w = (Sw > np.diag(Sw)[:, None]).sum(1)
nt = (Wt > 0).sum(0)
cor = lambda lo, hi: np.median([np.corrcoef(P[:, k], Wt[:, k] > 0)[0, 1] for k in np.nonzero((nt >= lo) & (nt < hi))[0]])  # noqa: E731
say(f"the caption's own written words from its bag (bags as heard along the life, kinds as they ended): {rec(r_w)}, median rank {np.median(r_w) + 1:.0f}; "
    f"words heard (correlation median), said in 30+ / 15-29 / 8-14 / 4-7 of the test captions: {cor(30, 10**6):.2f} / {cor(15, 30):.2f} / {cor(8, 15):.2f} / {cor(4, 8):.2f}")
# how evenly the relay's code uses its directions on sound never heard (participation ratio; the batch relays gave 570-643 of 1,024, VISION.md 18:34)
Ct = np.concatenate([through(frames(u)[0], False)[::5] for u in test_u[:300]])
d = np.clip(np.linalg.eigvalsh(np.cov(Ct.T.astype(np.float64))), 0, None)
say(f"the hearing relay ({RELAY}) on held-out sound: participation ratio {d.sum() ** 2 / (d * d).sum():.0f} of {Ct.shape[1]}")
