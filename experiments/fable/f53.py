"""F53 · Eyes closed first. The lives of F22 with the eye shut for one half of the nest and open for the other, in both orders.

The eye's cells come first among the cells the runner drives; the brain is wrapped and what the eye sends is multiplied by the stage's
number on the way in (0 = eyes closed). After the nest (the life's own hunt) the eye is open.

python -m experiments.fable.f53 NAME "0,1" "azucar libre 91,92 fill=20 branches=4" ...     first half of the nest x0, second half x1
"""
import os
import sys

import numpy as np

from experiments.lazo.world import STEP

from . import f19
from .f01 import G, ready
from .f06 import own


class Staged:
    def __init__(self, brain, stages, after, n):
        self.brain, self.stages, self.after, self.n, self.t = brain, stages, after, n, 0

    def run(self, ms, cells, hz):
        see = next((s for upto, s in self.stages if self.t < upto), self.after)
        self.t += 1
        hz = np.array(hz, float)
        hz[:self.n] *= see
        return self.brain.run(ms, cells, hz)

    def __getattr__(self, k):
        return getattr(self.brain, k)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    name, (a, b) = sys.argv[1], (float(x) for x in sys.argv[2].split(","))
    ready([0])
    for spec in sys.argv[3:]:
        arm, bod, seeds, *rest = spec.split()
        for s in seeds.split(","):
            j = dict(name=name, arm=arm, body=bod, seed=int(s)) | {k: float(v) for k, v in (x.split("=") for x in rest)}
            half = round(j.get("minutes", 10.) * 60 / STEP / 2)
            f19.own = lambda net, seed: Staged(own(net, seed), [(half, a), (2 * half, b)], 1., len(G["lc"]))
            f19.show(f19.life(j))
