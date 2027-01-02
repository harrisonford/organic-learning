"""F52 · Does the rule absorb the strength of the eye? The lives of F22 from birth, with the given eye at twice and at half its strength.

Nothing else is changed: same seeds, nest, brain, rule and body. The eye's cells come first among the cells the runner drives, so the
brain is wrapped and what the eye sends is multiplied on the way in. The hunt at the end of each life goes through the same wrapper.

python -m experiments.fable.f52 NAME SEE "azucar libre 91,92 fill=20 branches=4" ...      cords in out/fable/f19/NAME, as f19 saves them
"""
import os
import sys

import numpy as np

from . import f19
from .f01 import G, ready
from .f06 import own


class Gain:
    def __init__(self, brain, see, n):
        self.brain, self.see, self.n = brain, see, n

    def run(self, ms, cells, hz):
        hz = np.array(hz, float)
        hz[:self.n] *= self.see
        return self.brain.run(ms, cells, hz)

    def __getattr__(self, k):
        return getattr(self.brain, k)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    name, see = sys.argv[1], float(sys.argv[2])
    ready([0])
    f19.own = lambda net, seed: Gain(own(net, seed), see, len(G["lc"]))
    for spec in sys.argv[3:]:
        arm, bod, seeds, *rest = spec.split()
        for s in seeds.split(","):
            f19.show(f19.life(dict(name=name, arm=arm, body=bod, seed=int(s)) | {k: float(v) for k, v in (x.split("=") for x in rest)}))
