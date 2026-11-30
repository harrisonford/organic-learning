"""A developing sound path lives through spoken captions; at birth and along the life, how well each of its areas
tells a word from another word across voices it never heard (2026-11-30; docs/SCALE.md sections 7 and 9).

The life: SpokenCOCO's captions (train split, every speaker except the strangers kept apart for exams), one after
another in a seeded order, through organic/develop.py's SoundPath, 100 moments a second, for HOURS of speech.

The measure (read only; the life is not changed by it): ABX discrimination across speakers on the strangers' single
words cut from their captions (experiments/world/cut_words.py, role "stranger": 227 speakers who never raise a brain).
A and X are the same word said by two different strangers, B a different word said by A's speaker: an error when X is
nearer to B than to A (cosine of each area's mean activity over the word; ties count half). Chance is 0.5. This is the
infants' measure of telling sounds apart (and the Zero Resource Speech Challenge's), it needs no read-out learned on top,
and it can be asked of every area and of the cochlea's front itself (the "front" row). The path's traces are emptied
before each word; its running mean of the bands is kept.

    SIZES=4096,4096,4096,4096 FAN=128 HOURS=2 CHECK=0.5 GPU=1 TAG=dev4k python experiments/develop_life.py

Out: out/bench/develop_<TAG>.jsonl (a line at each check) and out/develop/<TAG>.pkl (the brain at the end).
"""
import json, os, pickle, sys, time
import numpy as np
sys.path.insert(0, os.getcwd())
from organic.develop import SoundPath, StretchPath, backend, to_host  # noqa: E402

E = os.environ.get
SIZES = tuple(int(x) for x in E("SIZES", "4096,4096,4096,4096").split(","))
FAN, HOURS, CHECK, SEED = int(E("FAN", 128)), float(E("HOURS", 2)), float(E("CHECK", 0.5)), int(E("SEED", 0))
GPU, GATE, TAG = E("GPU", "1") == "1", E("GATE", "1") == "1", E("TAG", "dev")
ADAPT, ADAPT_TAU = float(E("ADAPT", 0)), float(E("ADAPT_TAU", 1.5))  # (13:06) adaptation in every area
TOKENS, ABX_N, MIN_TOK = int(E("TOKENS", 1200)), int(E("ABX_N", 6000)), int(E("MIN_TOK", 8))
C = 10
xp = backend(GPU)
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:7.0f}s]", *a, flush=True)  # noqa: E731

D = os.path.expanduser("~/datasets/spokencoco")
grams = np.memmap(os.path.join(D, "cochlea_64.f16"), np.float16, "r").reshape(-1, 64)
words = [json.loads(l) for l in open(os.path.join(D, "words", "index.jsonl"))]
strangers = {w["speaker"] for w in words if w["role"] == "stranger"}
need = {w["uttid"] for w in words if w["role"] == "stranger"}
caps, at = [], {}  # training captions (start row, rows); where the strangers' captions start
for l in open(os.path.join(D, "cochlea.jsonl")):
    u = json.loads(l)
    if u["uttid"] in need:
        at[u["uttid"]] = (u["start"], u["rows"])
    elif u["split"] == "train" and u["speaker"] not in strangers:
        caps.append((u["start"], u["rows"]))
caps = np.array(caps, np.int64)
rng = np.random.default_rng(SEED)
rng.shuffle(caps)
say(f"{len(caps):,} training captions ({caps[:, 1].sum() / 360000:.0f} hours); sizes {SIZES}, fan {FAN}, {'GPU' if GPU else 'CPU'}, gate {GATE}")

# ---- the exam's words: strangers' tokens of words said by enough of them
by_word = {}
for w in words:
    if w["role"] == "stranger" and w["uttid"] in at:
        by_word.setdefault(w["word"], []).append(w)
toks = [t for ws in by_word.values() if len(ws) >= MIN_TOK for t in ws]
if len(toks) > TOKENS:
    toks = [toks[i] for i in sorted(rng.choice(len(toks), TOKENS, replace=False))]
spans = []
for t in toks:
    s0, n = at[t["uttid"]]
    a, b = s0 + int(round(t["start"] * 100)), s0 + int(round(t["end"] * 100))
    spans.append((a, max(a + 3, b), s0 + n))
word_of = np.array([t["word"] for t in toks])
spk_of = np.array([t["speaker"] for t in toks])
trip = []  # (A, B, X): A and X the same word by different speakers; B another word by A's speaker
r2 = np.random.default_rng(1)
for _ in range(ABX_N * 20):
    if len(trip) >= ABX_N:
        break
    a = int(r2.integers(len(toks)))
    xs = np.nonzero((word_of == word_of[a]) & (spk_of != spk_of[a]))[0]
    bs = np.nonzero((word_of != word_of[a]) & (spk_of == spk_of[a]))[0]
    if len(xs) and len(bs):
        trip.append((a, int(r2.choice(bs)), int(r2.choice(xs))))
trip = np.array(trip)
say(f"exam: {len(toks)} strangers' words ({len(set(word_of))} words, {len(set(spk_of))} speakers), {len(trip)} triplets")


def abx(R):  # on the GPU when there is one (an area of 65,536 units for 1,200 words is 315 MB)
    R = R / (xp.linalg.norm(R, axis=1, keepdims=True) + 1e-8)
    T, err = xp.asarray(trip), 0.0
    for i in range(0, len(T), 500):  # in parts: 6,000 triplets of an area of 65,536 units is 1.6 GB at once
        t = T[i: i + 500]
        dax = 1 - (R[t[:, 0]] * R[t[:, 2]]).sum(1)
        dbx = 1 - (R[t[:, 1]] * R[t[:, 2]]).sum(1)
        err += float(to_host(((dax > dbx) + 0.5 * (dax == dbx)).sum()))
    return err / len(T)


def exam(path):
    reps = [xp.zeros((len(toks), path.front.ring.shape[1] * len(path.front.lags)), xp.float32)] + [xp.zeros((len(toks), a.n), xp.float32) for a in path.areas]
    keep_front = path.front.ring.copy(), path.front.t
    for k, (a, b, end) in enumerate(spans):
        L = b - a
        m = -(-L // C) * C
        fr = np.asarray(grams[a: min(a + m, end)], np.float32)
        if len(fr) < m:
            fr = np.concatenate([fr, np.repeat(fr[-1:], m - len(fr), 0)])
        for tr in [path.front] + path.traces:
            tr.now[:] = 0
            tr.ring[:] = 0
        sums = [0.0] * (1 + len(path.areas))
        for c in range(0, m, C):
            # the front's input to the first area, then each area (no learning)
            out = path.step(fr[c: c + C], learning=False)
            valid = min(C, L - c)
            if valid <= 0:
                break
            sums[0] = sums[0] + path.last_front[:valid].sum(0)
            for i, A in enumerate(out):
                sums[i + 1] = sums[i + 1] + A[:valid].sum(0)
        for i, s in enumerate(sums):
            reps[i][k] = s
    path.front.ring[:], path.front.t = keep_front
    return [abx(R) for R in reps]


PATHWAY = E("PATHWAY", "traces")  # (13:34) "stretch": organic/develop.py StretchPath (syllable-like stretches, runs of two and three)
GAIN_UP = float(E("GAIN_UP", 0)) or None  # (14:45) the stretch areas' inhibition (StretchPath gain_up)
path = (StretchPath(sizes=SIZES, fan=FAN, seed=SEED, gate=GATE, adapt=ADAPT, adapt_tau=ADAPT_TAU, gain_up=GAIN_UP, xp=xp) if PATHWAY == "stretch"
        else SoundPath(sizes=SIZES, fan=FAN, seed=SEED, gate=GATE, adapt=ADAPT, adapt_tau=ADAPT_TAU, xp=xp))
os.makedirs("out/develop", exist_ok=True)
out = open(f"out/bench/develop_{TAG}.jsonl", "a")


def check(hours, speed):
    e = exam(path)
    rec = {"tag": TAG, "hours": round(hours, 3), "sizes": SIZES, "fan": FAN, "gate": GATE, "seed": SEED, "adapt": ADAPT,
           "synapses": path.synapses(), "abx_front": round(e[0], 4), "abx": [round(x, 4) for x in e[1:]],
           "moments_per_s": round(speed, 1), "areas": [a.state() for a in path.areas]}
    if GPU:
        rec["gpu_mb"] = int(xp.get_default_memory_pool().used_bytes() // 2**20)
    out.write(json.dumps(rec) + "\n")
    out.flush()
    say(f"{hours:.2f} h: ABX error front {e[0]:.3f}, areas {' '.join(f'{x:.3f}' for x in e[1:])}; synapses {rec['synapses']:,}; "
        f"{speed / 100:.2f} x the clock; settled {[a.state()['settled share of activity'] for a in path.areas]}")


pickle.dump(path, open(f"out/develop/{TAG}_birth.pkl", "wb"))  # (13:31) for the offline exam of the brain at birth
if CHECK < HOURS:
    check(0.0, 0.0)
moments, next_check, buf, ci = 0, CHECK, np.zeros((0, 64), np.float32), 0
tw, mw = time.time(), 0
while moments < HOURS * 360000:
    while len(buf) < C:
        s0, n = caps[ci % len(caps)]
        ci += 1
        buf = np.concatenate([buf, np.asarray(grams[s0: s0 + n], np.float32)])
    path.step(buf[:C])
    buf = buf[C:]
    moments += C
    if moments >= next_check * 360000:
        speed = (moments - mw) / (time.time() - tw)
        check(moments / 360000, speed)
        next_check += CHECK
        tw, mw = time.time(), moments
pickle.dump(path, open(f"out/develop/{TAG}.pkl", "wb"))
say(f"END {TAG}: {moments / 360000:.2f} hours lived, {ci:,} captions")
