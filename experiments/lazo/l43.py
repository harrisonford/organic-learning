"""L43: the least that has worked, all at once and in both bodies. The attempts start in CB0500 and each steering cell takes credit only for what it
felt (L41); the rule hears only the two AOTU025, "it is getting away" (L39). The attempts keep their size: nothing tells the brain that it knows.
inverted, normal: hears its own cells, in that body. lent: inverted body, the signal of the next seed's inverted life. Run inverted first.
python -m experiments.lazo.l43 inverted|normal|lent SEEDS [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l41
from .l35 import clean, ride
from .l37 import Burst
from .l39 import Part
from .teach import SLIP, WEIGHT

OUT, PATHS = Path("out/lazo/l43"), (158, 159, 160)
G = l02.G


class Least(Part, Burst):
    peak = l41.PEAK


def life(job):
    arm, seed, seconds = job
    f, base, lent, sign = G["fly"], G["net"][0].twin(seed), None, 1 if arm == "normal" else -1
    p = Least(base.twin(seed), G["read"], G["lc"], 300., seed).listen(np.arange(1), np.flatnonzero(np.isin(f.type, SLIP)), 0., WEIGHT)
    if arm == "lent":
        with np.load(OUT / f"inverted_{seed % 7 + 41}.npz") as z:
            lent = z["used"]
        p.step = lambda n, consequence: Burst.step(p, n, consequence)
    err, used, where, snaps = ride(p.b, 500 + seed, seconds, sign, p, lent, pivot=True)
    after = [clean(base, p.m, s, sign) for s in PATHS] if seconds >= 60 else []
    np.savez(OUT / f"{arm}_{seed}", err=err, used=used, where=where, snaps=snaps, m=p.m, after=after)
    return arm, seed, dict(clean=after, learning=[round(float(x.mean()), 2) for x in np.array_split(np.abs(err) < 60, 15)]), \
        sorted({str(t) for t in f.type[p.goal[p.post]][np.abs(p.m - 1) > 1e-6]})


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, seconds = time.time(), sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 900
    OUT.mkdir(parents=True, exist_ok=True)
    l41.ready()
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, r, moved in pool.imap_unordered(life, [(arm, int(s), seconds) for s in sys.argv[2].split(",")], chunksize=1):
            print(arm, seed, "  ".join(f"{k} {np.mean(v) if len(v) else 0:.2f} {v}" for k, v in r.items()), "| moved onto", *moved, flush=True)
    print(round(time.time() - t), "s")
