"""L128: whose fault is it that the rule spoils what the cord does well (L125)? look_credit.py: the six cells of the see-saw (CB0757, LAL124) also hear the eye, so what they make the steering cells feel is part try, part answer to the dot.
The rule takes all of it for a try. Taking out what the place of the dot explains, the wrong credit almost goes. Here the see-saw is made blind: everything those six cells hear from the rest of the brain is cut, and they keep
their current and what they tell each other. A cut to find a cause, not a proposal: in the fly those cells do hear the brain.
The lives of L125 and L123 otherwise: the cord that knows the inverted body, ten minutes, the same seeds and exams (the exams too with the cut).
python -m experiments.lazo.l128 FOLDER_OF_F03_LIVES 0,40,120 [n lives] [seconds]"""
import functools
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l65, l68, l98, l123, learn

OUT, G = Path("out/lazo/l128"), l02.G


def blind(b):
    six = np.flatnonzero(np.isin(G["fly"].type, l55.TURNS))
    into = np.flatnonzero(np.isin(b.dst, six))
    pre = np.searchsorted(b.ptr, into, side="right") - 1
    gone = into[~np.isin(pre, six)]
    b.w = b.w.copy()
    b.w[gone] = 0
    return len(gone), len(into)


def life(job):
    pull, seed, seconds = job
    side, rider = 1 if seed % 2 else -1, l123.Rider(seed, True)
    p = l65.rule(G["net"][0], 20 + seed, 300., "turns")
    last = side * (pull or 120.)
    old = l123.exam(rider, None, last)
    err = rider.ride(p.b, l02.path(8300 + seed, seconds), side * pull, p.goal, p.own, p)[1]
    new = l123.exam(rider, p.m, last)
    np.savez(OUT / f"{pull:.0f}_{seed}", err=err, m=p.m, pull=side * pull, follow=[old[0], new[0]], turn=[old[1], new[1]])
    return pull, seed, last, (np.abs(err).reshape(-1, len(err) // 10) < 60).mean(1).round(2), old, new


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, G["folder"], pulls = time.time(), sys.argv[1], [float(x) for x in sys.argv[2].split(",")]
    n, seconds = int(sys.argv[3]) if len(sys.argv) > 3 else 7, float(sys.argv[4]) if len(sys.argv) > 4 else 600.
    OUT.mkdir(parents=True, exist_ok=True)
    l68.ready()
    print("connections cut, of those the six cells get:", *blind(G["net"][0]), flush=True)
    learn.own = functools.partial(learn.own.func, file=Path("out/lazo/synapses_l128.f4"))
    learn.own(G["net"][0].w)
    l98.setup("steady")
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for pull, seed, last, curve, old, new in pool.imap_unordered(life, [(x, 21 + s, seconds) for x in pulls for s in range(n)], chunksize=1):
            print(f"pull {pull:>3.0f} {seed} exam pull {last:.0f} | by tenths {curve} | before: pulled {old[0][0]:.2f} free {old[0][1]:.2f} light {old[1].round()} | after: pulled {new[0][0]:.2f} free {new[0][1]:.2f} light {new[1].round()}", flush=True)
    print(round(time.time() - t), "s")
