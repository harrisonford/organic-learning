"""L19: does learning the inverted body hang on the steering cells I chose to read? The wheels no longer listen to some of them,
and those get neither attempts nor plasticity. 15 minutes, calm rule of L06, then the clean minute of L15.
python -m experiments.lazo.l19 DNb06[+DNg13] SEEDS [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02
from .l05 import episode
from .l18 import PATHS, clean
from .learn import Plastic

OUT = Path("out/lazo/l19")
G = l02.G


def deaf(names):
    """the readout without these cells"""
    kept = [i for i, t in enumerate(l02.READ) if t not in names]
    G["read"] = {side: [cells[i] for i in kept] for side, cells in G["read"].items()}


def life(job):
    name, seed, seconds = job
    base = G["net"][0].twin(seed)
    brain, one = base.twin(seed), np.ones(1, "f4")
    born = [clean(base, one, s, 1) for s in PATHS]              # in the normal body: does it still follow as born?
    p = Plastic(brain, G["read"], G["lc"], 300., seed, calm=True)
    err, _ = episode(brain, p, 500 + seed, seconds, -1)
    after = [clean(base, p.m, s, -1) for s in PATHS]
    np.savez(OUT / f"{name}_{seed}", err=err, m=p.m, snaps=np.array(p.snaps, "f4"), born=born, after=after)
    return name, seed, born, after, [round(float((np.abs(x) < 60).mean()), 2) for x in np.array_split(err, 15)]


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name = time.time(), sys.argv[1]
    OUT.mkdir(parents=True, exist_ok=True)
    l02.ready([0])
    deaf(name.split("+"))
    print("cells read per side:", len(G["read"]["left"]))
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(life, [(name, int(s), float(sys.argv[3]) if len(sys.argv) > 3 else 900) for s in sys.argv[2].split(",")], chunksize=1):
            print(f"without {r[0]} seed {r[1]}  born, normal body {np.mean(r[2]):.2f}  after {r[3]} mean {np.mean(r[3]):.2f}  while learning {r[4]}", flush=True)
    print(round(time.time() - t), "s")
