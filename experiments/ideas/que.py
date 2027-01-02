"""H16: does the neck say how much and the entrance say what? Bench with spikes, nothing learns, no robot.
Three senses fire one side at a time (LC10a at 30 Hz, PFL3 at 30 Hz, LPLC2 at 100 Hz) and the turn each asks for is read through two cords of the Fable line.
States: none; hunger (CL210 at 100 Hz, which has its own contacts on the output cells: the neck); and a steady bias (5.04 mV, as in the Fable line's F40) on the
entrance of one sense: the 142 cells that receive the most direct contacts from that sense's cells and are not output cells, nor cells of the three senses, nor hunger's.
Read apart, as the Fable line's F41 taught: the gain (turn towards the side that fires, times the sense alone) and the lean (what is asked whichever side fires).
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.   que.py CORD.npz [CORD.npz ...] [draws] [F40 sets: a file with 'empuje' in its name]"""
import sys

import numpy as np

from recorte import WAY, fire

from experiments.lazo.brain import Fly, Spikes

MV, DOOR = 5.04, 142
fly = Fly()
CORDS = [a for a in sys.argv[1:] if a.endswith(".npz") and "empuje" not in a]
SETS = next((a for a in sys.argv[1:] if "empuje" in a), None)
m, dn, sign = fly.graph(), np.load(CORDS[0])["dn"], fly.sign()
dn = np.flatnonzero(np.isin(fly.ids, dn)) if dn.max() > fly.n else dn
m.data = m.data.astype("f4")
cord = lambda s: s.sum(0) if s.ndim == 3 else s                                            # a contact with several branches sends their sum (the Fable line's reading)
pull = [WAY @ cord(np.maximum(np.load(p)["s"], 0)) * sign[dn] / 100 for p in CORDS]
senses = {"LC10a": 30., "PFL3": 30., "LPLC2": 100.}
cells = {k: [fly.pick(k, s) for s in ("left", "right")] for k in senses}
hunger = fly.pick("CL210")
apart = np.zeros(fly.n, bool)
apart[np.r_[hunger, np.concatenate([np.r_[a, b] for a, b in cells.values()])]] = True
apart |= fly.kind == "descending"
A = abs(m).tocsr()
door = {}
for k, (a, b) in cells.items():
    got = np.asarray(A[np.r_[a, b]].sum(0)).ravel()
    got[apart] = 0
    door[k] = np.argsort(-got)[:DOOR]
    print(f"entrance of {k}: {len(a)} + {len(b)} cells of the sense; the {DOOR} cells take {got[door[k]].sum():.0f} of its {got.sum():.0f} contacts onto cells that count, the last one {got[door[k]][-1]:.0f}")
for i, a in enumerate(senses):
    for b in list(senses)[i + 1:]:
        print(f"   cells in both entrances, {a} and {b}: {len(np.intersect1d(door[a], door[b]))}")
states = [("nothing", None), ("hunger (the neck)", ("fire", hunger))] + [(f"bias on the entrance of {k}", ("bias", door[k])) for k in senses]
if SETS:                                                                      # the Fable line's own sets of F40, as saved
    z = np.load(SETS)
    kinds = lambda c: ", ".join(f"{k} {v}" for k, v in sorted(zip(*np.unique(fly.kind[c], return_counts=True)), key=lambda kv: -kv[1])[:4])
    states += [("bias on the Fable line's entrance", ("bias", z["entrada"])), ("bias on the Fable line's inside", ("bias", z["adentro"]))]
    print(f"the Fable line's entrance: {len(z['entrada'])} cells, {len(np.intersect1d(z['entrada'], door['LC10a']))} of them in my entrance of LC10a; kinds: {kinds(z['entrada'])} | mine: {kinds(door['LC10a'])}")
    sg = fly.sign()
    print(f"   cells that brake (sign < 0): the Fable line's entrance {int((sg[z['entrada']] < 0).sum())}, mine {int((sg[door['LC10a']] < 0).sum())}; their inside {int((sg[z['adentro']] < 0).sum())}")


def drive(c, hz, state):
    if state is None:
        return c, hz
    if state[0] == "fire":
        return np.r_[c, state[1]], np.r_[np.full(len(c), hz), np.full(len(state[1]), 100.)]
    return c, hz, state[1], MV


drives = [drive(c, senses[k], st) for _, st in states for k in senses for c in cells[k]]
whole, n = Spikes(m), next((int(a) for a in sys.argv[1:] if a.isdigit()), 3)
r = np.mean([fire(whole, drives, first=3001 + 1000 * s) for s in range(n)], 0)[dn]
t = np.stack([p @ r for p in pull], 1).reshape(len(states), len(senses), 2, len(pull))       # state, sense, side that fires, cord
gain, lean = (t[:, :, 0] - t[:, :, 1]) / 2, (t[:, :, 0] + t[:, :, 1]) / 2
unit = np.abs(gain[0, 0])
row = lambda v, f="+.2f": " ".join(format(x, f) for x in v)
print(f"{n} draws, {len(pull)} cords. Alone, towards the side that fires, in units of LC10a alone (one value a cord): " + "; ".join(f"{k} {row(gain[0, j] / unit)}" for j, k in enumerate(senses)))
print("state | for each sense: times its own turn alone (cord 1, cord 2) and the lean in units of LC10a alone (+ left)")
for i, (name, _) in enumerate(states):
    print(f"{name:32} | " + " | ".join(f"{k} x {row(gain[i, j] / gain[0, j], '.2f')} lean {row(lean[i, j] / unit)}" for j, k in enumerate(senses)))
