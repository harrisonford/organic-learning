"""does the rule still learn a new body in the rover of L99 when each steering cell credits only what it did not foresee (foresee.py)? The inverted body, no pull or the pull of a life, one short stage.
python -m experiments.lazo.look_rover ARM[,ARM] SEEDS [seconds] [pull]     ARM: as (L99), foresee (rate of L132), quick (its control)"""
import multiprocessing as mp
import os
import sys

import numpy as np

from . import l02, l35, l65, l68, l73, l98
from .foresee import foresees, quick

G = l02.G


def life(job):
    arm, seed = job
    l35.Rover, l73.Hurt.pull = l73.Hurt, PULL
    p = l65.rule(G["net"][0].twin(seed), 9300 + seed, 300., "turns")
    if arm == "foresee":
        foresees(p, .1)
    if arm == "quick":
        quick(p)
    err = l35.ride(p.b, 9300 + seed, SECONDS, -1, p, None, pivot=True)[0]
    e = np.abs(err)[:len(err) // 6 * 6].reshape(6, -1) < 60
    return arm, seed, e.mean(1).round(2), np.log(p.m).std(), 1 - p.f_sq[1] / max(p.f_sq[0], 1e-9) if arm == "foresee" else 0.


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    arms, seeds = sys.argv[1].split(","), [int(x) for x in sys.argv[2].split(",")]
    SECONDS, PULL = float(sys.argv[3]) if len(sys.argv) > 3 else 72., float(sys.argv[4]) if len(sys.argv) > 4 else 0.
    l68.ready()
    l98.setup("steady")
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed, front, sd, seen in pool.imap_unordered(life, [(a, s) for a in arms for s in seeds], chunksize=1):
            print(f"{arm:<8} {seed} pull {PULL:.0f} | in front by sixths {front} | sizes: sd of the log {sd:.3f} | foreseen {seen:.2f}", flush=True)
