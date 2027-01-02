"""A probe, nothing learns: the fly's arousal, as the fly does it. In a courting male the gain of the LC10a cells of the eye is raised by the arousal cells (P1), "enhancing their sensitivity to moving
targets", and that gain follows the intensity of the pursuit moment by moment (Hindmarsh Sten et al. 2021, doi 10.1038/s41586-021-03714-w). In the robot the LC10a cells are the ones the camera
drives (up to 100 Hz). Here that drive is multiplied by hand, 1.5, 2, 3 and 5 times, in the newborn brain, and the robot looks at a dot: 8 s from 40 deg to a side, with the cord's pull and without
it. Beside it, what look_gain found by multiplying what AOTU019 says (read from its saved looks, not run again).
python -m experiments.lazo.look_arousal FOLDER_OF_F03_LIVES [cords]"""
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

G, OUT = l02.G, Path("out/lazo/look_arousal")
GAINS = (1., 1.5, 2., 3., 5.)


class Aroused:
    """the robot's eye with the drive of its LC10a cells multiplied; what the rule would hear (near.seen) is untouched"""
    def __init__(self, eye, gain):
        self.eye, self.gain, self.cells, self.near, self.n = eye, gain, eye.cells, eye.near, len(G["lc"])

    def __call__(self, lum):
        hz = self.eye(lum)
        hz[:self.n] *= self.gain
        return hz


def probe(seed):
    rider, pull = l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # for its brain and its steering cells; it never learns here
    b, kept, most = p.b, {}, 0.
    for g in GAINS:
        out = []
        for k in (1, 0):
            for s in (1, -1):
                r = Robot(b, rider, p.goal, k * pull)
                r.eye = Aroused(r.eye, g)
                b.rest()
                out.append([r.step(s * START) for _ in range(steps(SECONDS))])
        kept[f"x{g:g}"] = np.reshape(out, (2, 2, -1))            # pull (the cord's, none) x side x step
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
    print("the cells whose drive is multiplied: " + ", ".join(f"{t} {n}" for t, n in zip(*np.unique(kinds[G["lc"]], return_counts=True))), flush=True)
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for seed, pull, kept in pool.imap_unordered(probe, seeds, chunksize=1):
            print(f"\ncord {seed} | pull {pull:+.0f} | left/right: held at deg (* = sd of 20 or more), share within {NEAR:.0f} deg | {round(time.time() - t0)} s")
            for k, word in enumerate(("pulled", "no pull")):
                row = []
                for name in kept:
                    t = kept[name][k][:, steps(2.):]
                    row.append(f"eye {name} {'/'.join(f'{np.median(x):+.0f}' + ('*' if x.std() >= 20 else '') for x in t)}, {'/'.join(f'{(np.abs(x) < NEAR).mean():.2f}' for x in t)}")
                print(f"  {word} | " + " | ".join(row), flush=True)
    print(round(time.time() - t0), "s")
