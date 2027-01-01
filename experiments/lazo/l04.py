"""L04: could the wiring turn the other way with the same synapses and signs? Upper bound, nothing learns."""
import multiprocessing as mp
import os
import sys

import numpy as np
from scipy import sparse

from . import l02
from .brain import Spikes
from .world import STEP, Motion, Rover

G = l02.G


def sweep(job):
    """dot from the midline outwards on one side. Mean rate of every cell while it is 30 to 120 deg out"""
    net, side, seed = job
    f, lc = G["fly"], G["lc"]
    brain, body = G["net"][net].twin(seed), Rover()
    eye = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left")
    total, k = np.zeros(f.n, "i4"), 0
    for b in np.arange(0, 120, 75 * STEP):
        body.place(b * side, .55)
        body.mj.mj_forward(body.model, body.d)
        n = brain.run(20, lc, eye(body.look()) * 100)
        if b >= 30:
            total += n
            k += 1
    return job, total / (k * STEP)


def turn(rate):
    return [sum(s * rate[ix].mean() for ix, s in G["read"][k]) for k in ("left", "right")]


def main():
    l02.ready([0])
    f = G["fly"]
    tail = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    if tail:
        s = Spikes(f.graph(tail))
        s.w *= np.float32(3)
        G["net"][0] = s
    base = G["net"][0]
    with mp.get_context("fork").Pool(6) as pool:
        r = pool.map(sweep, [(0, q, s) for q in (1, -1) for s in (1, 2, 3)])
    act = {q: np.mean([a for j, a in r if j[1] == q], axis=0) for q in (1, -1)}
    print("as born: dot left L,R", np.round(turn(act[1])), " dot right L,R", np.round(turn(act[-1])))
    src = np.repeat(np.arange(f.n), np.diff(base.ptr))
    goal = {}                                                # which side's dot should excite each steering cell after inversion
    for side, q in (("left", -1), ("right", 1)):
        for ix, s in G["read"][side]:
            for c in ix:
                goal[c] = q * s                              # contraversive DNb06 the other way round
    slots = {c: np.flatnonzero(base.dst == c) for c in goal}
    for c, sl in slots.items():
        p, w = src[sl], base.w[sl]
        for q, tag in ((goal[c], "wanted"), (-goal[c], "unwanted")):
            x = act[q][p] * w * .005
            print(f"{f.type[c]} {f.side[c]:5s} {tag:8s} dot: +{x[x > 0].sum():6.1f} {x[x < 0].sum():7.1f} mV from {int(((act[q][p] > 1) & (w > 0)).sum())} active excitatory inputs", end="   ")
        print()
    nets = {0: base}
    for k in (2, 5, 10):
        t = base.twin(1)
        t.w = base.w.copy()
        for c, sl in slots.items():
            p = src[sl]
            good = (act[goal[c]][p] - act[-goal[c]][p]) * np.sign(t.w[sl])
            t.w[sl] *= np.where(good > 0, k, np.where(good < 0, 1 / k, 1)).astype("f4")
        nets[k] = t
    G["net"] = nets
    with mp.get_context("fork").Pool(6) as pool:
        r = pool.map(sweep, [(k, q, s) for k in (2, 5, 10) for q in (1, -1) for s in (4, 5, 6)])
    for k in (2, 5, 10):
        v = {q: np.array([turn(a) for j, a in r if j[0] == k and j[1] == q]) for q in (1, -1)}
        print(f"k={k:2d}  dot left: L-R by seed {np.round(v[1][:, 0] - v[1][:, 1])}   dot right: L-R {np.round(v[-1][:, 0] - v[-1][:, 1])}")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    main()
