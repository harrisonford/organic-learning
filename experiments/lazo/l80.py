"""L80: the life of L73 with the steering cells as awake as L55 wanted them. There they got 9 mV so that they fire at some 30 Hz, as the steering cells of a walking fly have a
resting activity. That was measured with the see-saw dark; once lit, it inhibits them on both sides and they fall to 1 to 9 Hz. Here each type gets the current that gives it
those 30 Hz back with the see-saw lit (look_rest, brain as born, nothing seen), the same on the left and on the right, all life long and in the exams. Chosen by the rate, not by a score.
All the rest is L73, which is its control. python -m experiments.lazo.l80 own|lent|exam|examlent SEEDS [seconds per stage]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l68, l73

AWAKE = dict(DNa01=13.6, DNa02=18.4, DNg13=12.4, DNb05=9., DNb06=9.)    # mV


def rest(goal):
    return np.array([AWAKE[t] for t in l02.G["fly"].type[goal]])


def setup():
    """before the fork, and after l68.ready: every process of this run has these steering cells, and nothing of L73 is written over"""
    R = l02.G["read"]
    l55.REST, l73.OUT = rest(np.unique(np.concatenate([ix for k in R for ix, _ in R[k]]))), Path("out/lazo/l80")
    l73.OUT.mkdir(parents=True, exist_ok=True)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, seconds = time.time(), sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 600
    l68.ready()
    setup()
    jobs = [(arm, int(s), "six", seconds) for s in sys.argv[2].split(",")]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, *r in pool.imap_unordered(l73.exam if arm.startswith("exam") else l73.life, jobs, chunksize=1):
            print(f"awake {arm} life {seed}" + (f"  exam without pull, first, second: born {r[0][0]}" if len(r) == 1 else ""))
            for k, name in enumerate(l73.STAGES):
                print(f"    {name:<10} " + (f"exam {r[0][k + 1]}" if len(r) == 1 else f"in front by fifths {r[0][k]}  attempts {r[1][k]}"), flush=True)
    print(round(time.time() - t), "s")
