"""A probe, nothing learns: do the fly's two pursuit roads do in the robot what they do in the fly? In the fly (Collie et al. 2025, doi 10.1101/2025.04.23.650240) AOTU025 steers a seen object coarsely
toward the front and AOTU019 steers it precisely to the midline; the map has both between the robot's eye and its steering cells (look_pursuit.py). Here each is silenced in the newborn brain (everything
the cell says is set to zero) and the robot looks at a dot:
whole    the map as it is          fine    AOTU019 silenced          coarse    AOTU025 silenced          both    the two silenced          again    the map as it is, a second time: the noise of this probe
The dot starts 40 or 100 deg to a side and stays 8 s; with no pull and with the cord's pull. Per look: where the dot is held (median of the last 6 s) and how still (sd), the share of that time with it
within 20 deg, and how long it took to bring it there (s; - = never).
python -m experiments.lazo.look_roads FOLDER_OF_F03_LIVES [cords]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129, l132
from .l136 import steps
from .l138 import NEAR, SECONDS
from .l142 import PULL, Robot
from .world import STEP

G, OUT = l02.G, Path("out/lazo/look_roads")
CUTS, STARTS = dict(whole=(), fine=("AOTU019",), coarse=("AOTU025",), both=("AOTU019", "AOTU025"), again=()), (40., 100.)


def probe(seed):
    rider, pull = l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # for its brain and its steering cells; it never learns here
    b, kinds, kept = p.b, G["fly"].type.astype(str), {}
    for name, types in CUTS.items():
        cells = np.flatnonzero(np.isin(kinds, types))
        old = [(slice(b.ptr[c], b.ptr[c + 1]), b.w[b.ptr[c]:b.ptr[c + 1]].copy()) for c in cells]
        for i, _ in old:
            b.w[i] = 0
        out = []
        for k in (0, 1):
            for start in STARTS:
                for s in (1, -1):
                    r = Robot(b, rider, p.goal, k * pull)
                    b.rest()
                    out.append([r.step(s * start) for _ in range(steps(SECONDS))])
        kept[name] = np.reshape(out, (2, len(STARTS), 2, -1))     # pull (none, the cord's) x start x side x step
        for i, w in old:
            b.w[i] = w
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{seed}.npz", pull=pull, **kept)
    return seed, pull, kept


def read(x):
    """one look -> held at, sd, share within NEAR, s to get there"""
    t, near = x[steps(2.):], np.abs(x) < NEAR
    return float(np.median(t)), float(t.std()), float((np.abs(t) < NEAR).mean()), (float(np.argmax(near) * STEP) if near.any() else np.nan)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    seeds = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "21,22,23").split(",")]
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for seed, pull, kept in pool.imap_unordered(probe, seeds, chunksize=1):
            print(f"\ncord {seed} | pull {pull:+.0f} | left/right: held at deg (* = sd of 20 or more), share within {NEAR:.0f} deg, s to get there | {round(time.time() - t0)} s")
            for k, word in enumerate(("no pull", "pulled")):
                for j, start in enumerate(STARTS):
                    row = []
                    for name in CUTS:
                        a = [read(kept[name][k, j, q]) for q in (0, 1)]
                        row.append(f"{name} {'/'.join(f'{v[0]:+.0f}' + ('*' if v[1] >= 20 else '') for v in a)}, {'/'.join(f'{v[2]:.2f}' for v in a)}, {'/'.join('-' if v[3] != v[3] else f'{v[3]:.1f}' for v in a)}")
                    print(f"  {word}, from {start:.0f} deg | " + " | ".join(row), flush=True)
    print(round(time.time() - t0), "s")
