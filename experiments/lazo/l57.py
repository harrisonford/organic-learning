"""L57: hurt in the middle of its life. It replaces L45. The brains of L52 calm know the inverted body and are at rest; then the body starts to pull to one
side at 180 deg/s all the time, as a fly walks after losing a leg (Isakov et al. 2016), and nobody says so. Odd seeds are pulled left, even ones right.
hurt: 15 minutes more, learning as in L52. lent: the same with the signal of the life two seeds on, pulled to the same side. before: no life, only the exam.
Exam, without attempts: with its own pull, with the pull to the other side and with none.
python -m experiments.lazo.l57 hurt|lent|before SEEDS [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35, l45
from .l37 import Burst
from .l45 import PULL, Hurt, exam
from .l48 import ready
from .l52 import Settles
from .learn import SIZE
from .teach import SLIP, WEIGHT

OUT, FROM = Path("out/lazo/l57"), "out/lazo/l52/calm_{}.npz"
G = l02.G


def life(job):
    arm, seed, seconds = job
    base, pull, lent, l35.Rover = G["net"][0].twin(seed), PULL if seed % 2 else -PULL, None, Hurt        # one process per life
    with np.load(FROM.format(seed)) as z:
        m = z["m"]
    err, sizes, lived = np.zeros(0), np.zeros(0), {}
    if arm != "before":
        p = Settles(base.twin(5700 + seed), G["read"], G["lc"], 300., 5700 + seed).listen(np.arange(1), np.flatnonzero(np.isin(G["fly"].type, SLIP)), 0., WEIGHT)
        p.sizes, p.m[:], Hurt.pull = [], m, pull
        p.put()
        if arm == "lent":
            with np.load(OUT / f"hurt_{seed + 2 if seed < 46 else 88 - seed}.npz") as z:
                lent = z["used"]

            def step(n, consequence):
                Burst.step(p, n, consequence)
                p.sizes.append(p.size() / SIZE)
            p.step = step
        err, used, where, snaps = l35.ride(p.b, 5700 + seed, seconds, -1, p, lent, pivot=True)
        m, sizes = p.m, np.array(p.sizes, "f4")
        lived = dict(err=err, used=used, where=where, snaps=snaps, sizes=sizes)
    r = {k: [exam(base, m, s, v) for s in l45.PATHS] for k, v in (("own", pull), ("other", -pull), ("none", 0.))} if seconds >= 60 else {}
    np.savez(OUT / f"{arm}_{seed}", m=m, **lived, **r)
    part = lambda x: [round(float(y.mean()), 2) for y in np.array_split(x, 15)] if len(x) else []
    return arm, seed, dict(r, living=part(np.abs(err) < 60), attempts=part(sizes))


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, seconds = time.time(), sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 900
    OUT.mkdir(parents=True, exist_ok=True)
    ready("two")
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, r in pool.imap_unordered(life, [(arm, int(s), seconds) for s in sys.argv[2].split(",")], chunksize=1):
            print(arm, seed, "  ".join(f"{k} {np.mean(v) if len(v) else 0:.2f} {v}" for k, v in r.items()), flush=True)
    print(round(time.time() - t), "s")
