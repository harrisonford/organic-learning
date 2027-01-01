"""L87: which bodies can each brain drive? The brains of L82 in the inverted body with pulls they never lived: a third and two thirds of their own, and the same three to the other
side. Nothing learns, search lit, the six encounters of L82, whose exams already have no pull and the whole pull. Two causes of forgetting come together in the lives pulled to
the right: a fixed turn of some 56 deg/s against the pull, and a right eye that never mended. If it is the turn, those brains must chase well where the pull cancels it.
python -m experiments.lazo.l87 1|2 SEEDS          after the first or the second body"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l61, l68, l70, l80, l82
from .l45 import Hurt

OUT, FROM = Path("out/lazo/l87"), "out/lazo/l82/own_{}.npz"
SHARES = (2 / 3, 1 / 3, -1 / 3, -2 / 3, -1)                     # of the pull that this life met; 0 and 1 are in L82
G = l02.G


def exam(job):
    body, seed = job
    l61.Rover, base, r = Hurt, G["net"][0].twin(seed), {}                                      # one process per brain
    with np.load(FROM.format(seed)) as z:
        m = z["m"][body - 1]
    for x in SHARES:
        Hurt.pull = x * l82.pull(seed)
        r[f"{Hurt.pull:+.0f}"] = l70.chase(base, m, seed, True)
    np.savez(OUT / f"after{body}_{seed}", **r)
    return body, seed, r


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t = time.time()
    if len(sys.argv) > 3:
        l61.BOUT, OUT = float(sys.argv[3]), OUT.with_name("l87_short")
    OUT.mkdir(parents=True, exist_ok=True)
    l68.ready()
    l80.setup()
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for body, seed, r in pool.imap_unordered(exam, [(int(sys.argv[1]), int(s)) for s in sys.argv[2].split(",")], chunksize=1):
            print("after body", body, "life", seed, *(f"\n    {k:>5} deg/s  {np.mean(v):.2f} {v}" for k, v in r.items()), flush=True)
    print(round(time.time() - t), "s")
