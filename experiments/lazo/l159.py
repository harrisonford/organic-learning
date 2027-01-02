"""L159: everything by the fly's own cells. A thing enters through a few cells of the fly's own eye (L154), the robot pursues it through the fly's own pursuit roads with the fly's knob up from birth
(everything AOTU019 says, times 3: L155, L158), and the fly's learning centre learns which thing pays. The body pulls from birth; 64 episodes; the life of L154's `eye`.
knob    the steering rule learns as always
alone   the steering rule does not learn (its search stays): nothing of the body is learned
L154's `eye` is the same life with the map as it is and the rule on. The knob is set by hand before the rule is made.
python -m experiments.lazo.l159 FOLDER_OF_F03_LIVES [arms] [cords] [episodes]; python -m experiments.lazo.l159 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129, l132
from .centre import Centre
from .l136 import SIDES
from .l137 import PRIZE
from .l142 import PULL, Robot, looks
from .l152 import EPISODES, line, live
from .l154 import RATE, bench, more
from .look_channels import THINGS
from .look_flight import evened

G, OUT = l02.G, Path("out/lazo/l159")
KNOB, GAIN = "AOTU019", 3.
ARMS = dict(knob=True, alone=False)                               # does the steering rule learn


def life(job):
    arm, seed, episodes = job
    f, rider, pull = G["fly"], l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    kinds, side, b = f.type.astype(str), f.side.astype(str), G["net"][0]
    evened(b, kinds, side, "inout")                               # in this process only: every life is its own fork
    rows = np.concatenate([np.arange(b.ptr[c], b.ptr[c + 1]) for c in np.flatnonzero(kinds == KNOB)])
    b.w[rows] *= GAIN                                             # the knob, by hand, before the rule is made
    turned = b.w[rows].copy()
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the steering rule on its searching brain: the only brain of this life, with its own copy of the synapses
    assert np.array_equal(p.b.w[rows], turned) and np.array_equal(p.w0, p.b.w[p.slot])
    p.eta *= ARMS[arm]
    Robot.rate = RATE                                             # in this process: the plug of a thing fully seen
    things = [{s: np.flatnonzero(np.isin(kinds, THINGS[k]) & (side == s)) for s in SIDES} for k in ("A", "B")]
    kc = {s: np.flatnonzero((kinds == "KCg-d") & (side == s)) for s in SIDES}
    out = [{s: np.flatnonzero((kinds == q) & (side == s)) for s in SIDES} for q in ("MBON27", "MBON32", "MBON35")]
    rng = np.random.default_rng(140 + seed)
    order = np.concatenate([rng.permutation([(0, 1), (1, -1), (0, -1), (1, 1)]) for _ in range(-(-episodes // 4))])[:episodes]      # the episodes of L154
    centre = Centre(p.b, kinds, order=False)
    assert centre.b.w is p.b.w and not np.isin(centre.slot, p.slot).any()      # one set of synapses, and the two rules change different ones
    born = bench(p, things, kc, out)
    post, pre = kinds[centre.mb][centre.post], centre.kc[centre.pre]
    mine = [{s: np.isin(pre, born[2 * i + j][0]) & (post == "MBON27") for j, s in enumerate(SIDES)} for i in range(2)]      # what the Kenyon cells that answer to each thing at birth say to MBON27
    tests = [looks(p.b, rider, p.goal, things, pull)]             # pull (none, the cord's) x what x side x step
    log, kept, steer = live(p, rider, centre, things, np.flatnonzero(kinds == PRIZE), order, pull, mine)
    tests.append(looks(p.b, rider, p.goal, things, pull))
    end = bench(p, things, kc, out)
    sizes = np.array([[len(x[0]), x[1], *x[2]] for x in born + end]).reshape(2, 2, 2, -1)      # (born, end) x thing x side x (cells, their Hz, MBON27, MBON32, MBON35)
    same = [len(np.intersect1d(born[j][0], born[2 + j][0])) for j in range(2)]                  # Kenyon cells the two things share at birth, by side
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{arm}_{seed}.npz", tests=np.array(tests), log=log, kept=kept, steer=steer, pull=pull, bench=sizes, same=same)
    return arm, seed, np.array(tests), log, kept, steer, sizes, same


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(ARMS)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    if sys.argv[1] == "table":
        for arm in arms:
            for s in seeds:
                if (OUT / f"{arm}_{s}.npz").exists():
                    q = np.load(OUT / f"{arm}_{s}.npz")
                    print(f"{arm:<7} cord {s} | {line(q['tests'], q['log'], q['kept'], q['steer'])} | {more(q['bench'], q['same'])}")
        sys.exit()
    episodes = int(sys.argv[4]) if len(sys.argv) > 4 else EPISODES
    if episodes != EPISODES:
        OUT = Path(f"out/tmp/l159_{episodes}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed, tests, log, kept, steer, sizes, same in pool.imap_unordered(life, [(a, s, episodes) for s in seeds for a in arms], chunksize=1):
            print(f"{arm:<7} cord {seed} | {line(tests, log, kept, steer)} | {more(sizes, same)} | {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
