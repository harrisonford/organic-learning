"""L12: other bodies. First which of them break the brain as born, then whether the same rule learns them. Nothing is tuned per body."""
import json
import multiprocessing as mp
import os
import sys
import time
from collections import deque
from pathlib import Path

import numpy as np

from . import l02, l05
from .hold import hold
from .world import Rover

OUT = Path("out/lazo/l12")
KINDS = ("whole", "weak", "lame", "pulled", "late", "inverted")


class Body(Rover):
    """weak: both wheels at a third. lame: the left wheel at a third. pulled: turns left by itself at 60 deg/s.
    late: the command reaches the wheels 0.2 s later. inverted: the turn is the opposite, as in L05"""
    kind = "whole"

    def __init__(self):
        super().__init__()
        self.queue = deque([0.] * 10)

    def drive(self, speed, turn):
        if self.kind == "late":
            self.queue.append(turn)
            turn = self.queue.popleft()
        turn = -turn if self.kind == "inverted" else turn + 60. * (self.kind == "pulled")
        t = np.radians(turn) * .164 / 2
        v = np.array([speed - t, speed + t]) * dict(weak=(1 / 3, 1 / 3), lame=(1 / 3, 1.)).get(self.kind, (1., 1.))
        self.d.ctrl[:] = np.clip(v / .05, -14, 14)
        self.mj.mj_step(self.model, self.d, nstep=10)


def wear(kind):
    Body.kind = kind
    l05.Rover = Body


def born(job):
    kind, seed, file = job
    wear(kind)
    return kind, seed, bool(file), hold(((file, 0), 1, seed))[1:3]


def life(job):
    wear(job.pop("kind"))
    return l05.life(job)


def main(what, kinds, seeds):
    t = time.time()
    OUT.mkdir(parents=True, exist_ok=True)
    l02.ready([0])
    if what == "learn":                                         # 15 minutes each, the rule of L05 and L06 as it is
        l05.OUT = OUT
        jobs = [dict(kind=k, arm=k, seed=s, sign=1, seconds=900) for k in kinds for s in seeds]
        with mp.get_context("fork").Pool(7, maxtasksperchild=1) as pool:
            for j in pool.imap_unordered(life, jobs, chunksize=1):
                l05.show([j])
    else:                                                       # a clean minute: as born, or with what a life in that body left
        jobs = [(k, s, None) for k in kinds for s in seeds]
        if what == "after":
            jobs += [(k, s, str(f)) for k in kinds for f in sorted(OUT.glob(f"{k}_0_*.npz")) for s in seeds]
        with mp.get_context("fork").Pool(7) as pool:
            rows = pool.map(born, jobs, chunksize=1)
        (OUT / f"{what}.json").write_text(json.dumps(rows))
        for k in kinds:
            for learnt in sorted({r[2] for r in rows}):
                v = [r[3] for r in rows if r[0] == k and r[2] == learnt]
                print(f"{k:9s} {'learned' if learnt else 'as born'} at front {np.round([a for a, _ in v], 2)} mean {np.mean([a for a, _ in v]):.2f}  median error {np.round([b for _, b in v])}")
    print(round(time.time() - t), "s")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    main(sys.argv[1], sys.argv[2].split(",") if sys.argv[2] != "all" else KINDS, [int(a) for a in sys.argv[3].split(",")])
