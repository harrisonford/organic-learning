"""L41: nobody tells the steering cells what was attempted. As L38 (own judgement, inverted body, pivot, see-saw that shrinks when it goes well), but the
attempts start in CB0500, the strongest excitatory input of DNb06 and of no other steering cell, and each steering cell takes credit only for the
current that those synapses bring it (credit "local" of L13). No cell type reaches DNb06 and the other steering cells with the same turn (L41.md).
whole: hears its own cells. lent: the same signal, from the life of the next seed. Run whole first.
python -m experiments.lazo.l41 whole|lent SEEDS [seconds]   or   swing HZ HZ ..."""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l13, l37
from .l05 import STEP
from .l17 import when
from .l35 import clean, ride
from .l37 import Burst
from .l38 import Whole
from .teach import SIGHT, SLIP

OUT = Path("out/lazo/l41")
SOURCE, PEAK, PATHS = "CB0500", 140., (152, 153, 154)            # Hz for an attempt of the usual size, the swing of the direct ones; new paths
CREDIT = 2.2                                                    # so that what a cell feels of its attempt is as big as what it used to be told
G = l02.G


class Local(Whole):
    peak = PEAK


def ready():
    l02.ready([0])
    f = G["fly"]
    G["net"][0] = l13.Steered(f.graph(0), f.pick(SOURCE, "left"), f.pick(SOURCE, "right"))
    l13.Central.base, l13.Central.local = PEAK / CREDIT, True


def life(job):
    arm, seed, seconds = job
    f, base, lent = G["fly"], G["net"][0].twin(seed), None
    p = Local(base.twin(seed), G["read"], G["lc"], 300., seed, calm=True).listen(*(np.flatnonzero(np.isin(f.type, t)) for t in (SIGHT, SLIP)))
    if arm == "lent":
        with np.load(OUT / f"whole_{seed % 7 + 41}.npz") as z:
            lent = z["used"]
        p.step = lambda n, consequence: Burst.step(p, n, consequence)
    err, used, where, snaps = ride(p.b, 500 + seed, seconds, -1, p, lent, pivot=True)
    after = [clean(base, p.m, s, -1) for s in PATHS] if seconds >= 60 else []
    np.savez(OUT / f"{arm}_{seed}", err=err, used=used, where=where, snaps=snaps, m=p.m, after=after)
    front, moved = np.abs(err) < 60, np.unique(f.type[p.goal[p.post]][np.abs(p.m - 1) > 1e-6])
    return arm, seed, dict(clean=after, learning=[round(float(x.mean()), 2) for x in np.array_split(front, 15)], s=[round(when(err))],
                           signal=[round(float(used[k].mean()), 2) if k.any() else 0. for k in (front, ~front)]), [str(t) for t in moved]


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    ready()
    if sys.argv[1] == "swing":
        with mp.get_context("fork").Pool(5) as pool:
            sys.exit(print("Hz of the source, lean, swing", pool.map(l37.swing, [float(x) for x in sys.argv[2:]])))
    t, arm, seconds = time.time(), sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 900
    OUT.mkdir(parents=True, exist_ok=True)
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, r, moved in pool.imap_unordered(life, [(arm, int(s), seconds) for s in sys.argv[2].split(",")], chunksize=1):
            print(arm, seed, "  ".join(f"{k} {np.mean(v) if len(v) else 0:.2f} {v}" for k, v in r.items()), "| synapses moved onto", *moved, flush=True)
    print(round(time.time() - t), "s")
