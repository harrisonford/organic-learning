"""L45: a hurt body. It turns the wrong way round and, on top, pulls to one side at 180 deg/s all the time, as a fly walks after losing a leg (Isakov et al. 2016).
Odd seeds are pulled to the left, even ones to the right. The learning is that of L43 or L44: attempts from CB0500, local credit, the rule hears two AOTU025.
hurt: from birth in that body, hears its own cells. lent: the signal of the life two seeds on, pulled to the same side.
healthy: no life, only the exam in the hurt body of the brains that learned the inverted body without the pull (L43 inverted).
Every brain is also examined with the pull to the other side and with none: does it know its own body, or any?
python -m experiments.lazo.l45 hurt|lent|healthy SEEDS [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35, l41
from .l37 import Burst
from .l43 import Least
from .learn import Plastic
from .teach import SLIP, WEIGHT
from .world import Rover

OUT, PATHS, PULL = Path("out/lazo/l45"), (173, 174, 175), 180.
G = l02.G


class Hurt(Rover):
    pull = 0.

    def drive(self, speed, turn):
        super().drive(speed, turn + self.pull)


def exam(base, m, path, pull):
    b, Hurt.pull = base.twin(300 + path), pull
    Plastic(b, G["read"], G["lc"], 0., 1, learn=False).put(m)
    return round(float((np.abs(l35.ride(b, path, 60, -1, spin=120. * (path % 3))[0][500:]) < 60).mean()), 2)


def life(job):
    arm, seed, seconds = job
    base, pull, lent, l35.Rover = G["net"][0].twin(seed), PULL if seed % 2 else -PULL, None, Hurt        # one process per life
    if arm == "healthy":
        m, err, lived = np.load(f"out/lazo/l43/inverted_{seed}.npz")["m"], np.zeros(0), {}
    else:
        p, Hurt.pull = Least(base.twin(seed), G["read"], G["lc"], 300., seed).listen(np.arange(1), np.flatnonzero(np.isin(G["fly"].type, SLIP)), 0., WEIGHT), pull
        if arm == "lent":
            with np.load(OUT / f"hurt_{seed + 2 if seed < 46 else 88 - seed}.npz") as z:
                lent = z["used"]
            p.step = lambda n, consequence: Burst.step(p, n, consequence)
        err, used, where, snaps = l35.ride(p.b, 500 + seed, seconds, -1, p, lent, pivot=True)
        m = p.m
        lived = dict(err=err, used=used, where=where, snaps=snaps)
    r = {k: [exam(base, m, s, v) for s in PATHS] for k, v in (("own", pull), ("other", -pull), ("none", 0.))} if seconds >= 60 else {}
    np.savez(OUT / f"{arm}_{seed}", m=m, **lived, **r)
    return arm, seed, dict(r, learning=[round(float(x.mean()), 2) for x in np.array_split(np.abs(err) < 60, 15)] if len(err) else [])


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, seconds = time.time(), sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 900
    OUT.mkdir(parents=True, exist_ok=True)
    l41.ready()
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, r in pool.imap_unordered(life, [(arm, int(s), seconds) for s in sys.argv[2].split(",")], chunksize=1):
            print(arm, seed, "  ".join(f"{k} {np.mean(v) if len(v) else 0:.2f} {v}" for k, v in r.items()), flush=True)
    print(round(time.time() - t), "s")
