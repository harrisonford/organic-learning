"""A probe, nothing learns: what does the fly's knob cost in a body that answers late? A stronger loop in a body with a delay can overshoot and swing. In the fly the fine pursuit road answers in
about 40 ms, the authors' model gives steering a delay of 200 ms, and they say the road's preference for an object that moves away is what avoids overshooting (Collie et al. 2025,
doi 10.1101/2025.04.23.650240). Here the wheels get every order of the brain 0, 0.1 or 0.3 s after it was given (as in L64, on the body of these robots), with the map as it is and with everything
AOTU019 says times 3. The newborn robot looks at a dot: 8 s from 40 deg to a side, with the cord's pull and without it.
python -m experiments.lazo.look_late FOLDER_OF_F03_LIVES [cords]"""
import multiprocessing as mp
import os
import sys
import time
from collections import deque
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129, l132
from .l136 import steps
from .l138 import NEAR, SECONDS, START
from .l142 import PULL, Robot
from .world import STEP

G, OUT = l02.G, Path("out/lazo/look_late")
LAGS, GAINS = (0., .1, .3), (1., 3.)


class Late(l123.Pulled):
    """the body of these robots; its wheels get each order `lag` seconds after it was given. With no lag, the same body"""
    lag = 0.

    def act(self, units):
        if not hasattr(self, "due"):
            self.due = deque([np.zeros(len(units))] * round(self.lag / STEP))
        self.due.append(np.asarray(units, float))
        return super().act(self.due.popleft())


def probe(seed):
    rider, pull = l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # for its brain and its steering cells; it never learns here
    b, kinds, kept = p.b, G["fly"].type.astype(str), {}
    rows = np.concatenate([np.arange(b.ptr[c], b.ptr[c + 1]) for c in np.flatnonzero(kinds == "AOTU019")])
    old = b.w[rows].copy()
    for lag in LAGS:
        for gain in GAINS:
            b.w[rows] = old * gain
            out = []
            for k in (1, 0):
                for s in (1, -1):
                    r = Robot(b, rider, p.goal, k * pull)
                    r.body.__class__, r.body.lag = Late, lag
                    b.rest()
                    out.append([r.step(s * START) for _ in range(steps(SECONDS))])
            kept[f"{lag:g} s x{gain:g}"] = np.reshape(out, (2, 2, -1))      # pull (the cord's, none) x side x step
    b.w[rows] = old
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
            print(f"\ncord {seed} | pull {pull:+.0f} | left/right: held at deg (* = sd of 20 or more), share within {NEAR:.0f} deg, sd | {round(time.time() - t0)} s")
            for k, word in enumerate(("pulled", "no pull")):
                row = []
                for name in kept:
                    t = kept[name][k][:, steps(2.):]
                    row.append(f"{name} {'/'.join(f'{np.median(x):+.0f}' + ('*' if x.std() >= 20 else '') for x in t)}, {'/'.join(f'{(np.abs(x) < NEAR).mean():.2f}' for x in t)}, {'/'.join(f'{x.std():.0f}' for x in t)}")
                print(f"  {word} | " + " | ".join(row), flush=True)
    print(round(time.time() - t0), "s")
