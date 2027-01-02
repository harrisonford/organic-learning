"""L154: a thing seen one step nearer the eye. From L136 to L153 the programme fires a thing's Kenyon cells at 100 Hz: a drawn fifth of the seeing ones (KCg-d), or in L150 those the map picks. Here the
plug moves one synapse toward the eye: a thing is a few cells of the fly's own eye, of the types that reach those Kenyon cells in the map, and which Kenyon cells fire and how much is the map's:
thing A   aMe12, MTe30, LTe25 (5 cells a side)          thing B   MTe32, aMe20, MTe40 (3 cells a side)
fired at 200 Hz times how much the robot's eye sees (look_colour.py: at 100 Hz the Kenyon cells answer at 11 to 14 Hz and MBON27 stays under 6; at 200 Hz 34 to 37 answer at 20 to 25 Hz and MBON27
gives 12 and 23 Hz; whether those cells reach 200 Hz in the animal I do not know). The life is L152's: one brain, the steering rule and the centre's rule on at every step, 64 episodes, thing A prized.
eye      the body pulls from birth, as L152's `all`
eyefree  no pull, as L152's `free`
Looks at birth and at the end as in L152. And on the bench, at birth and at the end, nothing learning: each thing's eye cells of a side fired a second; which Kenyon cells answer and what MBON27 says.
python -m experiments.lazo.l154 FOLDER_OF_F03_LIVES [arms] [cords] [episodes]; python -m experiments.lazo.l154 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l68, l88, l98, l123, l129, l132
from .centre import Centre
from .l136 import SIDES
from .l137 import PRIZE
from .l142 import PULL, Robot, looks
from .l152 import BLOCK, EPISODES, line, live
from .look_channels import THINGS
from .look_flight import evened
from .world import STEP

G, OUT, RATE = l02.G, Path("out/lazo/l154"), 200.
ARMS = dict(eye=1, eyefree=0)                                     # the pull of the life, in units of the cord's pull


def bench(p, things, kc, out):
    """thing x side: the Kenyon cells of that side that answer (5 Hz or more) when its eye cells of that side fire at RATE, their mean rate, and the rate of the output cells named, that side.
    The brain as in a look (20 ms at a time, the steering cells at rest), 0.2 s to settle and a second counted"""
    got = []
    for t in things:
        for s in SIDES:
            p.b.rest()
            n = np.zeros(p.b.n)
            for i in range(60):
                k = p.b.run(STEP * 1e3, t[s], np.full(len(t[s]), RATE), p.goal, l55.REST)
                n += k * (i >= 10)
            on = kc[s][n[kc[s]] >= 5]
            got.append((on, float(n[on].mean()) if len(on) else 0., [float(n[o[s]].mean()) for o in out]))
    p.b.rest()
    return got


def life(job):
    arm, seed, episodes = job
    f, rider, pull = G["fly"], l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    kinds, side = f.type.astype(str), f.side.astype(str)
    evened(G["net"][0], kinds, side, "inout")                     # in this process only: every life is its own fork
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the steering rule on its searching brain: the only brain of this life
    Robot.rate = RATE                                             # in this process: the plug of a thing fully seen
    things = [{s: np.flatnonzero(np.isin(kinds, THINGS[k]) & (side == s)) for s in SIDES} for k in ("A", "B")]
    kc = {s: np.flatnonzero((kinds == "KCg-d") & (side == s)) for s in SIDES}
    out = [{s: np.flatnonzero((kinds == q) & (side == s)) for s in SIDES} for q in ("MBON27", "MBON32", "MBON35")]
    rng = np.random.default_rng(140 + seed)
    order = np.concatenate([rng.permutation([(0, 1), (1, -1), (0, -1), (1, 1)]) for _ in range(-(-episodes // 4))])[:episodes]
    centre = Centre(p.b, kinds, order=False)
    assert centre.b.w is p.b.w and not np.isin(centre.slot, p.slot).any()      # one set of synapses, and the two rules change different ones
    born = bench(p, things, kc, out)
    post, pre = kinds[centre.mb][centre.post], centre.kc[centre.pre]
    mine = [{s: np.isin(pre, born[2 * i + j][0]) & (post == "MBON27") for j, s in enumerate(SIDES)} for i in range(2)]      # what the Kenyon cells that answer to each thing at birth say to MBON27
    tests = [looks(p.b, rider, p.goal, things, pull)]             # pull (none, the cord's) x what x side x step
    log, kept, steer = live(p, rider, centre, things, np.flatnonzero(kinds == PRIZE), order, ARMS[arm] * pull, mine)
    tests.append(looks(p.b, rider, p.goal, things, pull))
    end = bench(p, things, kc, out)
    sizes = np.array([[len(x[0]), x[1], *x[2]] for x in born + end]).reshape(2, 2, 2, -1)      # (born, end) x thing x side x (cells, their Hz, MBON27, MBON32, MBON35)
    same = [len(np.intersect1d(born[j][0], born[2 + j][0])) for j in range(2)]                  # Kenyon cells the two things share at birth, by side
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{arm}_{seed}.npz", tests=np.array(tests), log=log, kept=kept, steer=steer, pull=pull, bench=sizes, same=same)
    return arm, seed, np.array(tests), log, kept, steer, sizes, same


def more(sizes, same):
    b = lambda i: " | ".join(f"{n} {'/'.join(f'{sizes[i, t, s, 0]:.0f} at {sizes[i, t, s, 1]:.0f} Hz, MBON27 {sizes[i, t, s, 2]:.0f}' for s in (0, 1))}" for t, n in enumerate("AB"))
    return f"on the bench, Kenyon cells answering left/right and MBON27 of that side | born: {b(0)} | after: {b(1)} | shared at birth {same[0]}/{same[1]}"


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
        OUT = Path(f"out/tmp/l154_{episodes}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed, tests, log, kept, steer, sizes, same in pool.imap_unordered(life, [(a, s, episodes) for s in seeds for a in arms], chunksize=1):
            print(f"{arm:<7} cord {seed} | {line(tests, log, kept, steer)} | {more(sizes, same)} | {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
