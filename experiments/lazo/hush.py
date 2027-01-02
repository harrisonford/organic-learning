"""The cells that search learn not to hear what can be foreseen. Every synapse that the rest of the brain makes onto the six cells of the see-saw (CB0757, LAL124) follows an anti-Hebbian rule, local and always on: a contact that is
active when its cell fires more than usual gets weaker if it excites and stronger if it inhibits, and the other way round. What is left in the cell is what nothing in the brain announced: its own ups and downs.
In the electric fish, cells learn in minutes to cancel what is predictable, by this rule (Bastian 1998, https://doi.org/10.1152/jn.1998.79.4.1839, abstract through PubMed). In the fly, some visual cells get motor inputs that cancel what they
would see in a turn (Kim et al. 2015, https://doi.org/10.1038/nn.4083, abstract through PubMed); how those get their strength is not told there. That these six cells do it is an assumption of mine."""
import numpy as np

from . import l65
from .learn import FAST, K
from .world import STEP

USUALLY = 5.                                                     # s: what a cell takes for its usual rate


class Hushed(l65.Turns):
    def hush(self, eta=3.):
        b, six = self.b, np.sort(self.cells)
        at = np.flatnonzero(np.isin(b.dst, six))
        pre = np.searchsorted(b.ptr, at, side="right") - 1
        keep = ~np.isin(pre, six) & (b.w[at] != 0)               # what the six tell each other is the see-saw itself
        self.h_at, pre, self.h_eta = at[keep], pre[keep], eta
        self.h_cells, self.h_post = six, np.searchsorted(six, b.dst[self.h_at])
        self.h_src, self.h_pre = np.unique(pre, return_inverse=True)
        self.h_w, self.h_sign = b.w[self.h_at].copy(), np.sign(b.w[self.h_at])
        self.h_m, self.h_x, self.h_y, self.h_usual = np.ones(len(pre), "f4"), np.zeros(len(self.h_src)), np.zeros(len(six)), np.zeros(len(six))
        return self

    def step(self, n, consequence=None):
        super().step(n, consequence)
        self.h_x += (n[self.h_src] / STEP / 100 - self.h_x) * STEP / FAST
        self.h_y += (n[self.h_cells] / STEP / 100 - self.h_y) * STEP / FAST
        more = self.h_y - self.h_usual
        self.h_usual += more * STEP / USUALLY
        self.h_m = np.clip(self.h_m - self.h_eta * STEP * self.h_sign * self.h_x[self.h_pre] * more[self.h_post], 1 / K, K)
        self.b.w[self.h_at] = self.h_w * self.h_m


def hushed(p, eta=3.):
    """p: what l65.rule gives"""
    p.__class__ = Hushed
    return p.hush(eta)
