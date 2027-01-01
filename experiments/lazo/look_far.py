"""After L103: the mean of every cell that says "to one side" complains as much at 30 deg as at 90, and with a pull to the left it complained more with the target a little to the left than far
to the right, so it taught the wrong way. The two AOTU025 are silent until the target is far. Which central cells of a newborn brain are like that, if nobody names them?
far: over 3 Hz with the target 60 to 90 deg to one side, three times as much as at 30, ahead and on the other side, in two sweeps running. Body held, nothing learns, the state of L99.
look.sh -m experiments.lazo.look_far SEEDS"""
import multiprocessing as mp
import os
import sys
from collections import Counter

import numpy as np

from . import l02, l35, l55, l65, l68, l80
from .look_teachers import says, sweep
from .world import Rover

G = l02.G


def far(hz):
    """left and right. The places are -90 -60 -30 0 30 60 90, + is to the left"""
    left, near, right = hz[5:].mean(0), hz[2:5].max(0), hz[:2].mean(0)
    return np.stack([(left > 3) & (left > 3 * near) & (left > 3 * right), (right > 3) & (right > 3 * near) & (right > 3 * left)])


def go(seed):
    f = G["fly"]
    goal = np.unique(np.concatenate([ix for k in G["read"].values() for ix, _ in k]))
    b = G["net"][0].twin(10300 + seed)
    b.__class__ = l65.Lit
    b.light(10300 + seed)
    eye, body = l35.Eye(), Rover()
    hz = [sweep(b, l80.rest(goal), goal, eye, body) for _ in range(4)]
    free = f.kind == "central"
    free[eye.cells], free[b.turns] = False, False
    pick = lambda rule: rule(hz[0]) & rule(hz[1]) & free
    two = np.stack([(f.type == "AOTU025") & (f.side == s) for s in ("left", "right")])
    test = (hz[2] + hz[3]) / 2                                   # other sweeps than those that chose
    return seed, {k: (c, np.array([test[:, x].mean(1) if x.any() else np.zeros(7) for x in c]), test[:, c.any(0)].mean(1)) for k, c in (("side", pick(says)), ("far", pick(far)), ("AOTU025", two))}


if __name__ == "__main__":
    l68.ready()
    l80.setup()
    l55.LIT = 8.
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3))) as pool:
        R = pool.map(go, [int(s) for s in sys.argv[1].split(",")], chunksize=1)
    f, told = G["fly"], Counter()
    for seed, r in R:
        for k, (c, each, mean) in r.items():
            print(seed, f"{k:<8} left {c[0].sum():>3} right {c[1].sum():>3}   the mean of all at -90 .. 90: {mean.round(1).tolist()}   left ones {each[0].round().astype(int).tolist()}  right ones {each[1].round().astype(int).tolist()}")
        told.update(set(zip(f.type[r["far"][0].any(0)], f.side[r["far"][0].any(0)])))
    print("far in all of them:", sorted(f"{t} {s}" for (t, s), n in told.items() if n == len(R)))
