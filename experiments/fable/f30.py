"""F30 · A childhood for the car. The life of F19/F21 (f19.life, untouched) with two things a young animal has and the car of F21 did not:

  wide=1   branches that remember a twitch for longer: chains of 1, 2, 4, 8, 16 and 32 stages of MARK (50 ms to 1.6 s) in place of 1 to 4
           (50 to 200 ms). The car's steering only shows what it did after the car has travelled: F09's point, that the body's delay picks
           the memory (Suvrathan et al. 2016, doi 10.1016/j.neuron.2016.10.022; reward reaches back 0.3 to 2 s in Yagishita et al. 2014,
           doi 10.1126/science.1255514). Nobody says which branch serves which muscle.
  wean=1   awake, the prey is first brought near and ahead and then farther and anywhere, by age and not by how the young does (meerkat
           helpers change how they provision pups as they grow older: Thornton and McAuliffe 2006, doi 10.1126/science.1128727).
           Thirds of the awake time: 0.3 m within 30 deg of the heading; 0.5 m within 60 deg; 0.8 m anywhere, which is the hunt.

The hunt at the end is F19's: prey at 0.8 m anywhere, nothing learning, no twitches.

python -m experiments.fable.f30 NAME "ARM BODY SEEDS [wide=1 wean=1 + options of f19]" ...     lives in out/fable/f19/NAME
python -m experiments.fable.f19 tabla NAME
"""
import multiprocessing as mp
import os
import sys
import time

import numpy as np

from experiments.lazo.world import STEP

from . import f19
from .f09 import Late
from .f18 import LOST, Hunt

CHAIN = (1, 2, 4, 8, 16, 32)
STAGES = ((.3, 30.), (.5, 60.), (.8, 180.))      # m from the robot, deg to each side of its heading


class Wean:
    """the hunt of F18 with the prey nearer and more ahead the younger the robot is"""

    def __init__(self, seed, seconds):
        self.rng, self.at, self.age, self.lost, self.t, self.seconds = np.random.default_rng(seed), None, 0., 0, 0., seconds

    def prey(self, pos, head, eaten):
        if self.at is None or eaten or self.age >= LOST:
            self.lost += self.at is not None and not eaten
            far, wide = STAGES[min(len(STAGES) - 1, int(self.t / self.seconds * len(STAGES)))]
            a = head + np.radians(self.rng.uniform(-wide, wide))
            self.at, self.age = pos + far * np.array([np.cos(a), np.sin(a)]), 0.
        self.age += STEP
        self.t += STEP
        return self.at


def life(job):
    if job.get("wide"):
        f19.Late = lambda cells, units, sign, seed, eta, chain: Late(cells, units, sign, seed, eta, CHAIN[:len(chain)])
    if job.get("wean"):                                       # f19.life makes the awake world with seed 6000 + the life's, the last hunt with 7000 +
        f19.Hunt = lambda seed: Wean(seed, job["awake"] * 60) if 6000 <= seed < 7000 else Hunt(seed)
    return f19.life(job)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name, jobs = time.time(), sys.argv[1], []
    for spec in sys.argv[2:]:
        arm, bod, seeds, *rest = spec.split()
        jobs += [dict(name=name, arm=arm, body=bod, seed=int(s)) | {k: float(v) for k, v in (x.split("=") for x in rest)} for s in seeds.split(",")]
    f19.ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap(life, jobs, chunksize=1):
            f19.show(r)
    print(round(time.time() - t), "s")
