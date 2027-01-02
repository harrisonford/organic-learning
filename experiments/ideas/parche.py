"""H16, a look: does a steady bias on the entrance of the eye's path enlarge a small signal and flatten a large one? Bench with spikes, nothing learns, no robot.
The eye fires on one side at a time: the whole side at 30 Hz (my bench until now) or a few of its cells drawn by lot (on the robot a ball lights a patch).
States: none, hunger (CL210 at 100 Hz), and the Fable line's bias of F40 on its two sets of cells (entrance, inside). Read through that line's cords.
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.   parche.py CORD.npz [CORD.npz ...] SETS(empuje).npz [draws]"""
import sys

import numpy as np

from recorte import WAY, fire

from experiments.lazo.brain import Fly, Spikes

CORDS = [a for a in sys.argv[1:] if a.endswith(".npz") and "empuje" not in a]
z = np.load(next(a for a in sys.argv[1:] if "empuje" in a))
fly = Fly()
m, dn, sign = fly.graph(), np.load(CORDS[0])["dn"], fly.sign()
m.data = m.data.astype("f4")
cord = lambda s: s.sum(0) if s.ndim == 3 else s
pull = [WAY @ cord(np.maximum(np.load(p)["s"], 0)) * sign[dn] / 100 for p in CORDS]
eye, hunger, mv = [fly.pick("LC10a", s) for s in ("left", "right")], fly.pick("CL210"), float(z["mv"])
sights = [("the whole eye, 30 Hz", 0, 30.), ("8 cells, 60 Hz", 8, 60.), ("8 cells, 30 Hz", 8, 30.), ("24 cells, 60 Hz", 24, 60.)]
states = [("nothing", None), ("hunger (the neck)", ("fire", hunger)), ("bias on the entrance", ("bias", z["entrada"])), ("bias on the inside", ("bias", z["adentro"]))]


def drive(c, hz, state):
    if state is None:
        return c, hz
    if state[0] == "fire":
        return np.r_[c, state[1]], np.r_[np.full(len(c), hz), np.full(len(state[1]), 100.)]
    return c, hz, state[1], mv


whole, n, t = Spikes(m), next((int(a) for a in sys.argv[1:] if a.isdigit()), 3), 0
for s in range(n):
    rng = np.random.default_rng(100 + s)
    part = {k: [rng.permutation(e)[:k] if k else e for e in eye] for k in {k for _, k, _ in sights}}
    r = fire(whole, [drive(c, hz, st) for _, st in states for _, k, hz in sights for c in part[k]], first=3001 + 1000 * s)
    t = t + np.stack([p @ r[dn] for p in pull], 1).reshape(len(states), len(sights), 2, len(pull)) / n
    fired = r if s == 0 else fired
gain, lean = (t[:, :, 0] - t[:, :, 1]) / 2, (t[:, :, 0] + t[:, :, 1]) / 2
unit = np.abs(gain[0, 0])
row = lambda v, f="+.2f": " ".join(format(x, f) for x in v)
print(f"{n} draws, {len(pull)} cords, bias {mv:.2f} mV. Turn towards the side that fires, in units of the whole eye at 30 Hz alone; one value a cord")
for j, (name, _, _) in enumerate(sights):
    print(name)
    for i, (st, _) in enumerate(states):
        print(f"   {st:22} asks {row(gain[i, j] / unit)} | times alone {row(gain[i, j] / gain[0, j], '.2f')} | lean {row(lean[i, j] / unit)}")
k = len(sights) * 2
for i, (st, _) in enumerate(states):
    print(f"{st}: the entrance cells fire, Hz in all (first draw, left side lit): " + ", ".join(f"{name} {fired[z['entrada'], i * k + 2 * j].sum():.0f}" for j, (name, _, _) in enumerate(sights)))
