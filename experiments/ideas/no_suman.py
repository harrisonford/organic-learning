"""H22: is a hand a matter of threshold? Why do hunger's hand and the pursuit state's hand not add (the Fable line's F47)?
Bench with spikes, no ball, no robot, nothing learns. Hunger (CL210) at 50, 100 and 200 Hz; the pursuit state (pC1d and pC1e) at 100 Hz; both together.
Read through the Fable line's cords (+ = turn left), and cell by cell: which output types carry each hand and what they do when the other state is added.
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.   no_suman.py CORD.npz [CORD.npz ...] [draws]"""
import sys

import numpy as np

from recorte import WAY, fire

from experiments.lazo.brain import Fly, Spikes

CORDS = [a for a in sys.argv[1:] if a.endswith(".npz")]
N = next((int(a) for a in sys.argv[1:] if a.isdigit()), 3)
ONE_SIDED = ("DNge007", "DNge006", "DNge026")
fly = Fly()
m, dn, sign = fly.graph(), np.load(CORDS[0])["dn"], fly.sign()
m.data = m.data.astype("f4")
cord = lambda s: s.sum(0) if s.ndim == 3 else s
pull = np.stack([WAY @ cord(np.maximum(np.load(p)["s"], 0)) * sign[dn] / 100 for p in CORDS])            # cord x output cell
types, side = fly.type.astype(str), fly.side.astype(str)
hunger, chase = fly.pick("CL210"), np.r_[fly.pick("pC1d"), fly.pick("pC1e")].astype(int)
out = fly.kind == "descending"
oL, oR = np.flatnonzero(out & (side == "left")), np.flatnonzero(out & (side == "right"))
sets = lambda *a: (np.concatenate([c for c, _ in a]).astype(int), np.concatenate([np.full(len(c), hz) for c, hz in a])) if a else ((), ())
ARMS = [("nothing", sets()), ("hunger 50", sets((hunger, 50.))), ("hunger 100", sets((hunger, 100.))), ("hunger 200", sets((hunger, 200.))),
        ("chase", sets((chase, 100.))), ("chase + hunger 100", sets((chase, 100.), (hunger, 100.)))]
whole = Spikes(m)
r = np.stack([fire(whole, [a for _, a in ARMS], first=3001 + 1000 * s) for s in range(N)])                # draw x cell x arm
t = np.einsum("sca,kc->sak", r[:, dn], pull)                                           # draw x arm x cord
med = lambda x: np.median(x, -1)
row = lambda v, f="+.3f": " ".join(format(float(x), f) for x in v)
index = lambda a, b: (a - b) / max(abs(a) + abs(b), 1e-9)
print(f"{N} draws, {len(pull)} cords, {len(hunger)} hunger cells, {len(chase)} chase cells. + = turn left. Median of the cords; in brackets each draw")
for i, (name, _) in enumerate(ARMS):
    L, R = r[:, oL, i].sum(1), r[:, oR, i].sum(1)
    print(f"   {name:19} the cords ask {float(med(t[:, i].mean(0))):+.3f} [{row(med(t[:, i]))}] | output cells in all, Hz: left {L.mean():.0f} right {R.mean():.0f}, difference over sum {index(L.mean(), R.mean()):+.3f} [{row([index(a, b) for a, b in zip(L, R)])}]")
h, c, both = t[:, 2], t[:, 4], t[:, 5]
added = both - c
print(f"0. hunger alone asks {float(med(h.mean(0))):+.3f}; on top of the chase state it adds {float(med(added.mean(0))):+.3f} [{row(med(added))}]: {float(med(added.mean(0)) / med(h.mean(0))):.2f} of what it asks alone [{row(med(added) / med(h), '.2f')}]")
mean = r.mean(0)                                                                                          # cell x arm
rate = lambda n, s, i: float(mean[fly.pick(n, s), i].mean()) if len(fly.pick(n, s)) else float("nan")
print("1. left·right Hz with hunger 100 | chase | both: " + "; ".join(f"{n} {rate(n, 'left', 2):.0f}·{rate(n, 'right', 2):.0f} | {rate(n, 'left', 4):.0f}·{rate(n, 'right', 4):.0f} | {rate(n, 'left', 5):.0f}·{rate(n, 'right', 5):.0f}" for n in ONE_SIDED + ("DNg75", "DNg13", "DNa02")))
lean = [index(r[:, oL, i].sum(1).mean(), r[:, oR, i].sum(1).mean()) for i in (1, 2, 3)]
print(f"2. hunger's lean of the output cells at 50, 100, 200 Hz: {row(lean)}; at 200 it is {lean[2] / lean[0]:.2f} of what it is at 50; the cords ask {row([med(t[:, i].mean(0)) for i in (1, 2, 3)])}")
w, tn = pull.mean(0), types[dn]                                                                           # mean of the cords, one weight an output cell
name, inv = np.unique(tn, return_inverse=True)
part = np.stack([np.bincount(inv, w * mean[dn, i], len(name)) for i in range(len(ARMS))], 1)              # type x arm: what each type adds to the ask
for label, i, j in (("hunger's hand", 2, None), ("the chase state's hand", 4, None)):
    top = np.argsort(-np.abs(part[:, i]))[:8]
    print(f"{label}, the types that carry the most of it (their part of the ask with hunger 100 | chase | both | both minus the other alone): "
          + "; ".join(f"{name[k]} {part[k, 2]:+.2f} | {part[k, 4]:+.2f} | {part[k, 5]:+.2f} | {part[k, 5] - part[k, 4 if i == 2 else 2]:+.2f}" for k in top))
print(f"sum over all types: hunger {part[:, 2].sum():+.2f}, chase {part[:, 4].sum():+.2f}, both {part[:, 5].sum():+.2f}; if they added: {part[:, 2].sum() + part[:, 4].sum():+.2f}")
