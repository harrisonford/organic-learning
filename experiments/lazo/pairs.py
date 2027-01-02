"""Asked by a peer about L39 and L42: their exams use different paths, 139 to 141 and 155 to 157. Could the paths make the difference? The stored brains of both,
its own signal (L39 slip) and another life's (L42 lent), and the newborn, over the six paths, same start for each, nothing learns, inverted body, on the stand.
The first 10 s, that the published measure leaves out, are kept apart. Both arms have the whole eye.
python -m experiments.lazo.pairs SEEDS"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35
from .learn import Plastic

OUT, PATHS = Path("out/lazo/pairs"), (139, 140, 141, 155, 156, 157)
FROM = dict(own="out/lazo/l39/slip_{}.npz", lent="out/lazo/l42/lent_{}.npz")
G = l02.G


def go(job):
    arm, seed = job
    m, was, r = None, {}, []
    if arm != "born":
        with np.load(FROM[arm].format(seed)) as z:
            m, was = z["m"], dict(zip(PATHS[:3] if arm == "own" else PATHS[3:], z["after"].tolist()))
    for path in PATHS:                                          # as l35.clean, which gives only the published number
        b = G["net"][0].twin(300 + path)
        Plastic(b, G["read"], G["lc"], 0., 1, learn=False).put(m)
        r.append(np.abs(l35.ride(b, path, 60, -1, spin=120. * (path % 3))[0]) < 60)
        b = None
    r = np.array(r)
    np.savez(OUT / f"{arm}_{seed}", front=r)
    late = r[:, 500:].mean(1).round(2)
    return arm, seed, late.tolist(), r[:, :500].mean(1).round(2).tolist(), {p: (v, float(late[PATHS.index(p)])) for p, v in was.items() if abs(v - late[PATHS.index(p)]) > .005}


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, seeds, R = time.time(), [int(s) for s in sys.argv[1].split(",")], {}
    OUT.mkdir(parents=True, exist_ok=True)
    l02.ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, late, first, off in pool.imap(go, [("born", 0)] + [(a, s) for s in seeds for a in FROM], chunksize=1):
            R.setdefault(arm, []).append((late, first))
            print(arm, seed, "from 10 s on", late, "first 10 s", first, "NOT as stored" if off else "", off or "", flush=True)
    for arm, x in R.items():
        x = np.array(x).mean(0)
        print(f"{arm:<5} paths 139-141 {x[0, :3].mean():.2f}, 155-157 {x[0, 3:].mean():.2f} | first 10 s {x[1, :3].mean():.2f}, {x[1, 3:].mean():.2f}")
    print(round(time.time() - t), "s")
