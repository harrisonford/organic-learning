"""Two clocks on the steering rule (L157). An animal that adapts a movement does it with two processes at once, both driven by the same error: one learns fast and forgets fast, the other learns slowly
and keeps (Smith, Ghazizadeh and Shadmehr 2006, doi 10.1371/journal.pbio.0040179: per reach of about 3 s, the fast one keeps 0.59 and takes 0.21 of the error, the slow one keeps 0.992 and takes 0.02).
What shows is their sum. The steering rule of this line has one clock and never forgets. Here every change the rule would write to a synapse goes into two stores of that synapse: a fast one that takes
RATIO times as much and empties in FAST seconds, and a slow one that takes it as the rule of today does and empties in SLOW seconds. The synapse is 1 + fast + slow times what the map gave it.
The numbers are those of people reaching, read in seconds; the fly's are not known (L157.md)."""
import numpy as np

from .learn import K
from .world import STEP

TRIAL = 3.                                                       # s a reach takes in that paper (120 reaches in 5 to 7 min)
FAST, SLOW, RATIO = -TRIAL / np.log(.59), -TRIAL / np.log(.992), .21 / .02      # 5.7 s, 373 s, 10.5


def clocks(p, fast=FAST, slow=SLOW, ratio=RATIO):
    """p: a steering rule. From here on its step writes to the two stores; p.fast and p.slow hold them, p.m their sum plus 1"""
    p.fast, p.slow, step = np.zeros(len(p.m)), np.zeros(len(p.m)), p.step

    def both(n, consequence=None):
        before = p.m.copy()
        step(n, consequence)
        d = p.m - before                                         # what the rule of today writes in this step
        p.fast += ratio * d - p.fast * STEP / fast
        p.slow += d - p.slow * STEP / slow
        p.m = np.clip(1. + p.fast + p.slow, 1. / K, K).astype(before.dtype)
        p.put()

    p.step = both
    return p
