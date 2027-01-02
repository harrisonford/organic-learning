"""Where does the lean to the left come from? A look with spikes, no cord, no robot. It showed up in three experiments of two lines (L140, F36, F39).
Things are fired on both sides at once, and the firing of the left and the right output (descending) cells is compared.
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.   inclinacion.py [draws]"""
import sys
from collections import Counter

import numpy as np

from recorte import fire

from experiments.lazo.brain import Fly, Spikes

fly = Fly()
m = fly.graph()
m.data = m.data.astype("f4")
out = fly.kind == "descending"
left, right = out & (fly.side == "left"), out & (fly.side == "right")
rng = np.random.default_rng(1)
kc = np.concatenate([rng.permutation(fly.pick("KCg-d", s))[:len(fly.pick("KCg-d", s)) // 5] for s in ("left", "right")])
things = {"hunger (CL210), 100 Hz": (fly.pick("CL210"), 100.), "the eye (LC10a), both eyes, 30 Hz": (fly.pick("LC10a"), 30.), "a thing on both sides (a fifth of KCg-d), 100 Hz": (kc, 100.),
          "smell (DM1 and VA2), both antennae, 100 Hz": (fly.pick(["ORN_DM1", "ORN_VA2"]), 100.), "pC1d with pC1e, 100 Hz": (fly.pick(["pC1d", "pC1e"]), 100.)}
print(f"output cells: {int(left.sum())} left, {int(right.sum())} right, {int((out & ~left & ~right).sum())} with another side; contacts they receive: left {abs(m[:, left]).sum():.0f}, right {abs(m[:, right]).sum():.0f}")
whole, n = Spikes(m), int(sys.argv[1]) if len(sys.argv) > 1 else 3
r = np.mean([fire(whole, list(things.values()), first=3001 + 1000 * s) for s in range(n)], 0)
print("thing | cells left, right | output cells, Hz in all: left, right | lean (+ left fires more) | types that differ most between sides (left - right Hz)")
for i, (name, (cells, _)) in enumerate(things.items()):
    a, b = r[left, i].sum(), r[right, i].sum()
    diff = Counter()
    for c in np.flatnonzero(out):
        diff[fly.type[c]] += r[c, i] * (1 if left[c] else -1 if right[c] else 0)
    top = sorted(diff.items(), key=lambda kv: -abs(kv[1]))[:5]
    sides = Counter(fly.side[cells])
    print(f"{name:48} {sides['left']:3} {sides['right']:3} | {a:6.0f} {b:6.0f} | {(a - b) / max(a + b, 1e-9):+.3f} | " + ", ".join(f"{k} {v:+.0f}" for k, v in top))
