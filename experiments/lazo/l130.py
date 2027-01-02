"""L130: a life in which nobody names a cell, in a body that also changes. The cord learned asleep which way this body turns (Fable's F03, both wheels the other way). Awake, the brain's rule works on the output cells that feel
its own see-saw (L129: the map gives them), each with the current it found before birth (L88), takes credit only for what it did not foresee (L132), and its teachers are the cells that each brain found by itself (L112). Then the world changes: no pull, a pull to one side, the same
pull to the other side, none again; ten minutes each. Exam after every stage, nothing learns: following with no pull and with each of the two.
What is given: that the see-saw is those six cells, FELT, one rate of rest, the two speeds of learning (L131, L132), when a cell counts as a teacher (L112), and that the teachers' voice means "bad".
python -m experiments.lazo.l130 FOLDER_OF_F03_LIVES PULL SEEDS [seconds per stage]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l65, l68, l88, l98, l112, l123, l129, l131, l132
from .foresee import foresees
from .learn import Plastic
from .world import STEP

OUT, G, PATHS, LONG = Path("out/lazo/l130"), l02.G, (701, 702, 703), 20


def exam(rider, m, pulls):
    b = G["net"][0].twin(77)
    p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
    if m is not None:
        p.put(m)
    out = []
    for x in pulls:
        for q in PATHS:
            b.rest()
            out.append(float((np.abs(rider.ride(b, l02.path(q, LONG, 75.), x, p.goal, l55.REST)[1][50:]) < 60).mean()))
    return np.array(out).reshape(len(pulls), -1).mean(1)


def life(job):
    size, seed, seconds = job
    first, rider = size if seed % 2 else -size, l123.Rider(seed, True)
    goal = l129.awake(seed, l88.RATE)
    b = G["net"][0].twin(10300 + seed)
    b.__class__ = l65.Lit
    b.light(10300 + seed)
    sides = l112.found(b, l55.REST, goal)
    p = l112.hear(foresees(l131.rule("slow", 2000 + seed), l132.RATE), sides)
    stages, pulls = (0., first, -first, 0.), (0., first, -first)
    exams, errs = [exam(rider, None, pulls)], []
    for k, x in enumerate(stages):
        p.b.rest()
        errs.append(rider.ride(p.b, l02.path(14300 + seed + 100 * k, seconds), x, p.goal, p.own, p)[1])
        exams.append(exam(rider, p.m, pulls))
        np.savez(OUT / f"{seed}", err=np.array(errs), m=p.m, goal=p.goal, rest=l55.REST, pulls=stages, exams=np.array(exams), left=sides[0][0], right=sides[-1][0], scale=[s for _, s in sides])
    return seed, first, [len(c) for c, _ in sides], np.array(errs), np.array(exams)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, G["folder"], size = time.time(), sys.argv[1], float(sys.argv[2])
    seconds = float(sys.argv[4]) if len(sys.argv) > 4 else 600.
    OUT, LONG = (OUT, LONG) if seconds == 600 else (Path("out/tmp/l130"), 2)
    OUT.mkdir(parents=True, exist_ok=True)
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for seed, first, n, errs, exams in pool.imap_unordered(life, [(size, int(s), seconds) for s in sys.argv[3].split(",")], chunksize=1):
            print(f"life {seed}, pulls 0 {first:.0f} {-first:.0f} 0, teachers {n}\n    exam at birth: none {exams[0][0]:.2f}, first {exams[0][1]:.2f}, second {exams[0][2]:.2f}")
            for k, name in enumerate(("no pull", "first", "second", "none again")):
                print(f"    {name:<10} in front by fifths {(np.abs(errs[k]).reshape(5, -1) < 60).mean(1).round(2)} | exam: none {exams[k + 1][0]:.2f}, first {exams[k + 1][1]:.2f}, second {exams[k + 1][2]:.2f}", flush=True)
    print(round(time.time() - t), "s")
