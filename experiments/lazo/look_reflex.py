"""A look: the fly's reflex to the whole scene moving, in the robot of today. When a body is pulled to one side the scene slips the other way; in the fly the horizontal system cells (HSN, HSE, HSS)
answer to that and the fly turns with the scene, which undoes the slip. This robot's eye is only LC10a: it has no such sense, and a pull is corrected only by what the steering rule learns (L132, L148, L151).
Before giving it that sense: what does the map do with it? The cells of one side fire by programme a second at the rate given, robot with nothing to see, nothing learns, three times each:
HS        HSN, HSE and HSS of that side (in the fly: the scene moves front to back in that eye, the body is turning to the other side)
H2        H2 of that side (back to front in that eye)
HS + H2 of the other side: what a turn of the body to one side lights in the two eyes at once
DNp15     the descending cell that hears the HS cells, fired directly: the ceiling of this road
Read: the deg the robot turns in that second (+ = to the left) and the Hz of DNa02, DNa01 and DNp15 by side. L26 saw, with the reading of then, a weak and lopsided reflex (left 16 Hz, right almost none).
python -m experiments.lazo.look_reflex FOLDER_OF_F03_LIVES [cords] [Hz]"""
import os
import sys

import numpy as np

from . import l02, l68, l88, l98, l123, l129
from .l136 import SIDES, show
from .learn import Plastic
from .world import STEP

G, READ = l02.G, ("DNa02", "DNa01", "DNp15")

if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    G["folder"] = sys.argv[1]
    seeds, rate = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "21,22,23").split(",")], float(sys.argv[3]) if len(sys.argv) > 3 else 100.
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    f = G["fly"]
    kinds, side = f.type.astype(str), f.side.astype(str)
    pick = lambda types, s: np.flatnonzero(np.isin(kinds, types) & (side == s))
    other = dict(left="right", right="left")
    for seed in seeds:
        rider = l123.Rider(seed, True)
        l129.awake(seed, l88.RATE)
        b = G["net"][0].twin(7700 + seed)
        p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
        watch = [pick([t], s) for t in READ for s in SIDES]
        a, z = round(.4 / STEP), round(1.4 / STEP)
        if rate != 100.:
            run = b.run
            b.run = lambda ms, c=(), hz=(), *q, _run=run, **w: _run(ms, c, np.where(np.asarray(hz) == 100., rate, hz), *q, **w)       # show() fires at 100 Hz; the eye sees nothing here
        plans = [("nothing", np.zeros(0, int))]
        for s in SIDES:
            plans += [(f"HS {s}", pick(["HSN", "HSE", "HSS"], s)), (f"H2 {s}", pick(["H2"], s)), (f"HS {s} + H2 {other[s]}", np.r_[pick(["HSN", "HSE", "HSS"], s), pick(["H2"], other[s])]), (f"DNp15 {s}", pick(["DNp15"], s))]
        for name, cells in plans:
            turns, hz = [], []
            for _ in range(3):
                b.rest()
                x, log = show(b, rider, p, [(cells, a, z)], z, watch=watch)
                turns.append(x[-1] - x[a - 1])
                hz.append(log[a + 5:].mean(0))
            hz = np.mean(hz, 0)
            print(f"cord {seed} | {name:<22} {len(cells)} cells at {rate:.0f} Hz | turns {' '.join(f'{t:+.0f}' for t in turns)} deg in a second | " +
                  " ".join(f"{t} L {hz[2 * i]:.0f} R {hz[2 * i + 1]:.0f}" for i, t in enumerate(READ)), flush=True)
