"""L22: does what the fly learned carry over to an untrained task better than what a shuffled brain learned? Nothing learns here.
The task of L11: drive at a fixed speed and reach a target that strolls. Synapses at 15 minutes of life, all lives, none picked.
python -m experiments.lazo.l22 SEEDS PATHS [seconds]"""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02
from .l11 import drive
from .l18 import wired

OUT = Path("out/lazo/l22")
G = l02.G
ARMS = dict(fly=("out/lazo/l15/calm_0_{}.npz", -1), shuffled=("out/lazo/l18/inverted_{}.npz", -1),          # learned the inverted body, drive it
            fly_normal=(None, 1), shuffled_normal=("out/lazo/l18/whole_{}.npz", 1))                        # the fly as born, the shuffle after learning


def run(job):
    arm, seed, path, spin, seconds = job
    file, sign = ARMS[arm]
    world, m = 10000 * seed + 10 * path + spin, None
    if file:
        with np.load(file.format(seed)) as z:
            m = z["snaps"][15] if arm == "fly" else z["m"]
    brain = wired(seed, seed).twin(world) if arm.startswith("shuffled") else G["net"][0].twin(world)
    return dict(arm=arm, seed=seed) | drive(brain, m, sign, seed, path, spin, seconds)


if __name__ == "__main__":
    import pandas as pd
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, seeds, paths = time.time(), *[[int(x) for x in a.split(",")] for a in sys.argv[1:3]]
    OUT.mkdir(parents=True, exist_ok=True)
    l02.ready([0])
    jobs = [(a, s, p, q, int(sys.argv[3]) if len(sys.argv) > 3 else 45) for a in ARMS for s in seeds for p in paths for q in (0, 120, 240)]
    with mp.get_context("fork").Pool(7, maxtasksperchild=6) as pool:
        rows = list(pool.imap_unordered(run, jobs))
    (OUT / f"{seeds[0]}_{seeds[-1]}.json").write_text(json.dumps(rows))
    d = pd.DataFrame(rows)
    for k in ("touch", "dist", "front"):
        print(k, d.pivot_table(index="arm", columns="seed", values=k, margins=True).round(2).to_string())
    print("touch by path", d.pivot_table(index="arm", columns="path", values="touch").round(2).to_string())
    print(round(time.time() - t), "s")
