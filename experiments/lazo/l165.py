"""L165: the number in every cell that depends on the eye. In L161 four cells chosen by hand had a current of their own that the body writes, and a body that plays raised the two AOTU019, the
cell the fly's state raises. Here the same rule (l161.Cells: its fluctuation, its rate, its limit) is in every cell for which the robot's eye (LC10a) is more than 0.05 of the input: 295 cells
of 59 types (look_heard), the two AOTU019 and the two AOTU025 among them, in the middle of the list. Does the body find AOTU019 by itself? The lives and the looks are L161's:
free    no pull, the dot wanders
pull    the body pulls at 120 deg/s, the dot wanders
The steering rule does not learn (its search stays). The 45 steering cells are not in the list: they have the steering rule's fluctuation.
python -m experiments.lazo.l165 FOLDER_OF_F03_LIVES [arms] [cords] [seconds]; python -m experiments.lazo.l165 FOLDER_OF_F03_LIVES table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129, l132
from .l136 import steps
from .l142 import LONG, PULL
from .l161 import ARMS as BODIES, KINDS, Cells, dots, looks, robot
from .look_heard import heard

G, OUT = l02.G, Path("out/lazo/l165")
ARMS, SHARE, TOP = ("free", "pull"), .05, 30                       # a cell is in if the eye is more than this share of its input; how many risers are named


def many():
    who, share, _ = heard()
    return who[share > SHARE]


def life(job):
    arm, seed, seconds = job
    rider, pull = l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the steering rule on its searching brain
    who = G["many"]                                               # chosen once before the lives part: three lives choosing at once did not fit in memory (vuelta344)
    assert float(np.dot(p.b.w, p.b.w)) == G["sum"]                 # the synapses the choice read are the ones this life is born with
    cells = Cells(who, 161 + seed, p.eta)                         # the steering rule's own rate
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
    np.savez(OUT / f"{arm}_{seed}.npz", tests=np.array(tests), errs=np.array(errs), lifts=np.array(lifts), pull=pull, who=who)
    return arm, seed, pull, np.array(tests), np.array(errs), np.array(lifts), who


def show(arm, seed, pull, tests, errs, lifts, who):
    f = G["fly"]
    name = lambda i: f"{f.type[who[i]] or '(no type)'} {str(f.side[who[i]])[:1].upper()}"
    last, end = tests[..., steps(2.):], lifts[-1]
    mid, sd, e, order = np.median(last, -1), last.std(-1), errs[:len(errs) // 10 * 10].reshape(10, -1), np.argsort(-end)
    rank = np.empty(len(end), int)
    rank[order] = np.arange(1, len(end) + 1)
    print(f"{arm:<5} cord {seed}, its pull {pull:+.0f} | {len(who)} cells | own current at the end, mV: mean {end.mean():+.2f}, sd {end.std():.2f}, at the limit {int((np.abs(end) > 9.99).sum())}")
    for t in KINDS:
        k = [i for i in range(len(who)) if f.type[who[i]] == t]
        print(f"    {t}: " + " | ".join(f"{str(f.side[who[i]])[:1].upper()} {end[i]:+.1f} mV, rank {rank[i]}" for i in k))
    print(f"    rose most: " + ", ".join(f"{name(i)} {end[i]:+.1f}" for i in order[:TOP]))
    print(f"    fell most: " + ", ".join(f"{name(i)} {end[i]:+.1f}" for i in order[::-1][:10]))
    print(f"    the dot in the life, by tenths: {' '.join(f'{v:+.0f}' for v in np.median(e, 1))} | within 20 deg: {' '.join(f'{v:.2f}' for v in (np.abs(e) < 20).mean(1))}")
    for i, tag in enumerate(("born", "end")):
        print(f"    {tag:<4} holds the dot alone at (left/right, sd): " + " | ".join(f"{word} {mid[i, k, 0]:+.0f}/{mid[i, k, 1]:+.0f} ({sd[i, k, 0]:.0f}/{sd[i, k, 1]:.0f})" for k, word in enumerate(("no pull", "its pull", "the opposite"))))


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(ARMS)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    if arms == ["table"]:
        for arm in ARMS:
            for s in seeds:
                if (OUT / f"{arm}_{s}.npz").exists():
                    with np.load(OUT / f"{arm}_{s}.npz") as q:
                        show(arm, s, float(q["pull"]), q["tests"], q["errs"], q["lifts"], q["who"])
        sys.exit()
    seconds = float(sys.argv[4]) if len(sys.argv) > 4 else LONG
    if seconds != LONG:
        OUT = Path(f"out/tmp/l165_{seconds:.0f}")
    G["many"], G["sum"] = many(), float(np.dot(G["net"][0].w, G["net"][0].w))
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for got in pool.imap_unordered(life, [(a, s, seconds) for s in seeds for a in arms], chunksize=1):
            show(*got)
            print(f"    {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
