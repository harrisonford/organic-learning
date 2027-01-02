"""L80: every life that does not settle had the pull of -180 deg/s; with +180 all seven do. Is one side of the steering weaker? Brain as born or as left by the first stage,
steering cells as in L80, nothing seen, body held. Rate of each steering cell on the left and on the right, with the see-saw dark and lit, and the turn this orders in the inverted body.
Then the most it can turn each way: one side's DNa01, DNa02 and DNg13 silenced (-30 mV) and the other side as it is, or with 10 mV more. look.sh -m experiments.lazo.look_sides SEEDS"""
import multiprocessing as mp
import os
import sys
import time

import numpy as np

from . import l02, l55, l65, l68, l80
from .l11 import GAIN
from .learn import Plastic
from .world import STEP

G = l02.G


def go(job):
    seed, lit, off, more = job
    l80.setup()
    f, R = G["fly"], G["read"]
    p = Plastic(G["net"][0].twin(99), R, G["lc"], 0., 1, learn=False)
    if seed:
        with np.load(f"out/lazo/l80/six_own_{seed}.npz") as z:
            p.put(z["m"][0])
    mv, side, free = l55.REST.copy(), f.side[p.goal], ~np.isin(f.type[p.goal], ("DNb05", "DNb06"))
    if off:
        mv[free & (side == off)] = -30
        mv[free & (side != off)] += more
    if lit:
        p.b.__class__ = l65.Lit
        p.b.light(5)
    n = np.array([p.b.run(STEP * 1e3, np.zeros(0, int), np.zeros(0), p.goal, mv) for _ in range(400)])[50:].mean(0) / STEP
    turn = [sum(s * n[ix].mean() for ix, s in R[k]) for k in ("left", "right")]
    return job, {t: [round(float(n[c][f.side[c] == s].mean())) for s in ("left", "right") for c in [p.goal[f.type[p.goal] == t]]] for t in l80.AWAKE}, round(-GAIN * (turn[0] - turn[1]))


if __name__ == "__main__":
    t = time.time()
    l68.ready()
    S = [0] + [int(s) for s in sys.argv[1].split(",")]
    J = [(s, lit, "", 0) for s in S for lit in (0, 1)] + [(s, 1, off, more) for s in S for off in ("left", "right") for more in (0, 10)]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 5)), maxtasksperchild=4) as q:
        for (s, lit, off, more), r, turn in q.imap(go, J, chunksize=1):
            print(f"{'born' if not s else f'life {s}'} see-saw {'lit ' if lit else 'dark'} {f'{off} silenced, other +{more} mV' if off else 'as it is':<32} turn {turn:+4d} deg/s  left,right Hz {r}", flush=True)
    print(round(time.time() - t), "s")
