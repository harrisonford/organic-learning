"""L88: each steering cell finds its own resting current. The life of L80 (four bodies in a row, on the pivot) without its table of five currents, one per type, measured by hand.
Before birth, 40 s with nothing in sight and the see-saw lit, each of the ten regulates its own excitability until it fires at 30 Hz, from no current at all. It knows its own
spikes and nothing else. Then the current stays: in animals this takes hours or days and a life here is 40 minutes. What is given is one rate for all. L80 is its control.
python -m experiments.lazo.l88 own|lent|exam|examlent SEEDS [seconds per stage]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l65, l68, l73, l80
from .world import STEP

G, RATE, BEFORE, GROW, CALM = l02.G, 30., 40., .25, 4.        # Hz; s; mV per Hz and s at the start; s in which that halves, then a third and so on


def settle(seed):
    b, own, kept = G["net"][0].twin(8800 + seed), np.zeros(0), []
    ten = np.flatnonzero(np.isin(G["fly"].type, list(l80.AWAKE)))
    b.__class__, own = l65.Lit, np.zeros(len(ten))
    b.light(8800 + seed)
    for i in range(round(BEFORE / STEP)):
        n = b.run(STEP * 1e3, np.zeros(0, int), np.zeros(0), ten, own)
        own = np.maximum(0, own + (RATE - n[ten] / STEP) * STEP * GROW / (1 + i * STEP / CALM))
        kept.append(own)
    return np.mean(kept[-round(5 / STEP):], 0)


def life(job):
    l55.REST = settle(job[1])                                    # one process per life
    np.save(l73.OUT / f"rest_{job[0]}_{job[1]}", l55.REST)
    return l73.life(job)


def exam(job):
    l55.REST = np.load(l73.OUT / f"rest_{'lent' if job[0] == 'examlent' else 'own'}_{job[1]}.npy")
    return l73.exam(job)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, seconds = time.time(), sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 600
    l73.OUT = Path("out/lazo/l88" if seconds == 600 else "out/lazo/l88_short")
    l73.OUT.mkdir(parents=True, exist_ok=True)
    l68.ready()
    jobs = [(arm, int(s), "six", seconds) for s in sys.argv[2].split(",")]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, *r in pool.imap_unordered(exam if arm.startswith("exam") else life, jobs, chunksize=1):
            print(f"settled {arm} life {seed}" + (f"  exam without pull, first, second: born {r[0][0]}" if len(r) == 1 else ""))
            for k, name in enumerate(l73.STAGES):
                print(f"    {name:<10} " + (f"exam {r[0][k + 1]}" if len(r) == 1 else f"in front by fifths {r[0][k]}  attempts {r[1][k]}"), flush=True)
    print(round(time.time() - t), "s")
