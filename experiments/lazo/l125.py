"""L125: the life of L123 (the cord knows the inverted body, the brain learns awake to stand against a pull) learned to go along with the pull. look_shake.py: the see-saw with which the brain tries moves this robot 71 deg/s,
and the pull was 120, so no try ever brought the target back; the only relief was to lose it behind. Here the pull grows by steps smaller than what a try can move.
slow    40, 80 and 120 deg/s, a third of the life each
none    no pull: does the rule spoil, through the cord, what the cord already does well?
40      40 all along
The control is the arm "both" of L123: 120 from the first second. Same seeds, same time, same exams (with 120 and without; 40 also with its own).
python -m experiments.lazo.l125 FOLDER_OF_F03_LIVES slow,none,40 [n lives] [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l65, l68, l98, l123

OUT, G, STEPS = Path("out/lazo/l125"), l02.G, dict(slow=(40., 80., 120.), none=(0.,), **{"40": (40.,)})


def life(job):
    arm, seed, seconds = job
    side, rider, steps = 1 if seed % 2 else -1, l123.Rider(seed, True), STEPS[arm]
    p = l65.rule(G["net"][0], 20 + seed, 300., "turns")
    path, last = l02.path(8300 + seed, seconds), side * (steps[-1] or 120.)
    pull = side * np.repeat(steps, -(-len(path) // len(steps)))[:len(path)]
    old = l123.exam(rider, None, last)
    err = rider.ride(p.b, path, pull, p.goal, p.own, p)[1]
    new = l123.exam(rider, p.m, last)
    np.savez(OUT / f"{arm}_{seed}", err=err, m=p.m, pull=pull, follow=[old[0], new[0]], turn=[old[1], new[1]])
    return arm, seed, last, (np.abs(err).reshape(-1, len(err) // 12) < 60).mean(1).round(2), old, new


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, G["folder"], arms = time.time(), sys.argv[1], sys.argv[2].split(",")
    n, seconds = int(sys.argv[3]) if len(sys.argv) > 3 else 7, float(sys.argv[4]) if len(sys.argv) > 4 else 600.
    OUT.mkdir(parents=True, exist_ok=True)
    l68.ready()
    l98.setup("steady")
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, pull, curve, old, new in pool.imap_unordered(life, [(a, 21 + s, seconds) for a in arms for s in range(n)], chunksize=1):
            print(f"{arm:<5} {seed} exam pull {pull:.0f} | by twelfths {curve} | before: pulled {old[0][0]:.2f} free {old[0][1]:.2f} light {old[1].round()} | after: pulled {new[0][0]:.2f} free {new[0][1]:.2f} light {new[1].round()}", flush=True)
    print(round(time.time() - t), "s")
