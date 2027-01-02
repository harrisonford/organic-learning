"""A probe, nothing learns: is a body that pulls the same thing, for the eye, as a thing that moves? The pull of these robots is a turn in deg/s added to the wheels, so a dot that stands still in the
world drifts across the eye at that speed. Here the body does not pull and the dot moves instead, and the newborn robot looks at it:
x1       the map as it is
fine x3  everything AOTU019 says, times 3 (the fly's knob of look_gain)
The dot starts 40 deg to a side and moves 8 s at 30, 60, 120 and 240 deg/s the way the cord's pull would drag it, and at 120 deg/s the other way. Per look: how far behind the dot the gaze stays
(median error of the last 6 s), how still (sd), the share of that time within 20 deg. Beside it, the still dot under the pull (look_gain's saved looks, which repeat to the number).
python -m experiments.lazo.look_chase FOLDER_OF_F03_LIVES [cords]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129, l132
from .l136 import steps
from .l138 import NEAR, SECONDS, START
from .l142 import PULL, Robot
from .world import STEP

G, OUT = l02.G, Path("out/lazo/look_chase")
ARMS = [("x1", 1.), ("fine x3", 3.)]
SPEEDS = (30., 60., 120., 240., -120.)                           # deg/s; + = the way the pull would drag the dot, - = the other way


def probe(seed):
    rider, side = l123.Rider(seed, True), (1 if seed % 2 else -1)
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # for its brain and its steering cells; it never learns here
    b, kinds, kept = p.b, G["fly"].type.astype(str), {}
    for name, gain in ARMS:
        old = [(slice(b.ptr[c], b.ptr[c + 1]), b.w[b.ptr[c]:b.ptr[c + 1]].copy()) for c in np.flatnonzero(kinds == "AOTU019")]
        for i, w in old:
            b.w[i] = w * gain
        out = []
        for v in SPEEDS:
            for s in (1, -1):
                r = Robot(b, rider, p.goal, 0.)
                b.rest()
                out.append([r.step(s * START - side * v * k * STEP) for k in range(steps(SECONDS))])      # a pull to the left drags a still dot to the right
        kept[name] = np.reshape(out, (len(SPEEDS), 2, -1))       # speed x side x step
        for i, w in old:
            b.w[i] = w
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{seed}.npz", pull=side * PULL, speeds=SPEEDS, **kept)
    return seed, side * PULL, kept


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    seeds = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "21,22,23").split(",")]
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for seed, pull, kept in pool.imap_unordered(probe, seeds, chunksize=1):
            print(f"\ncord {seed} | its pull {pull:+.0f} | from the left/right: the error held, deg (* = sd of 20 or more), share within {NEAR:.0f} deg | {round(time.time() - t0)} s")
            for j, v in enumerate(SPEEDS):
                row = []
                for name, _ in ARMS:
                    t = kept[name][j][:, steps(2.):]
                    row.append(f"{name} {'/'.join(f'{np.median(x):+.0f}' + ('*' if x.std() >= 20 else '') for x in t)}, {'/'.join(f'{(np.abs(x) < NEAR).mean():.2f}' for x in t)}")
                print(f"  dot at {v:+.0f} deg/s | " + " | ".join(row), flush=True)
    print(round(time.time() - t0), "s")
