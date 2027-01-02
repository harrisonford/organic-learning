"""F29: bench controls for the car, not a proposal for any body. The hunts of saved cords (f19_caza.hunt, untouched) with the cord's
steering changed by hand, to test whether the lean that hunger brings is what keeps the car from its prey:

  lado=0    the lean taken out: from what each steering muscle is asked, what hunger alone asks of it is subtracted (the bench firing of
            out/fable/sentidos/dulce_CL210.npz `alone` through the same cord, times how hungry the robot is at that step)
  mas=8     the contact on the two steering muscles multiplied by 8 (what the free rover's wheels have, F28)
  reversa=0 the drive's back unit not heard (F24)

python -m experiments.fable.f29 NAME FROM "ARM BODY SEEDS [lado=0 mas=8 reversa=0 + options of f19_caza]" ...     hunts in out/fable/f19/NAME
python -m experiments.fable.f19_caza tabla NAME
"""
import multiprocessing as mp
import os
import sys
import time

import numpy as np

from . import f19_caza, f24
from .cordon import FULL
from .f09 import Late
from .f19 import RATE, SETS, WALK
from .f01 import G

STEER = [2, 3]                          # the car's two steering muscles
S = dict(lean=1., gain=1., need=1.)     # set for each hunt, which runs in its own process


class Hears:
    """a brain that also tells how hungry the robot is: the rate the walking command is fired at, over its full rate"""
    def __init__(self, brain, walk):
        self.brain, self.walk = brain, walk

    def run(self, ms, cells, rates):
        S["need"] = float(np.asarray(rates)[np.isin(cells, self.walk)].mean() / RATE)
        return self.brain.run(ms, cells, rates)


class Steered(Late):
    def step(self, spikes, learn=True, twitch=True, heard=None, drive=True):
        out = super().step(spikes, learn, twitch, heard, drive)
        w = self.w[STEER] * S["gain"]
        hungry = getattr(self, "hungry", None)
        if hungry is None:
            hungry = self.hungry = np.load(SETS)["alone"] * self.sign / FULL
        out[STEER] = np.maximum(0, w @ (self.now * self.sign / FULL) - (1 - S["lean"]) * S["need"] * (w @ hungry) + self.twitch[STEER])
        return out


def hunt(job):
    S.update(lean=job.get("lado", 1.), gain=job.get("mas", 1.))
    own = f19_caza.own
    f19_caza.own = lambda net, seed: Hears(own(net, seed), np.flatnonzero(G["fly"].type == WALK))
    f19_caza.Late = Steered
    if not job.get("reversa", 1.):
        f19_caza.body = f24.body
    return f19_caza.hunt(job)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name, source, jobs = time.time(), sys.argv[1], sys.argv[2], []
    for spec in sys.argv[3:]:
        arm, bod, seeds, *rest = spec.split()
        jobs += [{"name": name, "from": source, "arm": arm, "body": bod, "seed": int(s)} | {k: float(v) for k, v in (x.split("=") for x in rest)} for s in seeds.split(",")]
    f19_caza.ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap(hunt, jobs, chunksize=1):
            f19_caza.show(r)
    print(round(time.time() - t), "s")
