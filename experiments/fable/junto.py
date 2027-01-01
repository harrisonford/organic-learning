"""F14, step 0: two senses of the same side at once, no robot. The LC10a of one side fire as for a dot, and with them a type the fly flees
from. The turn a finished cord would ask for is read, in units of what the LC10a of one side ask at 20 Hz (+ = towards the firing side).

python -m experiments.fable.junto CORD.npz [CORD.npz ...]"""
import sys

import numpy as np

from .cordon import FULL
from .f01 import G, ready
from .f06 import own
from .sentidos import WAY, fire

SEES, FLEES = (0., 10., 20., 40.), (("LPLC2", 50.), ("LPLC2", 100.), ("LC6", 100.), ("LC16", 100.))

if __name__ == "__main__":
    ready([0])
    f, dn = G["fly"], G["dn"]
    sign, brain = G["sign"][dn], own(G["net"][0], 3001)
    cords = [np.maximum(np.load(p)["s"], 0) for p in sys.argv[1:]]
    turn = lambda r: np.array([float(WAY @ (w @ (r * sign / FULL))) for w in cords])
    pick = lambda t, s: np.flatnonzero((f.type == t) & (f.side == s))
    both = lambda s, lc, t, hz: fire(brain, np.r_[pick("LC10a", s), pick(t, s)], np.r_[np.full(len(pick("LC10a", s)), lc), np.full(len(pick(t, s)), hz)], dn)
    unit = (turn(both("left", 20., "LPLC2", 0.)) - turn(both("right", 20., "LPLC2", 0.))) / 2
    print("turn towards the firing side, mean of the two sides, each cord | rows: the other type and its rate; columns: LC10a at", SEES, "Hz")
    for t, hz in (("LPLC2", 0.),) + FLEES:
        row = [np.round((turn(both("left", lc, t, hz)) - turn(both("right", lc, t, hz))) / 2 / unit, 2).tolist() for lc in SEES]
        print(f"{t:6s} {hz:4.0f} Hz | " + " | ".join(str(x) for x in row), flush=True)
