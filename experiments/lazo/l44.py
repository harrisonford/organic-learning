"""L44: the brain tries as much as the target slips away from it. As L43 (attempts from CB0500, local credit, the rule hears only the two AOTU025), but the
size of the attempts is how much those same two cells have fired over the last 15 s, against what they fire in a newborn that has the wrong body.
A brain at birth starts without attempts. Lives of 30 minutes on the pivot; the synapses of every fourth minute are examined afterwards, without attempts.
calm: inverted body. normal: normal body. full: inverted body, attempts always whole, as L43.
python -m experiments.lazo.l44 calm|normal|full SEEDS [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l41
from .l35 import clean, ride
from .l43 import Least
from .learn import SIZE, Plastic
from .teach import SLIP, WEIGHT

OUT, PATHS = Path("out/lazo/l44"), (164, 165, 166)
TROUBLE = .07                                                   # the signal of a newborn in the inverted body (paths 161 and 162: .069 to .076)
G = l02.G


class Uneasy(Least):
    """well: the mean of the signal over 15 s, below zero while the target slips away"""
    def size(self):
        return SIZE * float(np.clip(-self.well / TROUBLE, 0, 1))

    def step(self, n, consequence=None):
        super().step(n, consequence)
        self.sizes.append(self.size() / SIZE)


def exam(base, m, path, sign, seconds=30):
    b = base.twin(300 + path)
    Plastic(b, G["read"], G["lc"], 0., 1, learn=False).put(m)
    return round(float((np.abs(ride(b, path, seconds, sign, spin=120. * (path % 3))[0][500:]) < 60).mean()), 2)


def life(job):
    arm, seed, seconds = job
    base, sign = G["net"][0].twin(seed), 1 if arm == "normal" else -1
    p = (Least if arm == "full" else Uneasy)(base.twin(seed), G["read"], G["lc"], 300., seed)
    p.listen(np.arange(1), np.flatnonzero(np.isin(G["fly"].type, SLIP)), 0., WEIGHT).sizes = []
    err, used, where, snaps = ride(p.b, 500 + seed, seconds, sign, p, pivot=True)
    after = [clean(base, p.m, s, sign) for s in PATHS] if seconds >= 60 else []
    kept = [exam(base, m, 167, sign) for m in snaps[4::4]]
    np.savez(OUT / f"{arm}_{seed}", err=err, used=used, where=where, snaps=snaps, m=p.m, after=after, kept=kept, sizes=np.array(p.sizes, "f4"))
    part = lambda x, k: [round(float(y.mean()), 2) for y in np.array_split(x, k)] if len(x) else []
    return arm, seed, dict(clean=after, kept=kept, living=part(np.abs(err) < 60, 15), attempts=part(np.array(p.sizes), 15))


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, seconds = time.time(), sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 1800
    OUT.mkdir(parents=True, exist_ok=True)
    l41.ready()
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, r in pool.imap_unordered(life, [(arm, int(s), seconds) for s in sys.argv[2].split(",")], chunksize=1):
            print(arm, seed, "  ".join(f"{k} {np.mean(v) if len(v) else 0:.2f} {v}" for k, v in r.items()), flush=True)
    print(round(time.time() - t), "s")
