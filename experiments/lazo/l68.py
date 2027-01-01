"""L68: L65 turns without LAL125/LAL108. The map predicts glutamate for those four cells with little confidence and carries a laboratory note that says serotonin,
and L65 used them as a fast brake. Here they are not lit and send nothing: only CB0757 and LAL124 take turns, six cells. All the rest is L65.
turns, lent: as in L65. born: the exams of a brain that learned nothing, without those four cells.
python -m experiments.lazo.l68 turns|lent|born SEEDS [seconds]"""
import functools
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l65, learn

OUT, DOUBT = Path("out/lazo/l68"), "LAL125,LAL108"


def ready():
    l55.TURNS, l65.OUT = ("CB0757", "LAL124"), OUT
    l65.ready()
    b = l02.G["net"][0]
    b.w = b.w.copy()
    for c in np.flatnonzero(l02.G["fly"].type == DOUBT):
        b.w[b.ptr[c]:b.ptr[c + 1]] = 0
    learn.own = functools.partial(learn.own, file=Path("out/lazo/synapses_l68.f4"))     # so that each brain still takes memory only where it writes
    learn.own(b.w)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, seconds = time.time(), sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 1800
    OUT.mkdir(parents=True, exist_ok=True)
    ready()
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, r, moved in pool.imap_unordered(l65.life, [(arm, int(s), seconds) for s in sys.argv[2].split(",")], chunksize=1):
            print(arm, seed, "  ".join(f"{k} {np.mean(v) if len(v) else 0:.2f} {v}" for k, v in r.items()), "| moved onto", *moved, flush=True)
    print(round(time.time() - t), "s")
