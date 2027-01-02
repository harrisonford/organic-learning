"""A probe, nothing learns: what does the gain of the fly's pursuit roads do to a body that pulls? In the fly the fine road (AOTU019) is the one whose gain changes: more when the fly is aroused, when it
runs faster, when the object moves away (Collie et al. 2025, doi 10.1101/2025.04.23.650240). Here everything that one road says is made stronger by hand in the newborn brain, and the robot looks at a dot:
x1       the map as it is
fine     what AOTU019 says, times 1.5, 2, 3 and 5
coarse   what AOTU025 says, times 2 and 5
The dot starts 40 deg to a side and stays 8 s; with the cord's pull and without it. Per look: where the dot is held (median of the last 6 s), how still (sd), the share of that time within 20 deg.
python -m experiments.lazo.look_gain FOLDER_OF_F03_LIVES [cords]"""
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

G, OUT = l02.G, Path("out/lazo/look_gain")
ARMS = [("x1", (), 1.)] + [(f"fine x{k:g}", ("AOTU019",), k) for k in (1.5, 2., 3., 5.)] + [(f"coarse x{k:g}", ("AOTU025",), k) for k in (2., 5.)]


def probe(seed):
    rider, pull = l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # for its brain and its steering cells; it never learns here
    b, kinds, kept = p.b, G["fly"].type.astype(str), {}
    for name, types, gain in ARMS:
        cells = np.flatnonzero(np.isin(kinds, types))
        old = [(slice(b.ptr[c], b.ptr[c + 1]), b.w[b.ptr[c]:b.ptr[c + 1]].copy()) for c in cells]
        for i, w in old:
            b.w[i] = w * gain
        out = []
        for k in (1, 0):
            for s in (1, -1):
                r = Robot(b, rider, p.goal, k * pull)
                b.rest()
                out.append([r.step(s * START) for _ in range(steps(SECONDS))])
        kept[name] = np.reshape(out, (2, 2, -1))                  # pull (the cord's, none) x side x step
        for i, w in old:
            b.w[i] = w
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
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for seed, pull, kept in pool.imap_unordered(probe, seeds, chunksize=1):
            print(f"\ncord {seed} | pull {pull:+.0f} | left/right: held at deg (* = sd of 20 or more), share within {NEAR:.0f} deg | {round(time.time() - t0)} s")
            for k, word in enumerate(("pulled", "no pull")):
                row = []
                for name, _, _ in ARMS:
                    t = kept[name][k][:, steps(2.):]
                    row.append(f"{name} {'/'.join(f'{np.median(x):+.0f}' + ('*' if x.std() >= 20 else '') for x in t)}, {'/'.join(f'{(np.abs(x) < NEAR).mean():.2f}' for x in t)}")
                print(f"  {word} | " + " | ".join(row), flush=True)
    print(round(time.time() - t0), "s")
