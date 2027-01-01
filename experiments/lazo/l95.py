"""L95: the pull crossed with the seed, asked by the reader of L82. There the odd seeds were pulled to the left and kept the first body, the even ones to the right and lost it: was it
the side of the pull, or those brains? The same seven brains, as they came out of their first body, live the second one again with the pull to the OTHER side: 20 encounters, those of L82.
own: the lives. exam: nothing learns, search lit, the six encounters of L82 in both bodies.
python -m experiments.lazo.l95 own|exam SEEDS [encounters]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l61, l65, l68, l70, l80
from .l45 import Hurt
from .l82 import pull

OUT, FROM = Path("out/lazo/l95"), "out/lazo/l82/own_{}.npz"
G = l02.G


def life(job):
    _, seed, bouts = job
    l61.Rover, Hurt.pull, base = Hurt, -pull(seed), G["net"][0].twin(seed)                      # one process per life
    with np.load(FROM.format(seed)) as z:
        p = l65.rule(base, 9500 + seed, 300., "turns", z["m"][0])
    log = np.array([l61.meet(p.b, p, 6300 + seed, 100 + i) for i in range(bouts)])
    np.savez(OUT / f"own_{seed}", log=log, m=p.m[None], pull=Hurt.pull)
    return seed, {f"pull {Hurt.pull:+.0f}, living": (log[..., 1] < .3).mean(-1).round(2).tolist()}


def exam(job):
    _, seed, _ = job
    l61.Rover, base, r = Hurt, G["net"][0].twin(seed), {}
    with np.load(OUT / f"own_{seed}.npz") as z:
        m, own = z["m"][0], float(z["pull"])
    for name, Hurt.pull in (("in inverted", 0.), ("in pulled", own)):
        r[name] = l70.chase(base, m, seed, True)
    np.savez(OUT / f"own_{seed}_know", **r)
    return seed, {f"pull {own:+.0f}, {k}": v for k, v in r.items()}


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, bouts = time.time(), sys.argv[1], int(sys.argv[3]) if len(sys.argv) > 3 else 20
    OUT = OUT if bouts == 20 else OUT.with_name("l95_short")
    OUT.mkdir(parents=True, exist_ok=True)
    l68.ready()
    l80.setup()
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for seed, r in pool.imap_unordered(dict(own=life, exam=exam)[arm], [(arm, int(s), bouts) for s in sys.argv[2].split(",")], chunksize=1):
            print(arm, seed, *(f"\n    {k:<24} {np.mean(v):.2f} {v}" for k, v in r.items()), flush=True)
    print(round(time.time() - t), "s")
