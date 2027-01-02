"""H13: does need beat fear? Bench with spikes, nothing learns, no robot.
A thing, as the plasticity line makes it (L136): a fifth of the KCg-d cells of one side at 100 Hz. The eye: LC10a of the same side at 30 Hz. Hunger: CL210 at 100 Hz.
Read: the turn two cords of the Fable line ask for, towards the side of the thing (+) or away (-), in units of what the eye alone asks. Two things, drawn by lot.
Only the sign is read: this bench measure misled once (H9). First check: without hunger the thing with the eye must ask away, as that line's robot does (L138).
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.   miedo.py CORD.npz CORD.npz [draws]"""
import sys

import numpy as np

from recorte import WAY, asks, fire

from experiments.lazo.brain import Fly, Spikes

EYE = 30.

fly = Fly()
m, dn, sign = fly.graph(), np.load(sys.argv[1])["dn"], fly.sign()
dn = np.flatnonzero(np.isin(fly.ids, dn)) if dn.max() > fly.n else dn
m.data = m.data.astype("f4")
pull = [WAY @ np.maximum(np.load(p)["s"], 0) * sign[dn] / 100 for p in sys.argv[1:3]]
sides, walk, rng = ("left", "right"), fly.pick("CL210"), np.random.default_rng(1)
eye = {s: fly.pick("LC10a", s) for s in sides}
kc = {s: rng.permutation(fly.pick("KCg-d", s)) for s in sides}
thing = {k: {s: kc[s][k * (len(kc[s]) // 5):(k + 1) * (len(kc[s]) // 5)] for s in sides} for k in range(2)}
away = {s: fly.pick("MBON27", s) for s in sides}


def drive(s, e=False, t=None, h=False):
    parts = ([(eye[s], EYE)] if e else []) + ([(thing[t][s], 100.)] if t is not None else []) + ([(walk, 100.)] if h else [])
    return np.concatenate([c for c, _ in parts]), np.concatenate([np.full(len(c), hz) for c, hz in parts])


arms = [("the eye alone", dict(e=True)), ("the eye, hungry", dict(e=True, h=True))]
for k in range(2):
    arms += [(f"thing {k + 1} alone", dict(t=k)), (f"thing {k + 1} with the eye", dict(e=True, t=k)), (f"thing {k + 1} with the eye, hungry", dict(e=True, t=k, h=True)), (f"thing {k + 1} alone, hungry", dict(t=k, h=True))]
drives = [drive(s, **a) for _, a in arms for s in sides]
whole, v, hz = Spikes(m), [], []
for first in [3001 + 1000 * s for s in range(int(sys.argv[3]) if len(sys.argv) > 3 else 3)]:
    r = fire(whole, drives, first=first)
    t = asks(r[dn], pull)
    v.append(t / t[0])
    hz.append([(r[away["left"], 2 * i].mean() + r[away["right"], 2 * i + 1].mean()) / 2 for i in range(len(arms))])
v, hz = np.array(v), np.array(hz).mean(0)
print(f"a thing: {len(thing[0]['left'])} of {len(kc['left'])} KCg-d cells of one side. Turn asked towards the side of the thing (+) or away (-), in units of the eye alone; mean of {len(v)} draws (lowest, highest), cord 1 | cord 2 | MBON27 of that side, Hz")
for i, (name, _) in enumerate(arms):
    a, lo, hi = v[:, i].mean(0), v[:, i].min(0), v[:, i].max(0)
    print(f"{name:34} {a[0]:+6.2f} ({lo[0]:+.2f}, {hi[0]:+.2f}) | {a[1]:+6.2f} ({lo[1]:+.2f}, {hi[1]:+.2f}) | {hz[i]:5.0f}")
