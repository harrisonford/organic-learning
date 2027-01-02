"""A probe, nothing learns: where does the fly's knob act? Everything AOTU019 says, times 3, makes up for a pulling body (look_gain). The steering rule kept to what AOTU019 says to the 45 steering
cells (49 synapses) did not learn the body there (L155). Is that where the knob acts? In the newborn brain, times 3:
all      everything AOTU019 says (look_gain's `fine x3`)
direct   only what it says to the steering cells
rest     everything but that
The robot looks at a dot: 8 s from 40 deg to a side, with the cord's pull and without it.
python -m experiments.lazo.look_where FOLDER_OF_F03_LIVES [cords]"""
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

G, OUT = l02.G, Path("out/lazo/look_where")
ARMS, GAIN = ("x1", "all", "direct", "rest"), 3.


def probe(seed):
    rider, pull = l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # for its brain and its steering cells; it never learns here
    b, kinds, kept = p.b, G["fly"].type.astype(str), {}
    rows = np.concatenate([np.arange(b.ptr[c], b.ptr[c + 1]) for c in np.flatnonzero(kinds == "AOTU019")])
    direct, old = np.isin(b.dst[rows], p.goal), b.w[rows].copy()
    which = dict(x1=np.zeros(len(rows), bool), all=np.ones(len(rows), bool), direct=direct, rest=~direct)
    for name in ARMS:
        b.w[rows] = np.where(which[name], old * GAIN, old)
        out = []
        for k in (1, 0):
            for s in (1, -1):
                r = Robot(b, rider, p.goal, k * pull)
                b.rest()
                out.append([r.step(s * START) for _ in range(steps(SECONDS))])
        kept[name] = np.reshape(out, (2, 2, -1))                  # pull (the cord's, none) x side x step
    b.w[rows] = old
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{seed}.npz", pull=pull, n_direct=int(direct.sum()), total=len(rows), share=float(np.abs(old[direct]).sum() / np.abs(old).sum()), **kept)
    return seed, pull, kept, int(direct.sum()), len(rows), float(np.abs(old[direct]).sum() / np.abs(old).sum())


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    seeds = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "21,22,23").split(",")]
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for seed, pull, kept, n, total, share in pool.imap_unordered(probe, seeds, chunksize=1):
            print(f"\ncord {seed} | pull {pull:+.0f} | of AOTU019's {total} synapses, {n} go to steering cells ({share:.2f} of all it says) | left/right: held at deg (* = sd of 20 or more), share within {NEAR:.0f} deg | {round(time.time() - t0)} s")
            for k, word in enumerate(("pulled", "no pull")):
                row = []
                for name in ARMS:
                    t = kept[name][k][:, steps(2.):]
                    row.append(f"{name} {'/'.join(f'{np.median(x):+.0f}' + ('*' if x.std() >= 20 else '') for x in t)}, {'/'.join(f'{(np.abs(x) < NEAR).mean():.2f}' for x in t)}")
                print(f"  {word} | " + " | ".join(row), flush=True)
    print(round(time.time() - t0), "s")
