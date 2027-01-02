"""L162: a body that changes, and the number of a cell. In L161 each of the four cells of the fly's two pursuit roads has a current of its own that fluctuates and keeps the fluctuation that seeing
more of the object follows (the steering rule's form, rate and times, on a cell). Under a pull it raised the cells of the side where the object then lives. Here that same life goes on through a body
that changes as in L153 and L158: ten minutes under the cord's pull, ten under its opposite, ten under the first again. The steering rule does not learn (its search stays).
turns       the cord's pull, its opposite, the first again
same        the cord's pull the three times: the same time with no change
play        no pull the three times: a free body that follows the dot (in L161 that raised the two AOTU019 cells, the fly's knob)
playlate    the same, and the wheels answer 0.3 s late (look_late): does the number stop lower in a body that swings with a high gain?
shake       the pull changes side every 8 s, the three times (proposed by the ideas line, its H36: what changes faster than the rule's own time is learned as a gain and not as a side)
At birth and after each stage, nothing learning and no fluctuation: looks of 8 s with the dot 40 deg to a side, with no pull, with the cord's pull and with its opposite, in the body of the arm.
python -m experiments.lazo.l162 FOLDER_OF_F03_LIVES [arms] [cords] [seconds per stage]; python -m experiments.lazo.l162 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129, l132
from .l136 import steps
from .l138 import SECONDS
from .l142 import LONG, PULL
from .l161 import KINDS, Cells, looks, robot

G, OUT = l02.G, Path("out/lazo/l162")
ARMS = dict(turns=((1, -1, 1), 0.), same=((1, 1, 1), 0.), play=((0, 0, 0), 0.), playlate=((0, 0, 0), .3),    # the pull of each stage, in units of the cord's pull; s the wheels answer late
            shake=((None, None, None), 0.))                       # None = the pull changes side every 8 s


def life(job):
    arm, seed, seconds = job
    f, rider, pull = G["fly"], l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the steering rule on its searching brain
    who = np.concatenate([f.pick(t, s) for t in KINDS for s in ("left", "right")])
    assert len(who) == 2 * len(KINDS), len(who)
    cells = Cells(who, 161 + seed, p.eta)                         # as in L161: its first stage is L161's pull life again
    p.eta *= 0                                                    # the steering rule does not learn; its search stays
    stages, lag = ARMS[arm]
    tests, errs, lifts = [looks(p, rider, pull, cells, lag)], [], []
    for i, k in enumerate(stages):
        r, e, q = robot(p, rider, 0. if k is None else k * pull, lag), [], []
        p.b.rest()
        for j, a in enumerate(l02.path(13200 + 100 * i + seed, seconds)):
            if k is None and j % steps(SECONDS) == 0:
                r.body.pull = (1 if j // steps(SECONDS) % 2 == 0 else -1) * pull
            if j % steps(10.) == 0:
                q.append(cells.lift.copy())
            e.append(r.step(a, cells, rule=p, learn=True))
        q.append(cells.lift.copy())
        errs.append(e)
        lifts.append(q)
        tests.append(looks(p, rider, pull, cells, lag))
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{arm}_{seed}.npz", tests=np.array(tests), errs=np.array(errs), lifts=np.array(lifts), pull=pull)
    return arm, seed, pull, np.array(tests), np.array(errs), np.array(lifts)


def show(arm, seed, pull, tests, errs, lifts):
    last = tests[..., steps(2.):]                                 # (born, after each stage) x pull tried (none, the cord's, its opposite) x side x step
    mid, sd = np.median(last, -1), last.std(-1)
    print(f"{arm:<8} cord {seed}, its pull {pull:+.0f}")
    for i in range(len(tests)):
        word = "born" if i == 0 else f"after stage {i} ({'shaken' if ARMS[arm][0][i - 1] is None else format(ARMS[arm][0][i - 1] * pull, '+.0f')})"
        own = "" if i == 0 else " | own current, mV (left/right): " + " | ".join(f"{t} {lifts[i - 1][-1][2 * j]:+.1f}/{lifts[i - 1][-1][2 * j + 1]:+.1f}" for j, t in enumerate(KINDS))
        see = "" if i == 0 else f" | in the stage the dot within 20 deg, by fifths: {' '.join(f'{v:.2f}' for v in (np.abs(errs[i - 1][:len(errs[i - 1]) // 5 * 5].reshape(5, -1)) < 20).mean(1))}"
        print(f"    {word:<22} holds the dot alone at (left/right, sd): " + " | ".join(f"{tag} {mid[i, k, 0]:+.0f}/{mid[i, k, 1]:+.0f} ({sd[i, k, 0]:.0f}/{sd[i, k, 1]:.0f})" for k, tag in enumerate(("no pull", "its pull", "the opposite"))) + own + see, flush=True)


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
        OUT = Path(f"out/tmp/l162_{seconds:.0f}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for got in pool.imap_unordered(life, [(a, s, seconds) for s in seeds for a in arms], chunksize=1):
            show(*got)
            print(f"    {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
