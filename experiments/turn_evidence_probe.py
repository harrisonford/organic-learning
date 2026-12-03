"""How far the best word form stands out after a word ends, against after noise (2026-12-01 11:02; for the turn's
urgency, docs/RESEARCH_ATTENTION_CHANNELS.md candidate 4: a fast turn when a heard word stands out, not on noise).

The hosted brain (a copy, not learning), the page's ear; strangers' words alone and 1 s pieces of the noise bench's
backgrounds, each followed by quiet; 0.3, 0.6 and 1.0 s after the sound ends, the word forms are asked what is in mind
(organic/word_forms.py `choose` on `mind_trace`, as the turn does): how far the best stands out, and for the words
whether it is the word said. Out: the stand's percentiles for noise and for words, and the share of words typed right
above each noise percentile.

    FLOOR_K=2.5 python experiments/turn_evidence_probe.py
"""
import json, os, shutil, sys
import numpy as np
sys.path.insert(0, os.getcwd())
sys.argv = [sys.argv[0]]
E = os.environ.get
os.environ.setdefault("SEC", "20")
import experiments.page_noise_bench as nb  # noqa: E402  (builds the brain, the ear and the backgrounds; its own run prints one line)

b, le, SR = nb.b, nb.le, nb.SR
quiet = lambda s: 0.01 * nb.coloured(int(s * SR), 1)  # noqa: E731


def stands_after(x):
    out = []
    for row in le.hear(np.concatenate([x, quiet(1.2)])):
        b.step(None, np.asarray(row, np.float32))
    # the after-times are read from one pass: re-run with checkpoints
    return out


def probe(x):
    res = {}
    rows = list(le.hear(x))
    for row in rows:
        b.step(None, np.asarray(row, np.float32))
    t = 0.0
    for row in le.hear(quiet(1.2)):
        b.step(None, np.asarray(row, np.float32))
        t += 0.01
        for mark in (0.3, 0.6, 1.0):
            if abs(t - mark) < 0.005:
                mt = getattr(b, "mind_trace", None)
                q = None if mt is None else np.where(mt > 0.02, mt, 0).astype(np.float32)
                form, stand = b.word_forms.choose(sound_trace=q, sight=None)
                res[mark] = (form, stand)
    return res


r = np.random.default_rng(5)
noise = {}
for name, x in (("room", nb.room), ("fan", nb.fan), ("keys", nb.keys)):
    for k in range(10):
        a = int(r.integers(0, len(x) - SR))
        noise.setdefault(name, []).append(probe(x[a: a + SR]))
        nb.hear(quiet(2.0))
words = []
st = [w for w in nb.strangers if os.path.exists(nb.path(w))]
for w in [st[i] for i in r.choice(len(st), int(E("WORDS", 60)), replace=False)]:
    res = probe(0.3 * nb.wav(nb.path(w)))
    words.append((w["word"], res))
    nb.hear(quiet(2.0))
for mark in (0.3, 0.6, 1.0):
    ns = np.array([p[mark][1] for v in noise.values() for p in v if mark in p])
    ws = np.array([p[mark][1] for _, p in words if mark in p])
    right = np.array([p[mark][0] == word for word, p in words if mark in p])
    line = [f"{mark:.1f} s after: noise stand p50 {np.percentile(ns, 50):.2f} p95 {np.percentile(ns, 95):.2f} max {ns.max():.2f}; words p50 {np.percentile(ws, 50):.2f}"]
    for pc in (90, 95, 100):
        bound = np.percentile(ns, pc)
        above = ws > bound
        line.append(f"above noise p{pc} ({bound:.2f}): words {above.mean():.2f}, of them right {right[above].mean() if above.any() else 0:.2f}")
    print("; ".join(line), flush=True)
print(f"words right at 1.0 s whatever the stand: {np.mean([p[1.0][0] == w for w, p in words if 1.0 in p]):.2f}")
