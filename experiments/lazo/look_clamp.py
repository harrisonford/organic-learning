"""A probe, nothing learns: the error clamped. The dot is kept at a fixed angle from where the robot looks, whatever the robot does, so turning never brings it nearer (the fly's "open loop"). Two things
a constant pull asks of a controller can then be read straight from the turning: does the turning build up while the error stays (something that accumulates), and does it go on once the dot is gone
(something that holds)? And the robot's steering by where the dot is, with the fly's fine pursuit road (AOTU019) or its coarse one (AOTU025) silenced.
One look: 1 s with nothing, 6 s with the dot at e deg to a side of the gaze, 3 s with nothing. e = 10, 20, 40, 80, 120 deg, both sides. No pull.
python -m experiments.lazo.look_clamp FOLDER_OF_F03_LIVES [cords]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129, l132
from .l136 import steps
from .l142 import Robot
from .world import STEP

G, OUT = l02.G, Path("out/lazo/look_clamp")
CUTS, ERRORS, BEFORE, ON, AFTER = dict(whole=(), fine=("AOTU019",), coarse=("AOTU025",)), (10., 20., 40., 80., 120.), 1., 6., 3.


def probe(seed):
    rider = l123.Rider(seed, True)
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # for its brain and its steering cells; it never learns here
    b, kinds, kept = p.b, G["fly"].type.astype(str), {}
    for name, types in CUTS.items():
        cells = np.flatnonzero(np.isin(kinds, types))
        old = [(slice(b.ptr[c], b.ptr[c + 1]), b.w[b.ptr[c]:b.ptr[c + 1]].copy()) for c in cells]
        for i, _ in old:
            b.w[i] = 0
        out = []
        for e in ERRORS:
            for s in (1, -1):
                r, gaze = Robot(b, rider, p.goal), []
                b.rest()
                for k in range(steps(BEFORE + ON + AFTER)):
                    on = steps(BEFORE) <= k < steps(BEFORE + ON)
                    r.step(r.body.gaze() + s * e if on else None)
                    gaze.append(r.body.gaze())
                out.append(s * np.degrees(np.unwrap(np.radians(gaze))))       # deg turned, + = toward the side of the dot
        kept[name] = np.reshape(out, (len(ERRORS), 2, -1))       # error x side x step
        for i, w in old:
            b.w[i] = w
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{seed}.npz", **kept)
    return seed, kept


def rate(x, a, z):
    """deg/s toward the dot between a and z seconds of the look, both sides together"""
    return float(np.mean((x[:, steps(z) - 1] - x[:, steps(a)]) / (z - a - STEP)))


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    seeds = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "21,22,23").split(",")]
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for seed, kept in pool.imap_unordered(probe, seeds, chunksize=1):
            print(f"\ncord {seed} | deg/s toward the dot: before it | 0.5 to 2 s of it | 4 to 6 s of it | 0 to 0.3 s after | 0.3 to 1 s after | 1 to 3 s after | {round(time.time() - t0)} s")
            for name in CUTS:
                for j, e in enumerate(ERRORS):
                    x = kept[name][j]
                    w = [(0., BEFORE), (BEFORE + .5, BEFORE + 2.), (BEFORE + 4., BEFORE + 6.), (BEFORE + ON, BEFORE + ON + .3), (BEFORE + ON + .3, BEFORE + ON + 1.), (BEFORE + ON + 1., BEFORE + ON + 3.)]
                    print(f"  {name:<6} {e:>4.0f} deg | " + " | ".join(f"{rate(x, a, z):+6.1f}" for a, z in w) + f" | by side, 0.5 to 6 s: {'/'.join(f'{(x[k, steps(BEFORE + 6.) - 1] - x[k, steps(BEFORE + .5)]) / 5.5:+.1f}' for k in (0, 1))}", flush=True)
    print(round(time.time() - t0), "s")
