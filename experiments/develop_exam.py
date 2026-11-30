"""Exams of a saved developing brain (out/develop/<TAG>.pkl), read only (2026-11-30; docs/SCALE.md section 9).

On the strangers' single words (as experiments/develop_life.py), for the front and every area (and the joining area of
a Joined brain), each word's mean activity:
- **word across speakers** (as in the life): A and X the same word by two strangers, B another word by A's speaker;
- **speaker**: A and X two different words by one stranger, B a third word by another stranger: does the code tell the
  voice? (A code that keeps the voice and loses the word does well here and badly on the first.)
Chance 0.5 for both; errors given. The representations are kept on the GPU when there is one.

    TAG=ladder_4096_s0 python experiments/develop_exam.py

Out: a line in out/bench/develop_exam.jsonl.
"""
import json, os, pickle, sys, time
import numpy as np
sys.path.insert(0, os.getcwd())
from organic.develop import Joined, to_host  # noqa: E402

E = os.environ.get
TAG, TOKENS, N, MIN_TOK = E("TAG"), int(E("TOKENS", 1500)), int(E("ABX_N", 6000)), int(E("MIN_TOK", 8))
C = 10
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
brain = pickle.load(open(f"out/develop/{TAG}.pkl", "rb"))
joined = isinstance(brain, Joined)
sp = brain.sound if joined else brain
xp = sp.xp

D = os.path.expanduser("~/datasets/spokencoco")
grams = np.memmap(os.path.join(D, "cochlea_64.f16"), np.float16, "r").reshape(-1, 64)
words = [json.loads(l) for l in open(os.path.join(D, "words", "index.jsonl"))]
need = {w["uttid"] for w in words if w["role"] == "stranger"}
at = {}
for l in open(os.path.join(D, "cochlea.jsonl")):
    if '"uttid"' in l:
        u = json.loads(l)
        if u["uttid"] in need:
            at[u["uttid"]] = (u["start"], u["rows"])
rng = np.random.default_rng(0)
by_word = {}
for w in words:
    if w["role"] == "stranger" and w["uttid"] in at:
        by_word.setdefault(w["word"], []).append(w)
toks = [t for ws in by_word.values() if len(ws) >= MIN_TOK for t in ws]
if len(toks) > TOKENS:
    toks = [toks[i] for i in sorted(rng.choice(len(toks), TOKENS, replace=False))]
word_of = np.array([t["word"] for t in toks])
spk_of = np.array([t["speaker"] for t in toks])


def triplets(kind):
    r, out = np.random.default_rng(1), []
    for _ in range(N * 40):
        if len(out) >= N:
            break
        a = int(r.integers(len(toks)))
        same_w, same_s = word_of == word_of[a], spk_of == spk_of[a]
        if kind == "word_across":
            xs, bs = np.nonzero(same_w & ~same_s)[0], np.nonzero(~same_w & same_s)[0]
        else:  # speaker
            xs = np.nonzero(same_s & ~same_w)[0]
            if not len(xs):
                continue
            x = int(r.choice(xs))
            bs = np.nonzero(~same_s & (word_of != word_of[a]) & (word_of != word_of[x]))[0]
            if len(bs):
                out.append((a, int(r.choice(bs)), x))
            continue
        if len(xs) and len(bs):
            out.append((a, int(r.choice(bs)), int(r.choice(xs))))
    return np.array(out)


TRIP = {k: triplets(k) for k in ("word_across", "speaker")}  # (each stranger says each word once: no "within")
say(f"{TAG}: {len(toks)} strangers' words ({len(set(word_of))} words, {len(set(spk_of))} speakers); triplets "
    + ", ".join(f"{k} {len(v)}" for k, v in TRIP.items()))

names = ["front"] + [f"area{i + 1}" for i in range(len(sp.areas))] + (["join"] if joined else [])
dims = [sp.front.ring.shape[1] * len(sp.front.lags)] + [a.n for a in sp.areas] + ([brain.join.n] if joined else [])
reps = [xp.zeros((len(toks), d), xp.float32) for d in dims]
for k, t in enumerate(toks):
    s0, n = at[t["uttid"]]
    a, b = s0 + int(round(t["start"] * 100)), s0 + int(round(t["end"] * 100))
    L = max(3, b - a)
    m = -(-L // C) * C
    fr = np.asarray(grams[a: min(a + m, s0 + n)], np.float32)
    if len(fr) < m:
        fr = np.concatenate([fr, np.repeat(fr[-1:], m - len(fr), 0)])
    for tr in [sp.front] + sp.traces + ([brain.top_trace] if joined else []):
        tr.now[:] = 0
        tr.ring[:] = 0
    for c in range(0, m, C):
        valid = min(C, L - c)
        if valid <= 0:
            break
        out = brain.step(fr[c: c + C], sight=None, learning=False) if joined else brain.step(fr[c: c + C], learning=False)
        reps[0][k] += sp.last_front[:valid].sum(0)
        for i, A in enumerate(out):
            reps[i + 1][k] += A[:valid].sum(0)
say("represented")


def abx(R, trip):
    R = R / (xp.linalg.norm(R, axis=1, keepdims=True) + 1e-8)
    T = xp.asarray(trip)
    dax = 1 - (R[T[:, 0]] * R[T[:, 2]]).sum(1)
    dbx = 1 - (R[T[:, 1]] * R[T[:, 2]]).sum(1)
    return float(to_host(xp.mean((dax > dbx) + 0.5 * (dax == dbx))))


res = {k: {nm: round(abx(R, v), 4) for nm, R in zip(names, reps)} for k, v in TRIP.items()}
rec = {"tag": TAG, "moments": int(sp.areas[0].moments), "synapses": int(brain.synapses()), **res}
open("out/bench/develop_exam.jsonl", "a").write(json.dumps(rec) + "\n")
for k, v in res.items():
    say(f"{k:12s} " + "  ".join(f"{nm} {x:.3f}" for nm, x in v.items()))
