"""F13, control: the same map with its contacts shuffled inside each side. Every cell keeps how many contacts it makes on its own side and
on the other side, and every cell keeps how many it receives from each side; who meets whom is drawn at random. No robot, nothing learns.
It asks whether one eye's cells still reach the descending cells, which is what a blank cord needs to be wired at all.

python -m experiments.fable.baraja SEED [SEED ...]"""
import sys

import numpy as np
from scipy import sparse

from experiments.lazo.brain import Spikes

from .f01 import G, ready
from .sentidos import fire, groups


def sides(f, seed):
    m = f.graph()
    src = np.repeat(np.arange(m.shape[0]), np.diff(m.indptr))
    code = {s: k for k, s in enumerate(np.unique(f.side))}
    side = np.array([code[s] for s in f.side])
    block, dst, rng = side[src] * len(code) + side[m.indices], m.indices.copy(), np.random.default_rng(seed)
    for b in np.unique(block):
        at = np.flatnonzero(block == b)
        dst[at] = dst[at][rng.permutation(len(at))]
    return sparse.csr_matrix((m.data, dst, m.indptr), shape=m.shape)


def look(name, brain, f, dn):
    left, right, pops = (f.side == "left"), (f.side == "right"), groups(f)
    for pop, hz in (("LC10a", 20.), ("LC10a", 100.), ("LPLC2", 100.), ("PFL3", 40.)):
        for s, mine, other in (("left", left, right), ("right", right, left)):
            r = fire(brain, np.flatnonzero(pops[pop] & mine), hz, dn)
            print(f"{name:10s} {pop:6s} {s:5s} {hz:3.0f} Hz | descending cells over 5 Hz: same side {int((r[mine[dn]] > 5).sum()):3d}, other side {int((r[other[dn]] > 5).sum()):3d}"
                  f" | mean Hz: same {r[mine[dn]].mean():.2f}, other {r[other[dn]].mean():.2f}", flush=True)


if __name__ == "__main__":
    ready([0])
    f, dn = G["fly"], G["dn"]
    look("real", G["net"][0].twin(3001), f, dn)
    for seed in map(int, sys.argv[1:]):
        look(f"shuffled {seed}", Spikes(sides(f, seed), seed=3001), f, dn)
