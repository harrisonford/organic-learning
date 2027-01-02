"""F42 · Where does hunger's hand come from? The hungry tracking runs of F34 (brain whole), with hunger on some of its cells only.
Nothing learns. Choosing which cells fire is a bench control.

In F41 hunger is four times the eye's gain plus a hand to the right. CL210, the cells that carry hunger here, are 3 on the left of this map
and 4 on the right.

  only=par drop=K    3 left and 3 right: the right cell number K (0 to 3, in the map's order) stays silent
  only=left          the 3 left cells
  only=right         the 4 right cells

python -m experiments.fable.f42 NAME "SEEDS speed=60 source=f22 hz=100 only=par drop=0" ...       runs in out/fable/f19/NAME
python -m experiments.fable.f42 tabla
"""
import multiprocessing as mp
import os
import sys
import time

import numpy as np

from . import f26
from .f01 import G, ready
from .f06 import own
from .f19 import WALK
from .mano import report

ARMS = (("whole, sated", "f34_entero", False), ("whole, hungry (3 and 4)", "f34_entero", True)) + tuple((f"3 and 3, without right {k}", f"f42_par{k}", True) for k in range(4)) \
       + (("left cells only (3)", "f42_izq", True), ("right cells only (4)", "f42_der", True))


class Some:
    """a brain in which some of hunger's cells are never fired by programme"""
    def __init__(self, brain, silent):
        self.brain, self.silent = brain, silent

    def run(self, ms, cells, rates):
        return self.brain.run(ms, cells, np.where(np.isin(cells, self.silent), 0., rates))


def silent(job):
    f = G["fly"]
    walk = np.flatnonzero(f.type == WALK)
    left, right = walk[f.side[walk] == "left"], walk[f.side[walk] == "right"]
    return dict(par=right[[int(job.get("drop", 0))]], left=right, right=left)[job["only"]]


def follow(job):
    f26.own = lambda net, seed: Some(own(net, seed), silent(job))
    return f26.follow(job)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    if sys.argv[1] == "tabla":
        report(ARMS)
        sys.exit()
    t, name, jobs = time.time(), sys.argv[1], []
    for spec in sys.argv[2:]:
        seeds, *rest = spec.split()
        opt = {k: (v if k in ("state", "source", "arm", "only") else float(v)) for k, v in (x.split("=") for x in rest)}
        jobs += [dict(name=name, seed=int(s)) | opt for s in seeds.split(",")]
    ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap(follow, jobs, chunksize=1):
            f26.show(r)
    print(round(time.time() - t), "s")
