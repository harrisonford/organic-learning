"""Exams of a saved developing brain (out/develop/<TAG>.pkl), read only (2026-11-30; docs/SCALE.md section 9).

On the strangers' single words (as experiments/develop_life.py), for the front and every area (and the joining area of
a Joined brain), each word's mean activity:
- **word across speakers** (as in the life): A and X the same word by two strangers, B another word by A's speaker;
- **speaker**: A and X two different words by one stranger, B a third word by another stranger: does the code tell the
  voice? (A code that keeps the voice and loses the word does well here and badly on the first.)
Chance 0.5 for both; errors given. The representations are kept on the GPU when there is one.

How each word is heard (MODE). In the life the traces are never empty, so emptying them before a word (MODE=empty: the
first version, and the in-life checks of the first ladder) puts the higher areas, whose inputs reach 0.6 and 1.2 s back,
in a state they never lived. MODE=quiet (13:17): every word after the same 1.5 s of the room's quiet (the mean of the
first tenth of a second of 500 captions); but 1.5 s of quiet is rare in the life too, and it moves the bands' running
mean (the front's ABX went from 0.34 to 0.23 with it). **MODE=context (13:21, the default)**: the word in its own
caption, the caption's sound before it (up to WARM = 1.5 s) heard first from emptied traces, the bands' mean as the life
left it; each area's activity summed over the word's moments only. This is how words come in the life (inside
sentences), and it is the open problem of finding a word inside a sentence.

    TAG=ladder_4096_s0 python experiments/develop_exam.py

Out: a line in out/bench/develop_exam.jsonl.
"""
import json, os, pickle, sys, time
import numpy as np
sys.path.insert(0, os.getcwd())
from organic.develop import Joined, StretchPath, moment_state, put_moment_state, to_host  # noqa: E402

E = os.environ.get
TAG, TOKENS, N, MIN_TOK = E("TAG"), int(E("TOKENS", 1500)), int(E("ABX_N", 6000)), int(E("MIN_TOK", 8))
C = 10
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
brain = pickle.load(open(f"out/develop/{TAG}.pkl", "rb"))
joined = isinstance(brain, Joined)
stretch = isinstance(brain, StretchPath)  # (13:34) areas 2-4 answer once a stretch: summed over the stretches whose middle is in the word
sp = brain.sound if joined else brain
xp = sp.xp

D = os.path.expanduser("~/datasets/spokencoco")
grams = np.memmap(os.path.join(D, "cochlea_64.f16"), np.float16, "r").reshape(-1, 64)
POOL = int(E("POOL", 24016))  # the index's first lines only (it grows while the cutter runs): the same words for every exam
words = [json.loads(l) for i, l in enumerate(open(os.path.join(D, "words", "index.jsonl"))) if i < POOL]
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

MODE, WARM = E("MODE", "context"), float(E("WARM", 1.5))
QUIET = MODE == "quiet"
idx_q = rng.choice(len(at), 500, replace=False)
starts = sorted(at.values())
quiet = np.mean([np.asarray(grams[starts[i][0]: starts[i][0] + 10], np.float32) for i in idx_q], axis=(0, 1))
if QUIET:
    for tr in [sp.front] + sp.traces + ([brain.top_trace] if joined else []):
        tr.now[:] = 0
        tr.ring[:] = 0
    for c in range(15):
        brain.step(np.repeat(quiet[None], C, 0), learning=False) if not joined else brain.step(np.repeat(quiet[None], C, 0), sight=None, learning=False)
    after_quiet = moment_state(brain)
DRIVE = E("DRIVE", "0") == "1"  # (14:31) read each area's drive before the competition instead of its activity
if DRIVE:
    for a in sp.areas + ([brain.join] if joined else []):
        a.keep_drive = True
names = ["front"] + [f"area{i + 1}" for i in range(len(sp.areas))] + (["join"] if joined else [])
dims = [sp.front.ring.shape[1] * len(sp.front.lags)] + [a.n for a in sp.areas] + ([brain.join.n] if joined else [])
reps = [xp.zeros((len(toks), d), xp.float32) for d in dims]
mean0 = sp.mean.copy()  # the bands' running mean as the life left it
for k, t in enumerate(toks):
    s0, n = at[t["uttid"]]
    a, b = s0 + int(round(t["start"] * 100)), s0 + int(round(t["end"] * 100))
    L = max(3, b - a)
    pre = 0
    if MODE == "context":  # the caption's own sound before the word, up to WARM seconds, from emptied traces
        pre = min(a - s0, int(WARM * 100)) // C * C
    m = -(-(pre + L + (20 if stretch else 0)) // C) * C  # a stretch closes some moments after it ends
    fr = np.asarray(grams[a - pre: min(a - pre + m, s0 + n)], np.float32)
    if len(fr) < m:
        fr = np.concatenate([fr, np.repeat(fr[-1:], m - len(fr), 0)])
    if MODE == "quiet":
        put_moment_state(brain, after_quiet)
    else:
        for tr in [sp.front] + sp.traces + ([brain.top_trace] if joined else []):
            tr.now[:] = 0
            tr.ring[:] = 0
        sp.mean[:] = mean0
        if stretch:
            brain.reset()
    for c in range(0, m, C):
        lo, hi = max(0, pre - c), min(C, pre + L - c)  # the moments of this chunk that are the word's
        out = brain.step(fr[c: c + C], sight=None, learning=False) if joined else brain.step(fr[c: c + C], learning=False)
        if stretch:
            out, closed = out
            for mm, a2, a3, a4, _x, *drives in closed:
                if pre <= mm < pre + L:
                    for i, A in ((2, a2), (3, a3), (4, a4)):
                        if DRIVE and drives:
                            A = drives[0][i - 2]
                        if A is not None:
                            reps[i][k] += A
            out = [sp.areas[0].last_drive if DRIVE else out]
        if hi <= lo:
            continue
        reps[0][k] += sp.last_front[lo:hi].sum(0)
        if DRIVE and not stretch:
            out = [a.last_drive for a in sp.areas] + ([brain.join.last_drive] if joined else [])
        for i, A in enumerate(out):
            reps[i + 1][k] += A[lo:hi].sum(0)
say("represented")


def abx(R, trip):
    R = R / (xp.linalg.norm(R, axis=1, keepdims=True) + 1e-8)
    T, err = xp.asarray(trip), 0.0
    for i in range(0, len(T), 500):  # in parts: 6,000 triplets of an area of 65,536 units is 1.6 GB at once
        t = T[i: i + 500]
        dax = 1 - (R[t[:, 0]] * R[t[:, 2]]).sum(1)
        dbx = 1 - (R[t[:, 1]] * R[t[:, 2]]).sum(1)
        err += float(to_host(((dax > dbx) + 0.5 * (dax == dbx)).sum()))
    return err / len(T)


res = {k: {nm: round(abx(R, v), 4) for nm, R in zip(names, reps)} for k, v in TRIP.items()}
rec = {"tag": TAG, "mode": MODE, "drive": DRIVE, "moments": int(sp.areas[0].moments), "synapses": int(brain.synapses()), **res}
open("out/bench/develop_exam.jsonl", "a").write(json.dumps(rec) + "\n")
for k, v in res.items():
    say(f"{k:12s} " + "  ".join(f"{nm} {x:.3f}" for nm, x in v.items()))
