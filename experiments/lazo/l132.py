"""L132: each steering cell takes credit only for what it did not foresee (foresee.py). The brain on top of Fable's cord (the inverted body, learned asleep), the 45 output cells that the map names (L129), eleven times slower (L131).
foresee   with it
slow      without it, the control
half      without it and half as fast: is the remedy only to learn less?
quick     nothing foreseen: only what changes within .2 s counts as a try
Ten minutes, pull of 0 or 120 deg/s. Exams before and after, nothing learns: following with the pull and without, and the light of threats that were never lived.
The noise and the path of the dot are not those of the looks in which the rate of the prediction was chosen. python -m experiments.lazo.l132 FOLDER_OF_F03_LIVES foresee:0,foresee:120,slow:120 [lives: 21,22] [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129, l131
from .foresee import foresees, quick

OUT, G, RATE = Path("out/lazo/l132"), l02.G, .1


def rule(arm, seed):
    p = l131.rule("slow", 1000 + seed)
    p.eta *= .5 if arm == "half" else 1.
    return foresees(p, RATE) if arm == "foresee" else quick(p) if arm == "quick" else p


def life(job):
    (arm, pull), seed, seconds = job
    side, rider = 1 if seed % 2 else -1, l123.Rider(seed, True)
    l129.awake(seed, l88.RATE)
    p, last = rule(arm, seed), side * (pull or 120.)
    old = l123.exam(rider, None, last)
    err = rider.ride(p.b, l02.path(13200 + seed, seconds), side * pull, p.goal, p.own, p)[1]
    new = l123.exam(rider, p.m, last)
    np.savez(OUT / f"{arm}_{pull:.0f}_{seed}", err=err, m=p.m, goal=p.goal, pull=side * pull, follow=[old[0], new[0]], turn=[old[1], new[1]], foreseen=getattr(p, "f_sq", np.zeros(2)))
    return arm, pull, seed, last, (np.abs(err).reshape(-1, len(err) // 10) < 60).mean(1).round(2), old, new


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, G["folder"] = time.time(), sys.argv[1]
    arms = [(x.split(":")[0], float(x.split(":")[1])) for x in sys.argv[2].split(",")]
    seeds, seconds = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else range(21, 28), float(sys.argv[4]) if len(sys.argv) > 4 else 600.
    OUT = OUT if seconds == 600 else Path("out/tmp/l132")
    OUT.mkdir(parents=True, exist_ok=True)
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, pull, seed, last, curve, old, new in pool.imap_unordered(life, [(a, s, seconds) for a in arms for s in seeds], chunksize=1):
            print(f"{arm:<7} pull {pull:>3.0f} {seed} exam pull {last:.0f} | by tenths {curve} | before: pulled {old[0][0]:.2f} free {old[0][1]:.2f} light {old[1].round()} | after: pulled {new[0][0]:.2f} free {new[0][1]:.2f} light {new[1].round()}", flush=True)
    print(round(time.time() - t), "s")
