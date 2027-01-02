"""L164: one number for the two twins. In L161 each of the four cells of the fly's two pursuit roads had its own current and its own fluctuation, and a body that pulls to one side wrote a side:
the cell of the side where the object stays went up. Here (proposed by the ideas line, its H37) each left-right pair shares one current and one fluctuation: one number for the two AOTU019 cells and
one for the two AOTU025 cells. A number that both sides share can only keep what serves both. Everything else is L161's: the rule, its rate and times, the lives of ten minutes and the looks.
pull    the body pulls at 120 deg/s, the dot wanders
hold    the same pull, the dot stays 8 s at each side
free    no pull, the dot wanders
In the fly what raises AOTU019 is a state of the whole animal (Collie et al. 2025, doi 10.1101/2025.04.23.650240), one for both sides; that two twin cells share what they learn is not known.
python -m experiments.lazo.l164 FOLDER_OF_F03_LIVES [arms] [cords] [seconds]; python -m experiments.lazo.l164 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129, l132
from .l136 import steps
from .l142 import LONG, PULL
from .l161 import ARMS as BODIES, KINDS, Cells, dots, looks, robot, show

G, OUT = l02.G, Path("out/lazo/l164")
ARMS = ("pull", "hold", "free")


class Twins:
    """one number and one fluctuation for each left-right pair; who: the left and the right cell of each kind in turn"""
    def __init__(self, who, seed, eta):
        self.who, self.one = who, Cells(who[::2], seed, eta)

    @property
    def lift(self):
        return np.repeat(self.one.lift, 2)

    def own(self):
        return np.repeat(self.one.own(), 2)

    def step(self, seen):
        self.one.step(seen)


def life(job):
    arm, seed, seconds = job
    f, rider, pull = G["fly"], l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the steering rule on its searching brain
    who = np.concatenate([f.pick(t, s) for t in KINDS for s in ("left", "right")])
    assert len(who) == 2 * len(KINDS), len(who)
    cells = Twins(who, 161 + seed, p.eta)                         # the steering rule's own rate
    p.eta *= 0                                                    # the steering rule does not learn; its search stays
    k, lag, wander = BODIES[arm]
    tests, errs, lifts = [looks(p, rider, pull, cells, lag)], [], []
    r = robot(p, rider, k * pull, lag)
    p.b.rest()
    for i, a in enumerate(dots(wander, seed, seconds, r)):
        if i % steps(10.) == 0:
            lifts.append(cells.lift.copy())
        errs.append(r.step(a, cells, rule=p, learn=True))
    lifts.append(cells.lift.copy())
    tests.append(looks(p, rider, pull, cells, lag))
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{arm}_{seed}.npz", tests=np.array(tests), errs=np.array(errs), lifts=np.array(lifts), pull=pull)
    return arm, seed, pull, np.array(tests), np.array(errs), np.array(lifts)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0 = time.time()
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(ARMS)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    if sys.argv[1] == "table":
        for arm in arms:
            for s in seeds:
                if (OUT / f"{arm}_{s}.npz").exists():
                    with np.load(OUT / f"{arm}_{s}.npz") as q:
                        show(arm, s, float(q["pull"]), q["tests"], q["errs"], q["lifts"])
        sys.exit()
    G["folder"], seconds = sys.argv[1], float(sys.argv[4]) if len(sys.argv) > 4 else LONG
    if seconds != LONG:
        OUT = Path(f"out/tmp/l164_{seconds:.0f}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for got in pool.imap_unordered(life, [(a, s, seconds) for s in seeds for a in arms], chunksize=1):
            show(*got)
            print(f"    {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
