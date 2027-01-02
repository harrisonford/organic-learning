"""H10: does a value without a side change what the eye asks for? Bench with spikes, nothing learns, no robot.
The measure of H9 (the Fable line's, F25): how many times more turn the eye (LC10a of one side, 30 Hz) asks for when a state is on, on both sides, at 100 Hz.
States: every type of output cell of the learning centre (MBON), one at a time; the two groups the plasticity line named in L134 (NEAR: weaken them and the robot
goes away; AWAY: weaken them and it comes near); and the walking command used as hunger (CL210) as a control. The turn is read through two cords of the Fable line.
Also, once: how much the output (descending) cells fire with each state alone.
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.   valor.py CORD.npz CORD.npz [draws]"""
import sys

import numpy as np

from recorte import WAY, asks, fire

from experiments.lazo.brain import Fly, Spikes

EYE, NEAR, AWAY = 30., ("MBON32", "MBON35", "MBON20", "MBON33"), ("MBON27", "MBON26")

fly = Fly()
m, dn, sign = fly.graph(), np.load(sys.argv[1])["dn"], fly.sign()
dn = np.flatnonzero(np.isin(fly.ids, dn)) if dn.max() > fly.n else dn
m.data = m.data.astype("f4")
pull = [WAY @ np.maximum(np.load(p)["s"], 0) * sign[dn] / 100 for p in sys.argv[1:3]]
eye = [fly.pick("LC10a", s) for s in ("left", "right")]
out = fly.kind == "descending"
kinds = sorted(k for k in set(fly.type) if k.startswith("MBON"))
states = {"hunger (CL210)": fly.pick("CL210"), "NEAR group": fly.pick(NEAR), "AWAY group": fly.pick(AWAY)} | {k: fly.pick(k) for k in kinds}
names, SEEDS = list(states), [3001 + 1000 * s for s in range(int(sys.argv[3]) if len(sys.argv) > 3 else 1)]
whole = Spikes(m)
drives = [(e, EYE) for e in eye] + [(np.r_[e, c], np.r_[np.full(len(e), EYE), np.full(len(c), 100.)]) for c in states.values() for e in eye]
v = []
for s in SEEDS:
    t = asks(fire(whole, drives, first=s)[dn], pull)                                       # row 0 the eye alone, then one row a state; one column a cord
    v.append(t[1:] / t[0])
    print(f"draw {s}: the eye alone asks {t[0].round(3)}", flush=True)
v = np.array(v)                                                                             # draw x state x cord
alone = fire(whole, [(c, 100.) for c in states.values()])[out].sum(0)
print(f"\n{len(kinds)} MBON types. Times the eye asks for more with the state on both sides (cord 1, cord 2): mean of {len(SEEDS)} draws, lowest, highest | output cells with the state alone, Hz in all")
for i in np.argsort(-v.mean((0, 2))):
    a, lo, hi = v[:, i].mean(0), v[:, i].min(0), v[:, i].max(0)
    mark = "  <-- a fifth or more, both cords" if (a >= 1.2).all() or (a <= .8).all() else ""
    print(f"{names[i]:16} {len(states[names[i]]):3} cells | x{a[0]:.2f} x{a[1]:.2f} | {lo[0]:.2f} {lo[1]:.2f} | {hi[0]:.2f} {hi[1]:.2f} | {alone[i]:6.0f}{mark}")
