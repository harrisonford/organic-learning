"""H16, with patches: does a steady bias on the entrance of one sense raise that sense and no other? Bench with spikes, nothing learns, no robot.
Each sense fires a few of its cells on one side, drawn by lot at every draw (on the robot a ball lights a patch; the whole eye is a stimulus it never sees).
States: none, hunger (CL210 at 100 Hz: the neck), and a steady bias on the entrance of each sense: for LC10a the Fable line's own set of F40, for the others
the 142 cells that receive the most direct contacts from the sense and are not output cells, nor cells of the three senses, nor hunger's.
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.   elige.py CORD.npz [CORD.npz ...] SETS(empuje).npz [draws]"""
import sys

import numpy as np

from recorte import WAY, fire

from experiments.lazo.brain import Fly, Spikes

DOOR = 142
CORDS = [a for a in sys.argv[1:] if a.endswith(".npz") and "empuje" not in a]
z = np.load(next(a for a in sys.argv[1:] if "empuje" in a))
fly = Fly()
m, dn, sign = fly.graph(), np.load(CORDS[0])["dn"], fly.sign()
m.data = m.data.astype("f4")
cord = lambda s: s.sum(0) if s.ndim == 3 else s
pull = [WAY @ cord(np.maximum(np.load(p)["s"], 0)) * sign[dn] / 100 for p in CORDS]
sights = [("LC10a", 8, 60.), ("LC10a", 24, 60.), ("LPLC2", 8, 100.), ("LPLC2", 24, 100.), ("PFL3", 4, 30.), ("PFL3", 12, 30.)]
cells = {k: [fly.pick(k, s) for s in ("left", "right")] for k in ("LC10a", "LPLC2", "PFL3")}
hunger, mv = fly.pick("CL210"), float(z["mv"])
apart = np.zeros(fly.n, bool)
apart[np.r_[hunger, np.concatenate([np.r_[a, b] for a, b in cells.values()])]] = True
apart |= fly.kind == "descending"
A, door = abs(m).tocsr(), {"LC10a": z["entrada"]}
for k in ("LPLC2", "PFL3"):
    got = np.asarray(A[np.r_[cells[k][0], cells[k][1]]].sum(0)).ravel()
    got[apart] = 0
    door[k] = np.argsort(-got)[:DOOR]
states = [("nothing", None), ("hunger (the neck)", ("fire", hunger))] + [(f"bias, entrance of {k}", ("bias", door[k])) for k in door]


def drive(c, hz, state):
    if state is None:
        return c, hz
    if state[0] == "fire":
        return np.r_[c, state[1]], np.r_[np.full(len(c), hz), np.full(len(state[1]), 100.)]
    return c, hz, state[1], mv


whole, n, ts = Spikes(m), next((int(a) for a in sys.argv[1:] if a.isdigit()), 5), []
for s in range(n):
    rng = np.random.default_rng(200 + s)
    part = [[rng.permutation(e)[:k] for e in cells[t]] for t, k, _ in sights]
    r = fire(whole, [drive(c, hz, st) for _, st in states for (_, _, hz), p in zip(sights, part) for c in p], first=3001 + 1000 * s)
    ts.append(np.stack([p @ r[dn] for p in pull], 1).reshape(len(states), len(sights), 2, len(pull)))
ts = np.array(ts)                                                                           # draw, state, sight, side that fires, cord
g = (ts[..., 0, :] - ts[..., 1, :]) / 2
lean = ((ts[..., 0, :] + ts[..., 1, :]) / 2).mean(0)
gain, unit = g.mean(0), np.abs(g.mean(0)[0, 0])                                              # in units of 8 cells of LC10a at 60 Hz, alone
print(f"{n} draws, {len(pull)} cords, bias {mv:.2f} mV. Read through the first cord (lowest and highest of the others in brackets). Unit: what 8 cells of LC10a at 60 Hz ask alone")
print("sight | alone | then, for each state: times alone (each draw's own ratio: lowest to highest) and the lean")
for j, (t, k, hz) in enumerate(sights):
    print(f"{t} {k} cells at {hz:.0f} Hz: alone {gain[0, j, 0] / unit[0]:+.2f} [{(gain[0, j] / unit).min():+.2f} {(gain[0, j] / unit).max():+.2f}], lean {lean[0, j, 0] / unit[0]:+.2f}")
    for i, (st, _) in enumerate(states[1:], 1):
        each = g[:, i, j, 0] / g[:, 0, j, 0]
        allc = gain[i, j] / gain[0, j]
        print(f"   {st:26} x{allc[0]:.2f} [{allc.min():.2f} {allc.max():.2f}] draws {each.min():.2f} to {each.max():.2f} | lean {lean[i, j, 0] / unit[0]:+.2f}")
