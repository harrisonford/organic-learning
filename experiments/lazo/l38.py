"""L38: both at once. The attempts start in the PFL3 (L37) and the brain judges by itself how it goes (L35). Inverted body, pivot, 15 minutes.
The calm is set to what this signal is worth with the target in front, .16 in the lives of L35, as MET was set for the program's signal.
whole: hears its own cells. lent: the same signal, from the life of the next seed. Run whole first.
python -m experiments.lazo.l38 whole|lent SEEDS [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l13
from .l17 import when
from .l35 import Judge, clean, ride
from .l37 import PEAK, Burst
from .learn import SIZE
from .teach import SIGHT, SLIP

OUT = Path("out/lazo/l38")
MET, PATHS = .16, (146, 147, 148)
G = l02.G


class Whole(Judge, Burst):
    def size(self):
        return SIZE * np.clip(2 * (1 - self.well / MET), .1, 1)


def life(job):
    arm, seed, seconds = job
    f, base, lent = G["fly"], G["net"][0].twin(seed), None
    p = Whole(base.twin(seed), G["read"], G["lc"], 300., seed, calm=True).listen(*(np.flatnonzero(np.isin(f.type, t)) for t in (SIGHT, SLIP)))
    if arm == "lent":
        with np.load(OUT / f"whole_{seed % 7 + 41}.npz") as z:
            lent = z["used"]
        p.step = lambda n, consequence: Burst.step(p, n, consequence)
    err, used, where, snaps = ride(p.b, 500 + seed, seconds, -1, p, lent, pivot=True)
    after = [clean(base, p.m, s, -1) for s in PATHS] if seconds >= 60 else []
    np.savez(OUT / f"{arm}_{seed}", err=err, used=used, where=where, snaps=snaps, m=p.m, after=after)
    front = np.abs(err) < 60
    return arm, seed, dict(clean=after, learning=[round(float(x.mean()), 2) for x in np.array_split(front, 15)], s=[round(when(err))],
                           signal=[round(float(used[k].mean()), 2) if k.any() else 0. for k in (front, ~front)])


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, seconds = time.time(), sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 900
    OUT.mkdir(parents=True, exist_ok=True)
    l13.ready(PEAK, False)
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, r in pool.imap_unordered(life, [(arm, int(s), seconds) for s in sys.argv[2].split(",")], chunksize=1):
            print(arm, seed, "  ".join(f"{k} {np.mean(v) if len(v) else 0:.2f} {v}" for k, v in r.items()), flush=True)
    print(round(time.time() - t), "s")
