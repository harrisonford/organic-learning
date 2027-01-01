"""L42: the brain hears only "it is getting away", the two AOTU025. L39 found that this is enough for the inverted body. Does it teach the body
that it has, or does it always push the same way?
normal: newborn brains in their own body, learning all the time. lent: inverted body, the signal of the next seed's life in L39 slip.
bare: inverted body with the first eye only, LC10a. Lives of 15 minutes on the pivot, attempts of the program, as L39.
python -m experiments.lazo.l42 normal|lent|bare SEEDS [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35
from .l39 import Part
from .learn import Plastic
from .teach import SLIP, WEIGHT

OUT, PATHS = Path("out/lazo/l42"), (155, 156, 157)
SIGN = dict(normal=1, lent=-1, bare=-1)
G = l02.G


class Bare(l35.Eye):
    """the first eye: LC10a sees, the others stay dark"""
    def __call__(self, lum):
        hz = super().__call__(lum)
        hz[len(G["lc"]):] = 0
        return hz


def life(job):
    arm, seed, seconds = job
    f, base, lent, sign = G["fly"], G["net"][0].twin(seed), None, SIGN[arm]
    if arm == "bare":
        l35.Eye = Bare                                          # one process per life
    if arm == "lent":
        p = Plastic(base.twin(seed), G["read"], G["lc"], 300., seed, calm=True)
        with np.load(f"out/lazo/l39/slip_{seed % 7 + 41}.npz") as z:
            lent = z["used"]
    else:
        p = Part(base.twin(seed), G["read"], G["lc"], 300., seed, calm=True).listen(np.arange(1), np.flatnonzero(np.isin(f.type, SLIP)), 0., WEIGHT)
    err, used, where, snaps = l35.ride(p.b, 500 + seed, seconds, sign, p, lent, pivot=True)
    after = [l35.clean(base, p.m, s, sign) for s in PATHS] if seconds >= 60 else []
    np.savez(OUT / f"{arm}_{seed}", err=err, used=used, where=where, snaps=snaps, m=p.m, after=after)
    front = np.abs(err) < 60
    return arm, seed, dict(clean=after, learning=[round(float(x.mean()), 2) for x in np.array_split(front, 15)],
                           signal=[round(float(used[k].mean()), 2) if k.any() else 0. for k in (front, ~front)])


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, seconds = time.time(), sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 900
    OUT.mkdir(parents=True, exist_ok=True)
    l02.ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, r in pool.imap_unordered(life, [(arm, int(s), seconds) for s in sys.argv[2].split(",")], chunksize=1):
            print(arm, seed, "  ".join(f"{k} {np.mean(v) if len(v) else 0:.2f} {v}" for k, v in r.items()), flush=True)
    print(round(time.time() - t), "s")
