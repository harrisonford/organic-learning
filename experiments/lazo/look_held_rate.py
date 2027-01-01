"""Do the steering cells still rest at the rate their currents were set for, after learning? Asked by the reader of L80. Brains left by each stage of L80, no body, nothing seen,
nothing learns, see-saw lit, the resting currents of L80: Hz of each type, mean of its two cells, and left minus right; and the turn that this orders in the inverted body, + = left.
look.sh -m experiments.lazo.look_held_rate SEEDS [pattern of the lives] [stages]"""
import multiprocessing as mp
import os
import sys

import numpy as np

from . import l02, l55, l65, l68, l80
from .l11 import GAIN
from .learn import Plastic
from .world import STEP

G, FILE = l02.G, sys.argv[2] if len(sys.argv) > 2 else "out/lazo/l80/six_own_{}.npz"


def go(job):
    s, k = job
    b, f = G["net"][0].twin(77), G["fly"]
    p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
    if k >= 0:
        with np.load(FILE.format(s)) as z:
            p.put(z["m"][k])
    ten = np.flatnonzero(np.isin(f.type, list(l80.AWAKE)))
    b.__class__ = l65.Lit
    b.light(7)
    N = np.array([b.run(STEP * 1e3, np.zeros(0, int), np.zeros(0), ten, l80.rest(ten)) / STEP for _ in range(225)])[25:].mean(0)
    turn = [sum(w * N[ix].mean() for ix, w in G["read"][e]) for e in ("left", "right")]
    return s, k, -GAIN * (turn[0] - turn[1]), {t: [N[(f.type == t) & (f.side == e)].mean() for e in ("left", "right")] for t in l80.AWAKE}


if __name__ == "__main__":
    l68.ready()
    jobs = [(0, -1)] + [(int(s), k) for s in sys.argv[1].split(",") for k in range(int(sys.argv[3]) if len(sys.argv) > 3 else 4)]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 2)), maxtasksperchild=4) as q:
        for s, k, turn, r in q.imap(go, jobs, chunksize=1):
            print("born        " if k < 0 else f"life {s} st {k + 1}", "  ".join(f"{t} {(a + b) / 2:3.0f} ({a - b:+3.0f})" for t, (a, b) in r.items()), f" turn {turn:+.0f} deg/s", flush=True)
