"""Plasticity at the inputs of the steering neurons. Local activity times one broadcast sensory consequence.

Three-factor form of Legenstein et al. 2010: dw = rate * trace(pre * act) * (consequence - its usual value). Signs and
connections never change; size stays within 1/K and K. What the rule never gets: bearing, target position, which body it has.

credit "attempt" (in use): the fly tries turns by itself, left and right in see-saw (the inputs of these cells are arranged so,
Rayshubskiy et al. 2025), and the act is that attempt as it reaches each cell. The consequence is how much of the object both
eyes see. This is Wolf and Heisenberg's scheme (1991): keep the motor attempt that the wanted sensory change follows.
The goal, the attempts and the rule are given. That these synapses of the fly do this is a hypothesis.
credit "rate" and "own": first versions, kept for the record in L05. Their consequence is slip over the pursuit cells.
"""
import numpy as np

from . import l02
from .world import STEP

K = 10.
TRACE, FAST, SLOW, USUAL = .3, .1, 1., dict(rate=5., own=5., attempt=1.)          # s: eligibility, activity, its mean, the usual slip
LATELY, MET = 15., .25                             # s over which it judges how it is going; object seen when it is in front (L05 lives)
SIZE, HOLD = 6., .2                                # mV and s of the steering cells' own fluctuation


class Plastic:
    def __init__(self, brain, read, lc, eta, seed, learn=True, credit="attempt", calm=False):
        self.b, self.eta, self.learn, self.lc, self.credit, self.calm = brain, eta, learn, lc, credit, calm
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
        self.usual, self.slip = 0., 0.                      # slip: the consequence, more is better
        self.well = 0.                                      # how it has gone lately
        self.rng = np.random.default_rng(seed)
        self.noise = np.zeros(len(self.goal))
        self.turn = np.zeros(len(self.goal))                # +1 for the cells that turn left, -1 for those that turn right
        for k, q in (("left", 1), ("right", -1)):
            for ix, s in read[k]:
                self.turn[np.searchsorted(self.goal, ix)] = q * s

    def size(self):
        """mV of the attempts. calm: smaller the better it goes, as rats do (Dhawale et al. 2019). Not shown in flies"""
        return SIZE * (np.clip(2 * (1 - self.well / MET), .1, 1) if self.calm else 1.)

    def own(self):
        """slow fluctuation of the steering cells (mV): see-saw attempts, or independent in the first versions"""
        k = STEP / HOLD
        if self.credit == "attempt":
            z = self.noise @ self.turn / len(self.turn)
            self.noise = (z - z * k + self.size() * np.sqrt(2 * k) * self.rng.normal()) * self.turn
        else:
            self.noise += -self.noise * k + SIZE * np.sqrt(2 * k) * self.rng.normal(size=len(self.noise))
        return self.noise

    def step(self, n, consequence=None):
        self.x += (n[self.src] / STEP / 100 - self.x) * STEP / FAST
        self.y += (n[self.goal] / STEP / 100 - self.y) * STEP / FAST
        self.ymean += (self.y - self.ymean) * STEP / SLOW
        self.slip = -n[self.lc].sum() / 20. if consequence is None else consequence
        better = self.slip - self.usual
        self.usual += better * STEP / USUAL[self.credit]
        if not self.learn:
            return
        self.well += (self.slip - self.well) * STEP / LATELY
        act = self.y - self.ymean if self.credit == "rate" else self.noise / SIZE * .1      # "own": only what the cell did by itself
        self.e += (self.x[self.at] * act[self.post] - self.e) * STEP / TRACE
        self.m = np.clip(self.m + self.eta * STEP * self.sign * self.e * better, 1 / K, K)
        self.put()

    def put(self, m=None):
        self.b.w[self.slot] = self.w0 * (self.m if m is None else m)
