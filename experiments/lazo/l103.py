"""L103: nobody tells the brain which cells teach. Until now the rule hears the two AOTU025, that I picked. Here, before birth, each brain is held still while the target sweeps past its
whole eye, and its teachers are the central cells that say "it is to one side" (the criterion of L74, look_teachers.py: over 3 Hz on that side, three times as much as ahead and as on the
other side, twice running). Their mean takes the place of the mean of the two, with the same weight. Then the life of L99: four bodies, search at 8 mV that never changes.
any: the control, as many central cells of the same sides that fire over 2 Hz somewhere in the sweep and do not say so (over 3 there are too few).
python -m experiments.lazo.l103 own|any|exam|examany SEEDS [seconds per stage]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l65, l68, l73, l98
from .look_teachers import chosen

G = l02.G


def teachers(arm, seed):
    both, more = chosen(seed)
    if arm == "own":
        return np.flatnonzero(both.any(0))
    f, hz, rng = G["fly"], more(), np.random.default_rng(10350 + seed)
    fires = (hz.max(0) > 2) & (f.kind == "central") & ~both.any(0) & (f.type != "AOTU025") & ~np.isin(f.type, ("CB0757", "LAL124"))
    return np.concatenate([rng.choice(np.flatnonzero(fires & (f.side == s)), int((both.any(0) & (f.side == s)).sum()), replace=False) for s in ("left", "right")])


def life(job):
    arm, seed, *_ = job
    ear, rule = teachers(arm, seed), l65.rule                   # one process per life
    np.save(l73.OUT / f"teachers_{seed}", ear)

    def hears(*a, **k):
        p = rule(*a, **k)
        p.bad = ear
        return p
    l65.rule = hears
    return l73.life(("own", *job[1:]))


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, seconds = time.time(), sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 600
    l68.ready()
    l98.setup("steady")
    l73.OUT = Path("out/lazo/l103" + ("any" if arm.endswith("any") else "") + ("" if seconds == 600 else "_short"))
    l73.OUT.mkdir(parents=True, exist_ok=True)
    jobs = [("exam" if arm.startswith("exam") else arm, int(s), "six", seconds) for s in sys.argv[2].split(",")]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for _, seed, *r in pool.imap_unordered(l73.exam if arm.startswith("exam") else life, jobs, chunksize=1):
            print(f"{arm} life {seed}" + (f"  exam without pull, first, second: born {r[0][0]}" if len(r) == 1 else f"  {len(np.load(l73.OUT / f'teachers_{seed}.npy'))} teachers"))
            for k, name in enumerate(l73.STAGES):
                print(f"    {name:<10} " + (f"exam {r[0][k + 1]}" if len(r) == 1 else f"in front by fifths {r[0][k]}  attempts {r[1][k]}"), flush=True)
    print(round(time.time() - t), "s")
