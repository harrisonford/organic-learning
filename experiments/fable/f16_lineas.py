"""F16c, a bench control on the robot: cords that are already wired, and other lines that come up from the body made to fire on both sides
for a second by programme (no dot to see). How far does the robot go back? Nothing learns.

python -m experiments.fable.f16_lineas FOLDER NAME BODY LINE [LINE ...]
    e.g. f16c sueno-corral-tacto-AN_multi_63 libre AN_multi_52 AN_multi_42      reads out/fable/f11/FOLDER/NAME_BODY_{1,2,3}.npz"""
import os
import sys

import numpy as np

from . import f11
from .f01 import G, body, ready
from .f03 import Shared
from .f06 import own

if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    folder, name, bod, lines = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
    ready([0])
    f11.LIT, f11.SHOWN = tuple(lines), ()
    print("cm forward while the line fires on both sides at 100 Hz for 1 s, seeds 1, 2, 3 (negative = back)")
    rows = {t: [] for t in lines}
    for seed in (1, 2, 3):
        z = np.load(f11.OUT / folder / f"{name}_{bod}_{seed}.npz")
        assert (z["dn"] == G["dn"]).all()
        cord = Shared(len(G["dn"]), body(bod).units, G["sign"][G["dn"]], 3000 + seed, .5, f11.ROOM)
        cord.s = z["s"]
        got = f11.light(own(G["net"][0], 3000 + seed), bod, cord, "sueno")
        for t in lines:
            rows[t].append(100 * got[f"{t} both"]["forward"])
    for t in lines:
        print(f"{t:16s} {int((G['fly'].type == t).sum()):3d} cells | " + " · ".join(f"{x:+.1f}" for x in rows[t]), flush=True)
