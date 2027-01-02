"""F27 · Where does the lean of the hungry robot come from? Bench: no robot, nothing learns; programmed firing is a bench control.

The walking command of hunger (CL210) is 3 cells on the left and 4 on the right in this map, and fired whole it fires the output cells of
the right side more than those of the left. Here its cells fire by side and in balanced sets (the 3 of the left with 3 of the 4 of the
right), and the output cells are read through cords that robots grew: the free rover (its four wheel units) and the car (its two steering
muscles).

python -m experiments.fable.lado ROVER.npz,ROVER.npz,... CAR.npz,CAR.npz,...
"""
import sys

import numpy as np

from .cordon import FULL
from .dulce import fire
from .f01 import G, ready
from .f06 import own
from .f19 import WALK
from .sentidos import WAY

HZ = 100.

if __name__ == "__main__":
    ready([0])
    f, dn = G["fly"], G["dn"]
    sign, brain, side = G["sign"][dn], own(G["net"][0], 3001), G["fly"].side[dn]
    load = lambda paths: [(lambda w: w.sum(0) if w.ndim == 3 else w)(np.maximum(0, np.load(p)["s"])) for p in paths.split(",")]
    rover, car = load(sys.argv[1]), load(sys.argv[2])
    left = lambda hz: ([float((w @ (hz * sign / FULL)) @ WAY) for w in rover]                                   # + = the cord asks a turn to the left
                       + [float((lambda u: u[3] - u[2])(w @ (hz * sign / FULL))) for w in car])
    L, R = (np.flatnonzero((f.type == WALK) & (f.side == s)) for s in ("left", "right"))
    sets = [("all seven", np.r_[L, R]), ("left only", L), ("right only", R)] + [(f"left + right without cell {i + 1}", np.r_[L, np.delete(R, i)]) for i in range(len(R))]
    print(f"{WALK}: {len(L)} left, {len(R)} right. Rover cords {len(rover)}, car cords {len(car)}. Turn asked: + = left")
    print("cells fired | output cells over 1 Hz: left, right | summed Hz: left, right (right / left) | turn asked, rover cords | turn asked, car cords")
    for name, cells in sets:
        hz = fire(brain, cells, np.full(len(cells), HZ))[dn]
        a, b = hz[side == "left"], hz[side == "right"]
        t = left(hz)
        print(f"{name:34s} | {int((a > 1).sum()):3d} {int((b > 1).sum()):3d} | {a.sum():6.0f} {b.sum():6.0f} ({b.sum() / max(a.sum(), 1e-9):.2f}) | "
              + " ".join(f"{x:+.2f}" for x in t[:len(rover)]) + " | " + " ".join(f"{x:+.2f}" for x in t[len(rover):]), flush=True)
