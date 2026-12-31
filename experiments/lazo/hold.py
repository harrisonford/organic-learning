"""Clean check of what a life learned: back to the centre, no learning, no attempts, one minute without a break, unseen paths."""
import multiprocessing as mp
import os
import sys
from pathlib import Path

import numpy as np

from . import l02
from .l05 import episode
from .learn import Plastic

G = l02.G


def hold(job):
    (file, minute), sign, seed = job
    brain = G["net"][0].twin(300 + seed)
    p = Plastic(brain, G["read"], G["lc"], 0., 1, learn=False)
    if file:
        with np.load(file) as z:
            p.m = z["snaps"][minute].astype(z["m"].dtype) if minute else z["m"]
        p.put()
    err, _ = episode(brain, p, seed, 60, sign, spin=120. * (seed % 3), learn=False, tries=False)
    turned = np.abs(np.diff(np.unwrap(l02.path(seed, 60), period=360))).sum()
    return job, float((np.abs(err[500:]) < 60).mean()), float(np.median(np.abs(err[500:]))), turned


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    l02.ready([0])
    folder, pattern = sys.argv[1:3]
    sign = int(sys.argv[3]) if len(sys.argv) > 3 else -1
    seeds = [int(a) for a in sys.argv[4].split(",")] if len(sys.argv) > 4 else [61, 62, 63]
    minutes = [int(a) for a in sys.argv[5].split(",")] if len(sys.argv) > 5 else [0]          # 0: the end of the life
    brains = [(None, 0), *((str(f), m) for f in sorted(Path(folder).glob(pattern)) for m in minutes)]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 5))) as pool:
        r = pool.map(hold, [(b, sign, s) for b in brains for s in seeds], chunksize=1)
    for b in brains:
        v = [x for x in r if x[0][0] == b]
        name = f"{Path(b[0]).stem} {f'min {b[1]}' if b[1] else 'end'}" if b[0] else "as born"
        print(f"{name:22s} at front after 10 s: {np.round([x[1] for x in v], 2)} mean {np.mean([x[1] for x in v]):.2f}   median error {np.round([x[2] for x in v])} deg")
    print("the target itself travels", [round(x[3]) for x in r[:len(seeds)]], "deg in the minute")
