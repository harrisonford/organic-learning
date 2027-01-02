"""A probe, nothing learns: the fly's own state cells, fired in the robot. When a female fly enters an aggressive state, cells that carry that state (aIPg; upstream of them, pC1d and pC1e) change
how the visual system answers fly-sized objects through circuit motifs read from the connectome (Schretter et al. 2025, doi 10.1038/s41586-024-08255-6). The map of this robot is a female's and has
those cells. By hand, raising what the fine pursuit road says makes up more than half of a pulling body (look_gain). Here nobody multiplies anything: the state cells are fired by the programme at
100 Hz, as a thing's cells are, and the robot looks at a dot: 8 s from 40 deg to a side, with the cord's pull and without it. In L149 pC1d and pC1e fired like this, with no pull, left the robot
leaning 19 to 38 deg to one side; aIPg was not tried, nor either of them against a pull.
none     nothing fired
aIPg     the aIPg cells (named in the map's hemibrain column)
pC1      pC1d and pC1e
both     the two groups
python -m experiments.lazo.look_aipg FOLDER_OF_F03_LIVES [cords]"""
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

G, OUT = l02.G, Path("out/lazo/look_aipg")
ARMS = ("none", "aIPg", "pC1", "both")


def groups():
    f = G["fly"]
    old = f.cells.hemibrain_type.fillna("").to_numpy(str)
    a, p = np.flatnonzero(np.char.startswith(old, "aIPg")), f.pick(["pC1d", "pC1e"])
    return dict(none=np.zeros(0, int), aIPg=a, pC1=p, both=np.concatenate([a, p]))


def probe(seed):
    rider, pull = l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # for its brain and its steering cells; it never learns here
    b, kept, who = p.b, {}, groups()
    for name in ARMS:
        out = []
        for k in (1, 0):
            for s in (1, -1):
                r = Robot(b, rider, p.goal, k * pull)
                b.rest()
                out.append([r.step(s * START, fire=who[name]) for _ in range(steps(SECONDS))])
        kept[name] = np.reshape(out, (2, 2, -1))                  # pull (the cord's, none) x side x step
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
    f, who = G["fly"], groups()
    old = f.cells.hemibrain_type.fillna("").to_numpy(str)
    print("fired: " + " | ".join(f"{k}: {len(v)} cells ({', '.join(f'{t} {n}' for t, n in zip(*np.unique(np.where(f.type[v] == '', old[v], f.type[v]), return_counts=True)))})" for k, v in who.items() if len(v)), flush=True)
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for seed, pull, kept in pool.imap_unordered(probe, seeds, chunksize=1):
            print(f"\ncord {seed} | pull {pull:+.0f} | left/right: held at deg (* = sd of 20 or more), share within {NEAR:.0f} deg | {round(time.time() - t0)} s")
            for k, word in enumerate(("pulled", "no pull")):
                row = []
                for name in ARMS:
                    t = kept[name][k][:, steps(2.):]
                    row.append(f"{name} {'/'.join(f'{np.median(x):+.0f}' + ('*' if x.std() >= 20 else '') for x in t)}, {'/'.join(f'{(np.abs(x) < NEAR).mean():.2f}' for x in t)}")
                print(f"  {word} | " + " | ".join(row), flush=True)
    print(round(time.time() - t0), "s")
