"""L69: is it the silence of the steering cells that keeps a hurt body from recovering whole? In L57 the brains of L52 came back from .53 to .67 under a steady
pull. To hold against it they need a steady turn the other way, and a silent cell cannot turn less than it does. Here all is L57 (same brains, seeds, pull, exams)
and the steering cells have the resting activity of L55, 9 mV, while it lives and in the exams.
before: no life, only the exams. hurt: 15 minutes more with the pull. L57 before and hurt are the arms without resting activity.
lent: as hurt, with the signal of the life two seeds on, pulled to the same side.
python -m experiments.lazo.l69 before|hurt|lent SEEDS [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35, l45, l57, l61, l65
from .l37 import Burst
from .l45 import PULL, Hurt
from .l48 import ready
from .learn import SIZE

OUT = Path("out/lazo/l69")
G = l02.G


def exam(base, m, path, pull):
    Hurt.pull = pull
    return l65.clean(base, m, path)


def life(job):
    arm, seed, seconds = job
    base, pull, l35.Rover = G["net"][0].twin(seed), PULL if seed % 2 else -PULL, Hurt        # one process per life
    with np.load(l57.FROM.format(seed)) as z:
        m = z["m"]
    err, sizes, lived = np.zeros(0), np.zeros(0), {}
    if arm != "before":
        p, Hurt.pull, lent = l61.rule(base, 5700 + seed, 300., m), pull, None                # l61.rule: L52 with the resting activity
        if arm == "lent":
            with np.load(OUT / f"hurt_{seed + 2 if seed < 46 else 88 - seed}.npz") as z:
                lent = z["used"]

            def step(n, consequence):                                                        # as in L57
                Burst.step(p, n, consequence)
                p.sizes.append(p.size() / SIZE)
            p.step = step
        err, used, where, snaps = l35.ride(p.b, 5700 + seed, seconds, -1, p, lent, pivot=True)
        m, sizes = p.m.copy(), np.array(p.sizes, "f4")
        lived = dict(err=err, used=used, where=where, snaps=snaps, sizes=sizes)
        del p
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
