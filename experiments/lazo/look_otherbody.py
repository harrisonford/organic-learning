"""A look, nothing learns: do the numbers a life wrote serve a body that life never lived? In L169 (`tutu`) and L170 (`brake`) the four numbered cells (AOTU019 and AOTU025, one a side) learned
the cord's pull of 120 deg/s and its opposite. Here the numbers saved at birth and after each stage of those lives are put back, and the robot looks at a dot alone (40 deg to a side, 8 s, from
each side, as the lives' own looks) under pulls of half, once and one and a half times that size, to either side, and with no pull. If the body wrote a gain, what it wrote serves other sizes of
the same side; if it wrote a push to a side, half the pull leaves the dot past the front.
python -m experiments.lazo.look_otherbody FOLDER_OF_F03_LIVES [cords] [seconds of each look]; python -m experiments.lazo.look_otherbody table [cords]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129, l132, l163
from .l136 import steps
from .l138 import SECONDS, START
from .l142 import PULL, Robot
from .l161 import KINDS, Cells
from .look_flight import evened

G, OUT = l02.G, Path("out/lazo/look_otherbody")
LIVES = dict(tutu=Path("out/lazo/l169"), brake=Path("out/lazo/l170"))      # the saved lives: the arm and its folder
SIZES = (0., .5, 1., 1.5, -.5, -1., -1.5)                                   # the pulls tried, in units of the cord's first pull
SKIP, NEAR = 2., 20.                                                         # s left out of each look; deg that count as the front


def sources(seed):
    """(name, the four numbers): at birth, and after each stage of each saved life"""
    out = [("born", np.zeros(2 * len(KINDS)))]
    for arm, folder in LIVES.items():
        if (folder / f"{arm}_{seed}.npz").exists():
            with np.load(folder / f"{arm}_{seed}.npz") as z:
                out += [(f"{arm}{i + 1}", z["nums"][i + 2].astype(float)) for i in range(len(z["nums"]) - 2)]
    return out


def life(job):
    seed, seconds = job
    f, rider, pull = G["fly"], l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    kinds, side = f.type.astype(str), f.side.astype(str)
    evened(G["net"][0], kinds, side, "inout")                     # as the lives: in this process only
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the searching brain of the lives; nothing learns here
    num = Cells(np.concatenate([f.pick(t, s) for t in KINDS for s in ("left", "right")]), 161 + seed, 0.)
    Robot.step = l163.numbered(num)                               # the robot of the lives; with no rule the numbers are only held
    src, err = sources(seed), []
    for _, lift in src:
        num.lift = lift
        for k in SIZES:
            for s in (1, -1):
                r = Robot(p.b, rider, p.goal, k * pull)
                p.b.rest()
                err.append([r.step(s * START) for _ in range(steps(seconds))])
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{seed}.npz", err=np.reshape(err, (len(src), len(SIZES), 2, -1)), names=[n for n, _ in src], lifts=np.array([l for _, l in src]), pull=pull)
    return seed


def rests(err):
    """where the dot ends, deg (+ = the dot is to the left): the median after SKIP s; and the share of that time within NEAR deg of the front"""
    e = err[..., steps(SKIP):]
    return np.median(e, -1), (np.abs(e) < NEAR).mean(-1)


def show(seed):
    with np.load(OUT / f"{seed}.npz") as z:
        err, names, lifts, pull = z["err"], [str(n) for n in z["names"]], z["lifts"], float(z["pull"])
    at, near = rests(err)
    print(f"cord {seed}, first pull {pull:+.0f} deg/s | where the dot ends, deg, from the left/right start (share of the look within {NEAR:.0f} deg), by pull in units of the first: " + "  ".join(f"{k:+.1f}" for k in SIZES))
    for i, n in enumerate(names):
        print(f"   {n:<7} AOTU019 {lifts[i][0]:+5.1f}/{lifts[i][1]:+5.1f} | " + " | ".join(f"{at[i, j, 0]:+4.0f}/{at[i, j, 1]:+4.0f} ({near[i, j].mean():.2f})" for j in range(len(SIZES))))
    return dict(at=at, near=near, names=names, pull=pull)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0 = time.time()
    seeds = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "21,22,23").split(",")]
    seconds = float(sys.argv[3]) if len(sys.argv) > 3 else SECONDS
    if sys.argv[1] != "table":
        G["folder"] = sys.argv[1]
        if seconds != SECONDS:
            OUT = Path(f"out/tmp/look_otherbody_{seconds:.0f}")
        l68.ready()
        l98.setup("steady")
        G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
        with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
            for seed in pool.imap_unordered(life, [(s, seconds) for s in seeds], chunksize=1):
                print(f"cord {seed} done | {round(time.time() - t0)} s", flush=True)
    for s in seeds:
        if (OUT / f"{s}.npz").exists():
            show(s)
    print(round(time.time() - t0), "s")
