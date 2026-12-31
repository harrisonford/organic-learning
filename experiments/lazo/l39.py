"""L39: which part of the signal of L35 teaches, and would any cells do? Same lives as L35 own, but the rule hears
sight: only "I see it". slip: only minus twice "it is getting away". any: three cell types drawn at random for each seed among those that were
active in the scan of L34, two in the place of "I see it" and one in the place of "it is getting away", each scaled to fire as much as what it replaces.
python -m experiments.lazo.l39 sight|slip|any SEEDS [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02
from .l35 import MORE, TAU, UNIT, clean, ride
from .learn import Plastic
from .teach import SIGHT, SLIP, WEIGHT
from .world import STEP

OUT, SCAN = Path("out/lazo/l39"), "out/lazo/teach_LC11+LC21+LC26+LC12.npz"
PATHS = (139, 140, 141)                                         # those of L35, to compare
G = l02.G


def drawn(seed):
    """three active types, and their Hz in the scan. Out: the cells that the eye drives, the two signals and the ten steering cells"""
    with np.load(SCAN) as z:
        name, hz = z["type"].astype(str), dict(zip(z["type"].astype(str), z["hz"]))
    steer = {str(t) for s in G["read"].values() for ix, _ in s for t in G["fly"].type[ix]}
    out = {"", "-", "nan", "PROGRAM", "SIGHT-SLIP", "LC10a", *MORE, *SIGHT, *SLIP, *steer}
    pick = np.random.default_rng(3900 + seed).choice(sorted(t for t in name if t not in out and hz[t] > .3), 3, replace=False)
    return [str(t) for t in pick], hz


class Part(Plastic):
    """the rule hears spikes: a for, b against, each with its gain"""
    def listen(self, a, b, ga=1., gb=WEIGHT):
        self.a, self.bad, self.ga, self.gb, self.heard = a, b, ga, gb, 0.
        return self

    def step(self, n, consequence=None):
        y = (self.ga * n[self.a].mean() - self.gb * n[self.bad].mean()) / STEP
        self.heard += (y - self.heard) * STEP / TAU
        super().step(n, self.heard * UNIT)


def life(job):
    arm, seed, seconds = job
    f, base = G["fly"], G["net"][0].twin(seed)
    at = lambda *t: np.flatnonzero(np.isin(f.type, t))
    p, types = Part(base.twin(seed), G["read"], G["lc"], 300., seed, calm=True), []
    if arm == "any":
        types, hz = drawn(seed)
        mean = lambda ts: np.average([hz[t] for t in ts], weights=[len(at(t)) for t in ts])
        p.listen(at(*types[:2]), at(types[2]), mean(SIGHT) / mean(types[:2]), WEIGHT * mean(SLIP) / mean(types[2:]))
    else:
        p.listen(at(*SIGHT), at(*SLIP), arm == "sight", WEIGHT * (arm == "slip"))
    err, used, where, snaps = ride(p.b, 500 + seed, seconds, -1, p, pivot=True)
    after = [clean(base, p.m, s, -1) for s in PATHS] if seconds >= 60 else []
    np.savez(OUT / f"{arm}_{seed}", err=err, used=used, where=where, snaps=snaps, m=p.m, after=after, types=types)
    front = np.abs(err) < 60
    return arm, seed, types, dict(clean=after, learning=[round(float(x.mean()), 2) for x in np.array_split(front, 15)],
                                  signal=[round(float(used[k].mean()), 2) if k.any() else 0. for k in (front, ~front)])


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, seconds = time.time(), sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 900
    OUT.mkdir(parents=True, exist_ok=True)
    l02.ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, types, r in pool.imap_unordered(life, [(arm, int(s), seconds) for s in sys.argv[2].split(",")], chunksize=1):
            print(arm, seed, *types, " ".join(f"{k} {np.mean(v) if len(v) else 0:.2f} {v}" for k, v in r.items()), flush=True)
    print(round(time.time() - t), "s")
