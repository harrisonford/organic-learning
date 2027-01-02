"""L152: everything on at once, from birth. In L148 the two learnings (which thing pays, in the fly's learning centre; the body, by the steering rule of L132) fit in the same synapses, but each had its own stage:
the episodes ran with the steering rule off, and the body was learned in ten minutes of following a dot that never goes away. Here there are no stages. One brain, the searching one; the steering rule and the
centre's rule on at every step; the body pulls from birth; and all the robot lives is the episodes of L140 (a thing appears 40 deg to a side for up to 8 s; arriving at thing A fires the prize; 5 s of nothing).
A newborn pulled at 120 deg/s holds everything 40 deg or more from the front (L148) and never arrives: to earn the first prize it has to learn its body from the episodes themselves.
all     the body pulls, both rules on
still   the body pulls, the steering rule does not learn (its search stays): the control
free    no pull, both rules on: does the steering rule, on while things come and go, spoil what L148 saw?
Looks at birth and at the end, nothing learning: the dot alone, thing A, thing B, from both sides, 8 s, without the pull and with it (the pull of `all`, in the three arms).
The map is repaired by hand as in L143 (`even`); the things are the drawn fifths of L136.
python -m experiments.lazo.l152 FOLDER_OF_F03_LIVES [arms] [cords] [episodes]; python -m experiments.lazo.l152 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129, l132
from .centre import Centre
from .l136 import SHARE, SIDES, steps
from .l137 import PRIZE
from .l138 import NEAR, SECONDS, START
from .l140 import EATS, HOLD, PAUSE
from .l142 import PULL, Robot, looks
from .look_flight import evened
from .world import STEP

G, OUT, EPISODES, BLOCK = l02.G, Path("out/lazo/l152"), 64, 16
ARMS, WHAT = dict(all=(1, True), still=(1, False), free=(0, True)), ("dot", "A", "B")       # the pull of the life, in units of the cord's pull; does the steering rule learn


def live(p, rider, centre, things, prize, order, pull, mine):
    """the episodes, both rules on at every step. Per episode: thing, side, s it took to arrive (nan = it did not), share of it with the dot in front, where the dot was in its last second (median, deg).
    And after every BLOCK episodes: what each thing says to MBON27 by side, and the steering synapses"""
    r, none, log, kept, steer = Robot(p.b, rider, p.goal, pull), np.zeros(0, int), [], [], []
    p.b.rest()
    for k, (which, side) in enumerate(order):
        at, held, front, took, err = r.body.gaze() + side * START, 0, 0, np.nan, []
        for i in range(steps(SECONDS)):
            err.append(r.step(at, things[which], none, centre, p))
            near = abs(err[-1]) < NEAR
            held, front = (held + 1) * near, front + near
            if held >= steps(HOLD):
                took = (i + 1) * STEP
                break
        if took == took:                                          # it arrived: the thing stays a second, with the prize if it is thing A
            for _ in range(steps(EATS)):
                r.step(at, things[which], prize if which == 0 else none, centre, p)
        for _ in range(steps(PAUSE)):
            r.step(None, None, none, centre, p)
        log.append((which, side, took, front / (i + 1), float(np.median(err[-steps(1.):]))))
        if (k + 1) % BLOCK == 0 or k + 1 == len(order):
            kept.append([[float(centre.m[own[s]].mean()) for s in SIDES] for own in mine])
            steer.append(p.m.copy())
    return np.array(log), np.array(kept), np.array(steer)


def life(job):
    arm, seed, episodes = job
    k, learns = ARMS[arm]
    f, rider, pull = G["fly"], l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    kinds, side = f.type.astype(str), f.side.astype(str)
    evened(G["net"][0], kinds, side, "inout")                     # in this process only: every life is its own fork
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the steering rule on its searching brain: the only brain of this life
    p.eta *= learns
    rng, kc, things = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), [{}, {}]
    for s in SIDES:                                               # the same two things as in L136 to L148
        c = rng.permutation(kc[side[kc] == s])
        n = round(SHARE * len(c))
        things[0][s], things[1][s] = np.sort(c[:n]), np.sort(c[n:2 * n])
    rng = np.random.default_rng(140 + seed)
    order = np.concatenate([rng.permutation([(0, 1), (1, -1), (0, -1), (1, 1)]) for _ in range(-(-episodes // 4))])[:episodes]
    centre = Centre(p.b, kinds, order=False)
    assert centre.b.w is p.b.w and not np.isin(centre.slot, p.slot).any()      # one set of synapses, and the two rules change different ones
    post, pre = kinds[centre.mb][centre.post], centre.kc[centre.pre]
    mine = [{s: np.isin(pre, t[s]) & (post == "MBON27") for s in SIDES} for t in things]
    tests = [looks(p.b, rider, p.goal, things, pull)]             # pull (none, the cord's) x what x side x step
    log, kept, steer = live(p, rider, centre, things, np.flatnonzero(kinds == PRIZE), order, k * pull, mine)
    tests.append(looks(p.b, rider, p.goal, things, pull))
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{arm}_{seed}.npz", tests=np.array(tests), log=log, kept=kept, steer=steer, pull=pull)
    return arm, seed, np.array(tests), log, kept, steer


def line(tests, log, kept, steer):
    m = np.median(tests[..., steps(2.):], -1)                     # test x pull x what x side
    f = (np.abs(tests[..., steps(2.):]) < NEAR).mean(-1).mean(-1)          # test x pull x what
    show = lambda j: " > ".join(f"{n}: " + " ".join(f"{w} {f[i, j, q]:.2f} ({m[i, j, q, 0]:+.0f}/{m[i, j, q, 1]:+.0f})" for q, w in enumerate(WHAT)) for i, n in enumerate(("born", "after")))
    arr = lambda which: " ".join("+".join(str(int((t[:, 2] == t[:, 2]).sum())) for t in (b[(b[:, 0] == which) & (b[:, 1] == s)] for s in (1, -1))) for b in np.array_split(log, max(1, len(log) // BLOCK)))
    return (f"arrived from the left+right, by block of {BLOCK} episodes: at A {arr(0)} | at B {arr(1)} | left on MBON27 left/right after each block: A {' > '.join(f'{k[0][0]:.2f}/{k[0][1]:.2f}' for k in kept)} "
            f"B {' > '.join(f'{k[1][0]:.2f}/{k[1][1]:.2f}' for k in kept)} | steering synapses moved 0.05 or more: {' > '.join(str(int((np.abs(s - 1) >= .05).sum())) for s in steer)} of {steer.shape[1]} | "
            f"in front and where (left/right), no pull | {show(0)} || pulled | {show(1)}")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(ARMS)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    if sys.argv[1] == "table":
        for arm in arms:
            for s in seeds:
                if (OUT / f"{arm}_{s}.npz").exists():
                    q = np.load(OUT / f"{arm}_{s}.npz")
                    print(f"{arm:<5} cord {s} | {line(q['tests'], q['log'], q['kept'], q['steer'])}")
        sys.exit()
    episodes = int(sys.argv[4]) if len(sys.argv) > 4 else EPISODES
    if episodes != EPISODES:
        OUT = Path(f"out/tmp/l152_{episodes}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed, tests, log, kept, steer in pool.imap_unordered(life, [(a, s, episodes) for s in seeds for a in arms], chunksize=1):
            print(f"{arm:<5} cord {seed} | {line(tests, log, kept, steer)} | {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
