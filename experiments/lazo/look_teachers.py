"""L103, before its prediction: which central cells of a newborn brain say that the target is to one side, and do they say it as the two AOTU025 that I picked? Body held, nothing learns, in
the state in which it lives (L98 soft: the currents of driving, see-saw at 8 mV). The target sweeps past the whole eye at 75 deg/s; the criterion is that of L74 (look_blur_who): over
3 Hz with the target 30 to 90 deg off, three times as much as ahead and as on the other side, in two sweeps running. Then two more sweeps, by where the target is.
look.sh -m experiments.lazo.look_teachers SEEDS"""
import multiprocessing as mp
import os
import sys
from collections import Counter

import numpy as np

from . import l02, l35, l55, l65, l68, l80
from .world import STEP, Rover

G, EDGES = l02.G, np.arange(-105, 106, 30)                      # the whole sweep, in places 30 deg wide


def sweep(b, rest, goal, eye, body):
    """spikes of every cell with the target at each place, Hz"""
    n, t = np.zeros((len(EDGES) - 1, b.n)), np.zeros(len(EDGES) - 1)
    for a in np.concatenate([np.arange(-105, 105, 75 * STEP), np.arange(105, -105, -75 * STEP)]):
        body.place(a, .55)
        body.mj.mj_forward(body.model, body.d)
        i = min(int((a + 105) // 30), len(t) - 1)
        n[i] += b.run(STEP * 1e3, eye.cells, eye(body.look()), goal, rest)
        t[i] += STEP
    return n / t[:, None]


def says(hz):
    """left and right: the places are -90 -60 -30 0 30 60 90, + is to the left"""
    left, ahead, right = hz[4:].mean(0), hz[3], hz[:3].mean(0)
    return np.stack([(left > 3) & (left > 3 * ahead) & (left > 3 * right), (right > 3) & (right > 3 * ahead) & (right > 3 * left)])


def chosen(seed, w=None):
    """central cells, not the eye's, that say so in two sweeps before birth; and the brain, to go on with"""
    f = G["fly"]
    goal = np.unique(np.concatenate([ix for k in G["read"].values() for ix, _ in k]))
    b = G["net"][0].twin(10300 + seed)
    b.__class__ = l65.Lit
    b.light(10300 + seed)
    eye, body = l35.Eye(), Rover()
    both = says(sweep(b, l80.rest(goal), goal, eye, body)) & says(sweep(b, l80.rest(goal), goal, eye, body)) & (f.kind == "central")
    both[:, eye.cells] = False
    both[:, b.turns] = False                                    # those that search do not teach
    return both, lambda: sweep(b, l80.rest(goal), goal, eye, body)


def go(seed):
    both, more = chosen(seed)
    f, hz = G["fly"], (more() + more()) / 2
    two = np.stack([(f.type == "AOTU025") & (f.side == s) for s in ("left", "right")])
    return seed, both, hz, [[hz[:, x].mean(1) for x in c] + [hz[:, c.any(0)].mean(1)] for c in (both, two)]


if __name__ == "__main__":
    l68.ready()
    l80.setup()
    l55.LIT = 8.
    f, who = G["fly"], []
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for seed, both, hz, r in pool.imap(go, [int(s) for s in sys.argv[1].split(",")], chunksize=1):
            who.append(both)
            print(f"brain {seed}: {both[0].sum()} say left, {both[1].sum()} right; AOTU025 among them: {(f.type[both.any(0)] == 'AOTU025').sum()}; on the side they speak for, {np.mean(f.side[both[0]] == 'left'):.2f} and {np.mean(f.side[both[1]] == 'right'):.2f}")
            for name, x in zip(("chosen", "AOTU025"), r):
                print(f"   {name:<8} Hz with the target at -90 ... +90: left ones {x[0].round(1).tolist()}  right ones {x[1].round(1).tolist()}  all {x[2].round(1).tolist()}", flush=True)
    every, types = np.all([w.any(0) for w in who], 0), Counter(f.type[who[0].any(0)].astype(str))
    print(f"in all of these brains: {every.sum()}; kinds in the first: {len(types)}, {types.most_common(25)}")
