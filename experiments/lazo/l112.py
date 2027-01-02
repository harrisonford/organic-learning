"""L112: teachers that are silent until the target is far. L103 heard the mean of every central cell that says "it is to one side" and taught the wrong way with a pull to the left: that
mean complains at 30 deg as much as at 90. Here, before birth, each brain keeps those that speak only from 60 deg on (look_far.py), as the two AOTU025 do, and every side is one voice: the
mean of its own, scaled so that the loudest place of the sweep is LOUD. Nobody names a cell. The rest is the life of L99, its control.
own: all those found, which include the AOTU025. without: the same with the two AOTU025 taken out.
python -m experiments.lazo.l112 own|without|exam|examwithout SEEDS [seconds per stage]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35, l65, l68, l73, l80, l98
from .look_far import far
from .look_teachers import sweep
from .teach import WEIGHT
from .world import Rover

G, LOUD = l02.G, 36.                                            # Hz: the mean of the two AOTU025 at their loudest place, 46 and 26 (look_far.py)


def found(b, rest, goal, leave=()):
    """left and right, and how much each side has to be scaled. Two sweeps choose, two others measure"""
    f, eye, body = G["fly"], l35.Eye(), Rover()
    hz = [sweep(b, rest, goal, eye, body) for _ in range(4)]
    both = far(hz[0]) & far(hz[1]) & (f.kind == "central") & ~np.isin(f.type, leave)
    both[:, eye.cells], both[:, getattr(b, "turns", [])] = False, False                        # neither the eye nor those that search
    return [(np.flatnonzero(c), LOUD / max((hz[2] + hz[3])[:, c].mean(1).max() / 2, 1.)) for c in both if c.any()]


def hear(p, sides):
    """the rule hears, for each side, the mean of its cells: with the two AOTU025 and no scale, the same as always"""
    (a, ga), (b, gb) = sides if len(sides) == 2 else (*sides, (sides[0][0], 0.))
    return p.listen(a, b, -WEIGHT / 2 * ga, WEIGHT / 2 * gb)


def life(job):
    arm, seed, *_ = job
    goal, b, rule = np.unique(np.concatenate([ix for k in G["read"].values() for ix, _ in k])), G["net"][0].twin(10300 + seed), l65.rule       # one process per life
    b.__class__ = l65.Lit
    b.light(10300 + seed)
    sides = found(b, l80.rest(goal), goal, ("AOTU025",) if arm == "without" else ())
    np.savez(l73.OUT / f"teachers_{seed}", left=sides[0][0], right=sides[-1][0], scale=[s for _, s in sides])
    l65.rule = lambda *a, **k: hear(rule(*a, **k), sides)
    return l73.life(("own", *job[1:]))


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, seconds = time.time(), sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 600
    l68.ready()
    l98.setup("steady")
    l73.OUT = Path("out/lazo/l112" + ("without" if arm.endswith("without") else "") + ("" if seconds == 600 else "_short"))
    l73.OUT.mkdir(parents=True, exist_ok=True)
    jobs = [("exam" if arm.startswith("exam") else arm, int(s), "six", seconds) for s in sys.argv[2].split(",")]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for _, seed, *r in pool.imap_unordered(l73.exam if arm.startswith("exam") else life, jobs, chunksize=1):
            with np.load(l73.OUT / f"teachers_{seed}.npz") as z:
                print(f"{arm} life {seed}" + (f"  exam without pull, first, second: born {r[0][0]}" if len(r) == 1 else f"  teachers {len(z['left'])} {len(z['right'])}, scaled by {z['scale'].round(1)}"))
            for k, name in enumerate(l73.STAGES):
                print(f"    {name:<10} " + (f"exam {r[0][k + 1]}" if len(r) == 1 else f"in front by fifths {r[0][k]}"), flush=True)
    print(round(time.time() - t), "s")
