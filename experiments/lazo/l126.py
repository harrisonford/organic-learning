"""L126: in L123 the brain learned to go along with the pull. Its two teachers (AOTU025) are silent when the dot is behind, from 150 deg on (look_behind.py): to lose it is a relief. Here the rule also hears the cells that say
"I see it" (CB0732, PVLP099), the signal of L35 and of the arm "both" of L91: to lose the dot hurts. Everything else is the arm "both" of L123, which is its control: the cord knows the inverted body, 120 deg/s from the first second.
sight      "I see it" minus twice AOTU025
sightnone  the same signal, no pull
python -m experiments.lazo.l126 FOLDER_OF_F03_LIVES sight,sightnone [n lives] [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l65, l68, l98, l123
from .teach import SIGHT

OUT, G = Path("out/lazo/l126"), l02.G


def life(job):
    arm, seed, seconds = job
    side, rider = 1 if seed % 2 else -1, l123.Rider(seed, True)
    p = l65.rule(G["net"][0], 20 + seed, 300., "turns")
    p.a, p.ga = np.flatnonzero(np.isin(G["fly"].type, SIGHT)), 1.
    last = side * 120.
    old = l123.exam(rider, None, last)
    err = rider.ride(p.b, l02.path(8300 + seed, seconds), 0. if arm == "sightnone" else last, p.goal, p.own, p)[1]
    new = l123.exam(rider, p.m, last)
    np.savez(OUT / f"{arm}_{seed}", err=err, m=p.m, pull=last, follow=[old[0], new[0]], turn=[old[1], new[1]])
    return arm, seed, last, (np.abs(err).reshape(-1, len(err) // 10) < 60).mean(1).round(2), old, new


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, G["folder"], arms = time.time(), sys.argv[1], sys.argv[2].split(",")
    n, seconds = int(sys.argv[3]) if len(sys.argv) > 3 else 7, float(sys.argv[4]) if len(sys.argv) > 4 else 600.
    OUT.mkdir(parents=True, exist_ok=True)
    l68.ready()
    l98.setup("steady")
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, pull, curve, old, new in pool.imap_unordered(life, [(a, 21 + s, seconds) for a in arms for s in range(n)], chunksize=1):
            print(f"{arm:<9} {seed} exam pull {pull:.0f} | by tenths {curve} | before: pulled {old[0][0]:.2f} free {old[0][1]:.2f} light {old[1].round()} | after: pulled {new[0][0]:.2f} free {new[0][1]:.2f} light {new[1].round()}", flush=True)
    print(round(time.time() - t), "s")
