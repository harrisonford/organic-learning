"""L23: how much of the learning hangs on the sign I gave DNb06? Inverted body, 15 minutes, calm rule of L06, clean minute of L15.
same: the fly's brain, DNb06 pushes to its own side like the other four. deaf: the shuffles of L18, wheels do not listen to DNb06.
python -m experiments.lazo.l23 same|deaf SEEDS [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02
from .l05 import episode
from .l18 import PATHS, clean, wired
from .l19 import deaf
from .learn import Plastic

OUT = Path("out/lazo/l23")
G = l02.G


def life(job):                                                  # one process per life: the readout changed here is only this life's
    arm, seed, seconds = job
    if arm == "same":
        base = G["net"][0].twin(seed)
        G["read"] = {side: [(ix, 1) for ix, _ in cells] for side, cells in G["read"].items()}
    else:
        base = wired(seed, seed)                                # shuffled with the ten cells, so it is the brain of L18
        deaf(["DNb06"])
    brain, one = base.twin(seed), np.ones(1, "f4")
    born = {sign: [clean(base, one, s, sign) for s in PATHS] for sign in (1, -1)}
    p = Plastic(brain, G["read"], G["lc"], 300., seed, calm=True)
    err, _ = episode(brain, p, 500 + seed, seconds, -1)
    after = [clean(base, p.m, s, -1) for s in PATHS]
    np.savez(OUT / f"{arm}_{seed}", err=err, m=p.m, snaps=np.array(p.snaps, "f4"), where=np.array(p.where, "f4"), born=born[-1], whole=born[1], after=after)
    return arm, seed, born, after, [round(float((np.abs(x) < 60).mean()), 2) for x in np.array_split(err, 15)]


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t = time.time()
    OUT.mkdir(parents=True, exist_ok=True)
    l02.ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(life, [(sys.argv[1], int(s), float(sys.argv[3]) if len(sys.argv) > 3 else 900) for s in sys.argv[2].split(",")], chunksize=1):
            print(f"{r[0]} seed {r[1]}  born: normal body {np.mean(r[2][1]):.2f}, inverted {np.mean(r[2][-1]):.2f}  after {r[3]} mean {np.mean(r[3]):.2f}  while learning {r[4]}", flush=True)
    print(round(time.time() - t), "s")
