"""A probe, nothing learns: which of the fly's other pursuit eye cells is it? With LC10b, c and d driven beside LC10a the newborn robot leaves a dot 10 to 19 deg nearer under a pull, and with LC10d
alone beside LC10a it does not (look_lc10). Here, the same look with:
a      the eye as it is          ab     LC10a and LC10b          ac     LC10a and LC10c (both classes)          abc    LC10a, b and c
Each added cell has the same kind of field as the LC10a cells, at its own place (given: the papers say these classes answer to the target, not with which field).
python -m experiments.lazo.look_lc10which FOLDER_OF_F03_LIVES [cords]"""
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
from .look_lc10 import Whole, extra

G, OUT = l02.G, Path("out/lazo/look_lc10which")
ARMS = dict(a=(), ab=("LC10b",), ac=("LC10c",), abc=("LC10b", "LC10c"))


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
    print("added: " + ", ".join(f"{a} {len(extra(c))}" for a, c in ARMS.items()), flush=True)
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
