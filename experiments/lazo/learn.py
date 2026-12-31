"""Plasticity at the inputs of the steering neurons. Local activity times one broadcast sensory consequence.

Form of the rule: Legenstein et al. 2010 (dw = rate * pre * (post - its mean) * (consequence - its mean)), fitted there to
monkeys whose neuron-to-movement mapping was changed. The consequence here is sensory and internal: how much the target
slips over the pursuit cells (LC10a spikes). Less slip than usual after an act favours what led to it. No bearing, no
target position, no body identity, no external reward. Signs and connections never change; size stays within 1/K and K.
"""
import numpy as np

from . import l02
from .world import STEP

K = 10.
TRACE, FAST, SLOW, USUAL = .3, .1, 1., 5.          # s: eligibility, activity, its mean, the usual slip
SIZE, HOLD = 6., .2                                # mV and s of the steering cells' own fluctuation


class Plastic:
    def __init__(self, brain, read, lc, eta, seed, learn=True, credit="rate"):
        self.b, self.eta, self.learn, self.lc, self.credit = brain, eta, learn, lc, credit
        self.goal = np.unique(np.concatenate([ix for s in read.values() for ix, _ in s]))
        self.slot = np.flatnonzero(np.isin(brain.dst, self.goal))
        self.pre = np.searchsorted(brain.ptr, self.slot, side="right") - 1
        self.post = np.searchsorted(self.goal, brain.dst[self.slot])
        brain.w = brain.w.copy()
        self.w0 = brain.w[self.slot].copy()
        self.sign = np.sign(self.w0)
        self.m = np.ones(len(self.slot), "f4")
        self.src, self.at = np.unique(self.pre, return_inverse=True)
        self.x = np.zeros(len(self.src))
        self.y = np.zeros(len(self.goal))
        self.ymean = np.zeros(len(self.goal))
        self.e = np.zeros(len(self.slot))
        self.usual, self.slip = 0., 0.
        self.rng = np.random.default_rng(seed)
        self.noise = np.zeros(len(self.goal))

    def own(self):
        """each steering cell's own slow fluctuation, independent (mV)"""
        k = STEP / HOLD
        self.noise += -self.noise * k + SIZE * np.sqrt(2 * k) * self.rng.normal(size=len(self.noise))
        return self.noise

    def step(self, n, consequence=None):
        self.x += (n[self.src] / STEP / 100 - self.x) * STEP / FAST
        self.y += (n[self.goal] / STEP / 100 - self.y) * STEP / FAST
        self.ymean += (self.y - self.ymean) * STEP / SLOW
        self.slip = n[self.lc].sum() / 20. if consequence is None else consequence
        better = self.usual - self.slip
        self.usual += (self.slip - self.usual) * STEP / USUAL
        if not self.learn:
            return
        act = self.y - self.ymean if self.credit == "rate" else self.noise / SIZE * .1      # "own": only what the cell did by itself
        self.e += (self.x[self.at] * act[self.post] - self.e) * STEP / TRACE
        self.m = np.clip(self.m + self.eta * STEP * self.sign * self.e * better, 1 / K, K)
        self.put()

    def put(self, m=None):
        self.b.w[self.slot] = self.w0 * (self.m if m is None else m)
