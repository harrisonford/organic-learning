"""Does the order of sounds leave something in links between sound units? (2026-11-28 22:07; docs/VISION.md 22:07;
docs/RESEARCH_SEQUENCES.md step 1; docs/RESEARCH_HOMEOSTASIS.md C: no reader in the brain is a flat sum over a word.)

The first step of the path from association to words: ordered links. On the stretches a one-pass run wrote out
(DUMP of experiments/grounded_online_probe.py; experiments/units_lab.py), single stretches (not the runs of two and
three the ear's units read) go to a layer of units whose wiring comes about by use (organic/grown.py). Between
those units a link grows by Hebb's rule from the units that answered the stretch before to the units that answer
this one: asymmetric, one stretch back, nothing else. Beside it, as controls learned in the same pass from the same
layer: the same rule with "the stretch before" replaced by another stretch of the same caption at chance (what
merely goes together in a caption: the voice, the topic, the layer's habits), and no link at all (how often each
unit answers).

Read on the held-out captions, nothing learning: for every stretch that follows another without a gap, where the
unit that answers it most stands among all units when they are ranked by what the links from the stretch before
say (median place, and how often among the first ten), for the ordered links, the chance-partner links and bare
frequency. An observation, not a target.

    DUMP=out/bench/stretches_top2_s0 python experiments/order_lab.py
"""
import os, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from organic.grown import GrownLayer  # noqa: E402

DUMP, SEED, MAXU, N = os.environ.get("DUMP", "out/bench/stretches_top2_s0"), int(os.environ.get("SEED", 0)), int(os.environ.get("MAXU", 0)), int(os.environ.get("N", 1024))
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731

z = np.load(os.path.join(DUMP, "index.npz"))
n, LIFE, DP = z["n"], int(z["life"]), int(z["dims"][0])
D = DP // 2
Pm = np.memmap(os.path.join(DUMP, "pairs.f16"), np.float16, "r").reshape(-1, DP)
off = np.concatenate([[0], np.cumsum(n[:, 0])])


def runs(c):
    """A caption's single stretches, as runs without a gap (a run of two that begins where the last ended goes on)."""
    P = np.asarray(Pm[off[c]: off[c + 1]], np.float32) * np.sqrt(2)
    out = []
    for i, p in enumerate(P):
        if i and np.allclose(p[:D], P[i - 1][D:], atol=1e-3):
            out[-1].append(p[D:])
        else:
            out.append([p[:D], p[D:]])
    return out


layer = GrownLayer(N, D, SEED)
L_order, L_chance, freq = np.zeros((N, N), np.float32), np.zeros((N, N), np.float32), np.zeros(N, np.float32)
L_two = np.zeros((N, N), np.float32)  # (2026-11-28 22:30) from the stretch two back, by the same rule
rng = np.random.default_rng(SEED + 7)


def dense(act, how):
    a = np.zeros(N, np.float32)
    a[act] = how
    return a


def read(name):
    place = {"ordered links": [], "ordered, one and two back": [], "chance-partner links": [], "frequency": []}
    rows = lambda L: L / (L.sum(axis=1, keepdims=True) + 1e-8)  # noqa: E731  (what follows a unit, as shares)
    Ro, Rc, R2, f = rows(L_order), rows(L_chance), rows(L_two), freq / (freq.sum() + 1e-8)
    for c in range(LIFE, len(n)):
        for run in runs(c):
            A = [dense(*layer.one(s, False)) for s in run]
            for t, (prev, now) in enumerate(zip(A[:-1], A[1:])):
                if not prev.any() or not now.any():
                    continue
                j = int(np.argmax(now))
                both = prev @ Ro + (A[t - 1] @ R2 if t else 0)
                for key, score in (("ordered links", prev @ Ro), ("ordered, one and two back", both), ("chance-partner links", prev @ Rc), ("frequency", f)):
                    place[key].append(int((score > score[j]).sum()))
    say(f"{name}: where the unit that answers a stretch stands among {N}, told from the stretch before ({len(place['frequency'])} steps on held-out captions): "
        + "; ".join(f"{k}: median place {np.median(v) + 1:.0f}, among the first ten {np.mean(np.asarray(v) < 10):.3f}" for k, v in place.items()))


last = min(LIFE, MAXU or LIFE)
say(f"{N} units for single stretches of {D} numbers; {last} captions of the life, {len(n) - LIFE} held out")
for c in range(last):
    R = runs(c)
    A = [[dense(*layer.one(s, True)) for s in run] for run in R]
    flat = [a for run in A for a in run]
    at = 0
    for run in A:
        for t, (prev, now) in enumerate(zip(run[:-1], run[1:])):
            L_order += prev[:, None] * now[None, :]
            if t:
                L_two += run[t - 1][:, None] * now[None, :]
            # (2026-11-28 22:30) the chance partner is never this stretch nor one within two of it: in the first run a
            # fifteenth of these links were the true stretch before, and as many the stretch itself
            far = [i for i in range(len(flat)) if abs(i - (at + t + 1)) > 2]
            if far:
                L_chance += flat[far[int(rng.integers(len(far)))]][:, None] * now[None, :]
            freq += now
        at += len(run)
    if c + 1 in (1000, 2500, 5000) or c + 1 == last:
        read(f"after {c + 1} captions")
        st = layer.state()
        say(f"   the layer: share active {st['share active']:.4f}; units carrying half of all activity {st['units carrying half of all activity']}; never active {st['never active']}; furthest from rest {st['furthest from rest']:.1e}")
