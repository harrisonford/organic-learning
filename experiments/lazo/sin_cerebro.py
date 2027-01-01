"""The control missing from F01 and F03 (PR 27): the same cord, the same rule, the same life, and no brain. The cord listens to the eye's own cells (LC10a) instead of to the descending
cells. Each LC10a cell fires at random at the rate the eye gives it, as it does inside the brain, and nothing else exists. Everything else is f03.life as it is in PR 27.
If this cord takes the body as well as the one that listens to the brain, tracking a dot says something about the cord and the eye, and nothing about the connectome.
room: the total input a unit can hold, 2 in PR 27. The eye has other cells than the brain's exit and they fire at other rates, so the same room need not move the wheels the same.
python -m experiments.lazo.sin_cerebro ROOM "RULE WORLD BODY SEEDS [key=value ...]" ...        from a copy of PR 27, for which it was written; results in out/fable/f03/eyeROOM"""
import multiprocessing as mp
import os
import sys
import time
from functools import partial

import numpy as np

from experiments.fable import f03
from experiments.lazo import l02
from experiments.lazo.world import STEP

G = l02.G


class Eye:
    """in the place of the brain: the cells it is told to fire do so at random, one spike at most every 2.2 ms, and no other cell exists"""
    def __init__(self, n, seed=0):
        self.n, self.rng = n, np.random.default_rng(seed)

    def twin(self, seed):
        return Eye(self.n, seed)

    def rest(self):
        pass

    def run(self, ms, cells=(), hz=(), **_):
        n = np.zeros(self.n, "i4")
        n[cells] = self.rng.binomial(round(ms / 2.2), np.minimum(1, np.asarray(hz) * 2.2e-3))
        return n


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, room = time.time(), float(sys.argv[1])
    jobs = [j for spec in sys.argv[2:] for j in f03.parse(f"eye{room:g}", spec)]
    l02.ready([])
    G["net"][0], G["dn"], G["sign"] = Eye(G["fly"].n), G["lc"], G["fly"].sign()
    f03.Shared, f03.Cord = partial(f03.Shared, room=room), partial(f03.Cord, room=room)
    print(len(G["lc"]), "cells of the eye, room", room, flush=True)
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(f03.life, jobs, chunksize=1):
            f03.show(r)
    print(round(time.time() - t), "s")
