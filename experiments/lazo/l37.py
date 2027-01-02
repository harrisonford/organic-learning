"""L37: the attempts start in the central complex and not in the program. The life of L33 inverted, on the pivot, with turns that begin in the PFL3:
a goal that wanders, and wanders less the better it goes, makes the PFL3 of one side fire, and the fly's wiring makes the turn. Without attempt they are
silent, as the rest of this model: firing evenly they pull to the left (L37.md), unlike L13.
central: each steering cell is told the attempt. other: it is told a different wandering of the same size, so nothing links what it did to what it is told.
python -m experiments.lazo.l37 central|other SEEDS [seconds]   or   swing HZ HZ ..."""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l13
from .learn import HOLD, SIZE, Plastic
from .l05 import STEP
from .l17 import when
from .l18 import clean
from .l33 import raised

OUT = Path("out/lazo/l37")
PEAK, PATHS = 30., (143, 144, 145)                              # Hz of the PFL3 for an attempt of the usual size; new paths
G = l02.G


class Burst(l13.Central):
    """a goal to the left makes the right PFL3 fire, one to the right the left ones"""
    peak = PEAK

    def own(self):
        k = STEP / HOLD
        self.z += -self.z * k + np.sqrt(2 * k) * self.rng.normal()
        z = self.z * self.size() / SIZE
        self.b.next = (self.peak * max(0., -z), self.peak * max(0., z))
        self.noise = SIZE * z * self.turn
        return 0.


class Other(Burst):
    """the cells are told a wandering that is not the one that moved the robot"""
    far, told = None, 0.

    def own(self):
        r = super().own()
        self.far = self.far or np.random.default_rng(10 ** 6 + int(self.rng.bit_generator.state["state"]["state"] % 10 ** 6))
        k = STEP / HOLD
        self.told += -self.told * k + np.sqrt(2 * k) * self.far.normal()
        self.noise = self.told * self.size() * self.turn
        return r


def swing(hz):
    """how the turn command moves with nothing in view, Hz between the sides. 0: the attempts of the program"""
    b = G["net"][0].twin(4)
    p = (Burst if hz else Plastic)(b, G["read"], G["lc"], 0., 4, learn=False)
    p.peak, d, rate = hz, [], np.zeros(2)
    for _ in range(round(20 / STEP)):
        mv = p.own()
        n = b.run(STEP * 1e3, [], [], p.goal, mv)
        rate += (np.array([sum(s * n[ix].mean() for ix, s in G["read"][k]) for k in ("left", "right")]) / STEP - rate) * STEP / .05
        d.append(rate[0] - rate[1])
    return hz, round(float(np.mean(d[50:])), 1), round(float(np.std(d[50:])), 1)


def life(job):
    arm, seed, seconds = job
    base = G["net"][0].twin(seed)
    p = (Burst if arm == "central" else Other)(base.twin(seed), G["read"], G["lc"], 300., seed, calm=True)
    err, where, snaps = raised(p.b, p, 500 + seed, seconds, -1, True)
    after = [clean(base, p.m, s, -1) for s in PATHS] if seconds >= 60 else []
    np.savez(OUT / f"{arm}_{seed}", err=err, where=where, snaps=snaps, m=p.m, after=after)
    return arm, seed, dict(clean=after, learning=[round(float(x.mean()), 2) for x in np.array_split(np.abs(err) < 60, 15)], s=[round(when(err))])


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    l13.ready(PEAK, False)
    if sys.argv[1] == "swing":
        with mp.get_context("fork").Pool(5) as pool:
            sys.exit(print("Hz of the PFL3, lean, swing", pool.map(swing, [float(x) for x in sys.argv[2:]])))
    t, arm, seconds = time.time(), sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 900
    OUT.mkdir(parents=True, exist_ok=True)
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, r in pool.imap_unordered(life, [(arm, int(s), seconds) for s in sys.argv[2].split(",")], chunksize=1):
            print(arm, seed, "  ".join(f"{k} {np.mean(v) if len(v) else 0:.2f} {v}" for k, v in r.items()), flush=True)
    print(round(time.time() - t), "s")
