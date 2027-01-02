"""L155: the steering rule kept to the roads by which the fly pursues. In the fly an object is pursued through two parallel roads from the eye's LC10a cells to the steering cells (Collie et al. 2025,
doi 10.1101/2025.04.23.650240): AOTU025, coarse and constant, and AOTU019, fine, whose gain the fly changes with arousal, its own speed and the object's motion. Since L132 the rule may change what any
cell says to the 45 steering cells (21,136 synapses). Here it may change only what the cells of those roads say to them. The life is L152's `all`: one brain, the steering rule and the centre's rule on at
every step, the body pulls from birth, 64 episodes; the same looks before and after, so L152's `all` is the arm with the whole rule.
fine     only what AOTU019 says
coarse   only what AOTU025 says
roads    only what either says
python -m experiments.lazo.l155 FOLDER_OF_F03_LIVES [arms] [cords] [episodes]; python -m experiments.lazo.l155 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129, l132
from .centre import Centre
from .l136 import SHARE, SIDES
from .l137 import PRIZE
from .l142 import PULL, looks
from .l152 import EPISODES, line, live
from .look_flight import evened

G, OUT = l02.G, Path("out/lazo/l155")
ARMS = dict(fine=("AOTU019",), coarse=("AOTU025",), roads=("AOTU019", "AOTU025"))


def life(job):
    arm, seed, episodes = job
    f, rider, pull = G["fly"], l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    kinds, side = f.type.astype(str), f.side.astype(str)
    evened(G["net"][0], kinds, side, "inout")                     # in this process only: every life is its own fork
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the steering rule on its searching brain: the only brain of this life
    may = np.isin(kinds[p.pre], ARMS[arm])
    p.eta = p.eta * may                                           # a synapse whose sender is not of these roads never changes
    rng, kc, things = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), [{}, {}]
    for s in SIDES:                                               # the same two things as in L136 to L153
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
    log, kept, steer = live(p, rider, centre, things, np.flatnonzero(kinds == PRIZE), order, pull, mine)
    tests.append(looks(p.b, rider, p.goal, things, pull))
    assert (steer[:, ~may] == 1).all()
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{arm}_{seed}.npz", tests=np.array(tests), log=log, kept=kept, steer=steer, pull=pull, may=may)
    return arm, seed, np.array(tests), log, kept, steer, may


def more(steer, may):
    m = steer[-1][may]
    return f"the rule may change {int(may.sum())} synapses; at the end {int((np.abs(m - 1) >= .05).sum())} moved 0.05 or more, from {m.min():.2f} to {m.max():.2f}"


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(ARMS)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    if sys.argv[1] == "table":
        for arm in arms:
            for s in seeds:
                if (OUT / f"{arm}_{s}.npz").exists():
                    q = np.load(OUT / f"{arm}_{s}.npz")
                    print(f"{arm:<6} cord {s} | {line(q['tests'], q['log'], q['kept'], q['steer'])} | {more(q['steer'], q['may'])}")
        sys.exit()
    episodes = int(sys.argv[4]) if len(sys.argv) > 4 else EPISODES
    if episodes != EPISODES:
        OUT = Path(f"out/tmp/l155_{episodes}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed, tests, log, kept, steer, may in pool.imap_unordered(life, [(a, s, episodes) for s in seeds for a in arms], chunksize=1):
            print(f"{arm:<6} cord {seed} | {line(tests, log, kept, steer)} | {more(steer, may)} | {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
