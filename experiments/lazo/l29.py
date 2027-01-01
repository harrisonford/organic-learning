"""L29: the consequence comes from the brain's own cells instead of the program. Inverted body, 15 minutes, calm rule of L06, clean minute.
front: three cells that fire only with the object in front (CB1080 and the two CB0739 of the right side), found by scanning the brain.
lent: the same signal, but the one that the next seed's brain heard in its own life. Run front first. Same rule and same scale in both.
python -m experiments.lazo.l29 front|lent SEEDS [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02
from .l05 import episode
from .l18 import clean
from .learn import Plastic
from .world import STEP

OUT = Path("out/lazo/l29")
CELLS = [720575940623318280, 720575940617520413, 720575940630310431]      # FlyWire v783 ids
UNIT, TAU = .29 / 18.4, .1                                      # what both eyes saw per Hz of the front cells, measured once; s
PATHS = (124, 125, 126)                                         # new
G = l02.G


class Inner(Plastic):
    """the rule of learn.py with the consequence read from spikes"""
    def listen(self, cells):
        self.ear, self.heard = cells, 0.
        return self

    def step(self, n, consequence=None):
        self.heard += (n[self.ear].mean() / STEP - self.heard) * STEP / TAU
        super().step(n, self.heard * UNIT)


def life(job):
    arm, seed, seconds = job
    f = G["fly"]
    ear, lent = np.flatnonzero(np.isin(f.ids, CELLS)), None
    base = G["net"][0].twin(seed)
    p = (Inner if arm == "front" else Plastic)(base.twin(seed), G["read"], G["lc"], 300., seed, calm=True)
    if arm == "front":
        p.listen(ear)
    else:
        with np.load(OUT / f"front_{seed % 7 + 41}.npz") as z:      # 41 hears 47, 42 hears 41 and so on
            lent = z["used"]
    err, used = episode(p.b, p, 500 + seed, seconds, -1, slips=lent)
    where = np.array(p.where, "f4")
    after = [clean(base, p.m, s, -1) for s in PATHS] if seconds >= 60 else []
    np.savez(OUT / f"{arm}_{seed}", err=err, used=used, m=p.m, snaps=np.array(p.snaps, "f4"), where=where, after=after)
    f_ = np.abs(err) < 60
    return arm, seed, len(ear), after, [round(float(x.mean()), 2) for x in np.array_split(f_, 15)], [round(float(used[k].mean()), 3) if k.any() else 0. for k in (f_, ~f_)], round(float(np.hypot(*where[-1])), 2)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, seconds = time.time(), float(sys.argv[3]) if len(sys.argv) > 3 else 900
    OUT.mkdir(parents=True, exist_ok=True)
    l02.ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(life, [(sys.argv[1], int(s), seconds) for s in sys.argv[2].split(",")], chunksize=1):
            print(f"{r[0]} seed {r[1]} ({r[2]} cells)  clean minute {np.mean(r[3]) if r[3] else 0:.2f} {r[3]}  while learning {r[4]}  signal in front, elsewhere {r[5]}  ends {r[6]} m from the centre", flush=True)
    print(round(time.time() - t), "s")
