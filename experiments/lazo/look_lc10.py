"""A probe, nothing learns: the eye the fly has. The robot's camera drives one class of the eye cells that talk to the fly's pursuit roads, LC10a. In the fly the other classes answer to the target
too (LC10b, c and d: their answers stay the same when the male starts courting, only LC10a's gain rises; Hindmarsh Sten et al. 2021, doi 10.1038/s41586-021-03714-w), and in the map the fine road
(AOTU019) hears as much from LC10d as from LC10a (look_hears). Here the camera also drives the other classes, each cell with the same kind of field at its own place as the LC10a cells have, in
the newborn brain, and the robot looks at a dot: 8 s from 40 deg to a side, with the cord's pull and without it.
a      the eye as it is                         ad     LC10a and LC10d                         all    LC10a, b, c and d
python -m experiments.lazo.look_lc10 FOLDER_OF_F03_LIVES [cords]"""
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
from .world import Motion

G, OUT = l02.G, Path("out/lazo/look_lc10")
ARMS = dict(a=(), ad=("LC10d",), all=("LC10b", "LC10c", "LC10d"))


def extra(classes):
    """the cells of those classes that have a place in the eye"""
    kinds = G["fly"].type.astype(str)
    cells = np.flatnonzero(np.logical_or.reduce([np.char.startswith(kinds, c) for c in classes])) if classes else np.zeros(0, int)
    return cells[~np.isnan(G["az"][cells])]


class Whole:
    """the robot's eye and more cells driven as its LC10a cells are; what the rule would hear (near.seen) is untouched"""
    def __init__(self, eye, cells):
        self.eye, self.near, self.cells = eye, eye.near, np.concatenate([eye.cells, cells])
        self.more = Motion(G["az"][cells], G["el"][cells], np.asarray(G["fly"].side[cells] == "left")) if len(cells) else None

    def __call__(self, lum):
        hz = self.eye(lum)
        return hz if self.more is None else np.concatenate([hz, self.more(lum) * 100.])


def probe(seed):
    rider, pull = l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # for its brain and its steering cells; it never learns here
    b, kept = p.b, {}
    for arm, classes in ARMS.items():
        cells, out = extra(classes), []
        for k in (1, 0):
            for s in (1, -1):
                r = Robot(b, rider, p.goal, k * pull)
                r.eye = Whole(r.eye, cells)
                b.rest()
                out.append([r.step(s * START) for _ in range(steps(SECONDS))])
        kept[arm] = np.reshape(out, (2, 2, -1))                   # pull (the cord's, none) x side x step
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{seed}.npz", pull=pull, **kept)
    return seed, pull, kept


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    seeds = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "21,22,23").split(",")]
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    kinds = G["fly"].type.astype(str)
    every = np.flatnonzero(np.char.startswith(kinds, "LC10"))
    print("LC10 cells in the map, and those with a place in the eye: " + ", ".join(f"{t} {n} ({int((~np.isnan(G['az'][every[kinds[every] == t]])).sum())})" for t, n in zip(*np.unique(kinds[every], return_counts=True)))
          + f" | the robot's eye: {len(G['lc'])} | added: " + ", ".join(f"{a} {len(extra(c))}" for a, c in ARMS.items()), flush=True)
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for seed, pull, kept in pool.imap_unordered(probe, seeds, chunksize=1):
            print(f"\ncord {seed} | pull {pull:+.0f} | left/right: held at deg (* = sd of 20 or more), share within {NEAR:.0f} deg, sd | {round(time.time() - t0)} s")
            for k, word in enumerate(("pulled", "no pull")):
                row = []
                for name in kept:
                    t = kept[name][k][:, steps(2.):]
                    row.append(f"{name} {'/'.join(f'{np.median(x):+.0f}' + ('*' if x.std() >= 20 else '') for x in t)}, {'/'.join(f'{(np.abs(x) < NEAR).mean():.2f}' for x in t)}, {'/'.join(f'{x.std():.0f}' for x in t)}")
                print(f"  {word} | " + " | ".join(row), flush=True)
    print(round(time.time() - t0), "s")
