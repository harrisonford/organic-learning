"""F33 · Bench: the fly's own wide-field motion cells, through cords that never lived wide-field motion. No robot, nothing learns;
programmed firing is a bench control.

The cords were wired in an empty grey room with the eye's LC10a as the only sense. A fly steadies its course with the horizontal system
cells of the lobula plate (HSN, HSE, HSS: one of each a side), which depolarise with front-to-back motion (Busch, Borst and Mauss 2018,
doi 10.1016/j.cub.2018.11.010); firing them makes it turn (Haikala et al. 2013, doi 10.1523/JNEUROSCI.0340-13.2013).

Fired for 3 s at 100 Hz, one side alone: HS (3 cells), H2 (1), VS (16). Read: the output cells they fire, and the turn asked through each
cord, in units of what the LC10a of one side ask at 20 Hz through the same cord (+ = towards the side that fires). Then both sides of HS
while hungry: what that does to the push forward.

python -m experiments.fable.f33_banco CORD.npz,...
"""
import sys

import numpy as np

from .cordon import FULL
from .dulce import fire
from .f01 import G, ready
from .f06 import own
from .f19 import WALK
from .sentidos import WAY, verdict

HZ = 100.

if __name__ == "__main__":
    ready([0])
    f, dn = G["fly"], G["dn"]
    sign, brain = G["sign"][dn], own(G["net"][0], 3001)
    vs = sorted({t for t in f.type if t.startswith("VS") and t[2:].isdigit()})
    kinds = dict(LC10a=["LC10a"], HS=["HSN", "HSE", "HSS"], H2=["H2"], VS=vs)
    cells = {(k, s): np.flatnonzero(np.isin(f.type, t) & (f.side == s)) for k, t in kinds.items() for s in ("left", "right")}
    print("cells a side: " + ", ".join(f"{k} {len(cells[k, 'left'])}/{len(cells[k, 'right'])}" for k in kinds))
    go = lambda *groups: fire(brain, np.concatenate([g for g, _ in groups]), np.concatenate([np.full(len(g), r) for g, r in groups]), 3.)[dn]
    rate = {(k, s): go((c, 20. if k == "LC10a" else HZ)) for (k, s), c in cells.items()}
    typ, side = f.type[dn], f.side[dn]
    for k in ("HS", "H2", "VS"):
        for s in ("left", "right"):
            r = rate[k, s]
            top = np.argsort(-r)[:6]
            print(f"{k} {s:5s}: output cells over 5 Hz {int((r > 5).sum())}, summed {r.sum():.0f} Hz; most fired " + ", ".join(f"{typ[i] or '?'}-{side[i][:1]} {r[i]:.0f}" for i in top), flush=True)
    walk = np.flatnonzero(f.type == WALK)
    hungry = go((walk, HZ))
    both = go((walk, HZ), (np.r_[cells["HS", "left"], cells["HS", "right"]], HZ))
    np.savez_compressed("out/fable/sentidos/f33.npz", dn=dn, hungry=hungry.astype("f4"), hungry_hs=both.astype("f4"), **{f"{k}_{s}": v.astype("f4") for (k, s), v in rate.items()})
    paths = sys.argv[1].split(",")
    ws = [(lambda w: w.sum(0) if w.ndim == 3 else w)(np.maximum(0, np.load(p)["s"])) for p in paths]
    turn = lambda w, hz: float(WAY @ (w @ (hz * sign / FULL)))
    fwd = lambda w, hz: float(np.array([1, -1, 1, -1]) @ (w @ (hz * sign / FULL)))
    print("turn towards the side that fires, each cord (left fires / right fires), in units of LC10a at 20 Hz")
    for k in ("HS", "H2", "VS"):
        row = []
        for w in ws:
            unit = (turn(w, rate["LC10a", "left"]) - turn(w, rate["LC10a", "right"])) / 2
            row.append((turn(w, rate[k, "left"]) / unit, -turn(w, rate[k, "right"]) / unit))
        print(f"{k:3s} | " + " ".join(f"{a:+.2f}/{b:+.2f}" for a, b in row) + f" | {verdict(np.array(row).T)} | towards in {sum(a > .1 and b > .1 for a, b in row)} of {len(row)}, away in {sum(a < -.1 and b < -.1 for a, b in row)}")
    print("push forward minus back, hunger alone -> hunger with HS of both sides: " + " ".join(f"{fwd(w, hungry):+.2f}->{fwd(w, both):+.2f}" for w in ws))
