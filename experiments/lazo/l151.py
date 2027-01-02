"""L151: does what the robot learned of its body follow a body that changes?
The steering rule of L132 (`quick`) learns a pull of 120 deg/s in ten minutes, and what it leaves is a fixed push (L148's looks of the dot alone: without the pull the dot is left 9 to 21 deg off).
One life on the searching brain, the rule on all through, following a dot alone. Four stages of ten minutes:
1  the pull          2  no pull          3  the opposite pull          4  no pull
One brain only: the rule, the stages and the looks use the same synapses.
At birth and after every stage, nothing learning: looks of 8 s with the dot 40 deg to one side, with no pull, with the first pull and with its opposite.
Read: where the robot holds the dot (median and sd of the last 6 s), and by tenths of each stage where the dot is and the share of the time within 60 deg.
python -m experiments.lazo.l151 FOLDER_OF_F03_LIVES [cords] [seconds]; python -m experiments.lazo.l151 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129, l132
from .l136 import steps
from .l138 import SECONDS, START
from .l142 import LONG, PULL, Robot

G, OUT = l02.G, Path("out/lazo/l151")
STAGES, TRIED = (1, 0, -1, 0), (0, 1, -1)                         # the pull of each stage and of each look, in units of this cord's first pull
NAMES = ("born", "after the pull", "after none", "after the opposite", "after none again")


def looks(p, rider, pull):
    """pull (none, the first one, its opposite) x side x step: the error, deg (+ = the dot is to the left). Nothing learns"""
    out = []
    for k in TRIED:
        for s in (1, -1):
            r = Robot(p.b, rider, p.goal, k * pull)
            p.b.rest()
            out.append([r.step(s * START) for _ in range(steps(SECONDS))])
    return np.reshape(out, (len(TRIED), 2, -1))


def life(job):
    seed, seconds = job
    rider, pull = l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the steering rule on its searching brain
    tests, errs, steer = [looks(p, rider, pull)], [], [p.m.copy()]
    for i, k in enumerate(STAGES):
        r = Robot(p.b, rider, p.goal, k * pull)
        errs.append([r.step(a, rule=p) for a in l02.path(13200 + 1000 * i + seed, seconds)])
        tests.append(looks(p, rider, pull))
        steer.append(p.m.copy())
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{seed}.npz", tests=np.array(tests), errs=np.array(errs), steer=np.array(steer), pull=pull)
    return seed, pull, np.array(tests), np.array(errs), np.array(steer)


def show(seed, pull, tests, errs, steer):
    last = tests[..., steps(2.):]                                 # battery x pull tried x side x step
    mid, sd = np.median(last, -1), last.std(-1)
    print(f"cord {seed}, first pull {pull:+.0f} deg/s. Where it holds the dot alone, deg, from the left/right (median of the last 6 s; + = to the left) and sd:")
    for i, name in enumerate(NAMES):
        print(f"  {name:<19} | " + " | ".join(f"{tag} {mid[i, k, 0]:+.0f}/{mid[i, k, 1]:+.0f} (sd {sd[i, k, 0]:.0f}/{sd[i, k, 1]:.0f})" for k, tag in enumerate(("no pull", "the first pull", "its opposite"))) +
              f" | steering synapses that moved 0.05 or more from birth: {int((np.abs(steer[i] - steer[0]) >= .05).sum())} of {steer.shape[1]}; from the stage before: {int((np.abs(steer[i] - steer[max(i - 1, 0)]) >= .05).sum())}")
    for i, k in enumerate(STAGES):
        e = errs[i].reshape(10, -1)
        print(f"  stage {i + 1}, pull {k * pull:+.0f} | by tenths, where the dot is: {' '.join(f'{v:+.0f}' for v in np.median(e, 1))} | within 60 deg: {' '.join(f'{v:.2f}' for v in (np.abs(e) < 60).mean(1))}")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0 = time.time()
    seeds = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "21,22,23").split(",")]
    if sys.argv[1] == "table":
        for s in seeds:
            if (OUT / f"{s}.npz").exists():
                with np.load(OUT / f"{s}.npz") as q:
                    show(s, float(q["pull"]), q["tests"], q["errs"], q["steer"])
        sys.exit()
    G["folder"], seconds = sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else LONG
    if seconds != LONG:
        OUT = Path(f"out/tmp/l151_{seconds:.0f}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(life, [(s, seconds) for s in seeds], chunksize=1):
            show(*r)
            print(round(time.time() - t0), "s", flush=True)
    print(round(time.time() - t0), "s")
