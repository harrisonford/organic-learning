"""A probe, nothing learns: does the fly's knob need the steering cells to be active by themselves? In this robot each of the 45 steering cells carries a current of its own that keeps it firing at
about 30 Hz with nothing to see (L88, L129). AOTU019 is a brake on the other side's steering cells. In the Fable line's robot, whose output cells are almost silent when it is sated, everything
AOTU019 says times 3 changed nothing (its F57). Here the newborn robot looks at a dot (8 s from 40 deg to a side, with the cord's pull and without it) with its steering cells settled at 30 Hz (as
always), at 10 Hz and with no current of their own, each with the map as it is and with AOTU019 times 3.
python -m experiments.lazo.look_own FOLDER_OF_F03_LIVES [cords]"""
import gc
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l68, l98, l123, l129, l132
from .l136 import steps
from .l138 import NEAR, SECONDS, START
from .l142 import PULL, Robot

G, OUT = l02.G, Path("out/lazo/look_own")
RATES, GAINS = (30., 10., 0.), (1., 3.)


def probe(seed):
    rider, pull, kept, rest = l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL, {}, {}
    for rate in RATES:
        if rate:
            l129.awake(seed, rate)                                # the current each steering cell finds to fire at this rate
        else:
            l129.awake(seed, 30.)
            l55.REST = np.zeros_like(l55.REST)                    # none of its own
        rest[f"{rate:g}"] = np.array(l55.REST, float)
        p = l132.rule("quick", seed)                              # for its brain and its steering cells; it never learns here
        b, kinds = p.b, G["fly"].type.astype(str)
        rows = np.concatenate([np.arange(b.ptr[c], b.ptr[c + 1]) for c in np.flatnonzero(kinds == "AOTU019")])
        old = b.w[rows].copy()
        for gain in GAINS:
            b.w[rows] = old * gain
            out = []
            for k in (1, 0):
                for s in (1, -1):
                    r = Robot(b, rider, p.goal, k * pull)
                    b.rest()
                    out.append([r.step(s * START) for _ in range(steps(SECONDS))])
            kept[f"{rate:g} Hz x{gain:g}"] = np.reshape(out, (2, 2, -1))      # pull (the cord's, none) x side x step
        b.w[rows] = old
        del p, b, r                                               # one brain at a time in memory
        gc.collect()
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{seed}.npz", pull=pull, **kept, **{f"rest {k}": v for k, v in rest.items()})
    return seed, pull, kept, rest


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    seeds = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "21,22,23").split(",")]
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for seed, pull, kept, rest in pool.imap_unordered(probe, seeds, chunksize=1):
            print(f"\ncord {seed} | pull {pull:+.0f} | the steering cells' own current, mV (mean): " + ", ".join(f"{k} Hz {np.mean(v):.1f}" for k, v in rest.items())
                  + f" | left/right: held at deg (* = sd of 20 or more), share within {NEAR:.0f} deg | {round(time.time() - t0)} s")
            for k, word in enumerate(("pulled", "no pull")):
                row = []
                for name in kept:
                    t = kept[name][k][:, steps(2.):]
                    row.append(f"{name} {'/'.join(f'{np.median(x):+.0f}' + ('*' if x.std() >= 20 else '') for x in t)}, {'/'.join(f'{(np.abs(x) < NEAR).mean():.2f}' for x in t)}")
                print(f"  {word} | " + " | ".join(row), flush=True)
    print(round(time.time() - t0), "s")
