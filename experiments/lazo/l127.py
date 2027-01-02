"""L127: does the rule spoil what already works? In L125 two brains followed the dot .96 or more of the time with a small pull, and after three minutes of learning they lost it. The life of L99 always began in a body that the newborn
could not handle. Here it begins in the one it can: the rover of L99 with its turns right, no pull, ten minutes, sent back to the centre every minute.
steady   the search never changes (L99)
uneasy   the formula of L44 turns the search down while the brain's own signal is good (L98, soft)
off      the search is lit but nothing learns
python -m experiments.lazo.l127 steady,uneasy,off SEEDS [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35, l65, l68, l98

OUT, G, PATHS = Path("out/lazo/l127"), l02.G, (1, 2, 3)


def life(job):
    arm, seed, seconds = job
    base = G["net"][0].twin(seed)
    p = l65.rule(base, 7300 + seed, 0. if arm == "off" else 300., "uneasy" if arm == "uneasy" else "turns")
    err, used, _, snaps = l35.ride(p.b, 500 + seed, seconds, 1, p, pivot=True)
    after = [[l65.clean(base, m, q, sign) for q in PATHS] for m in (np.ones_like(p.m), p.m) for sign in (1, -1)]
    np.savez(OUT / f"{arm}_{seed}", err=err, used=used, snaps=snaps, m=p.m, after=after)
    return arm, seed, (np.abs(err).reshape(-1, len(err) // 10) < 60).mean(1).round(2), np.mean(after, 1).round(2)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arms, seeds = time.time(), sys.argv[1].split(","), [int(s) for s in sys.argv[2].split(",")]
    seconds = float(sys.argv[3]) if len(sys.argv) > 3 else 600.
    OUT.mkdir(parents=True, exist_ok=True)
    l68.ready()
    l98.setup("soft")                                            # 8 mV; here each arm says whether it is steady
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, curve, (born, binv, now, ninv) in pool.imap_unordered(life, [(a, s, seconds) for a in arms for s in seeds], chunksize=1):
            print(f"{arm:<7} {seed} | by tenths {curve} | clean minute, right body: born {born:.2f} after {now:.2f}; inverted: born {binv:.2f} after {ninv:.2f}", flush=True)
    print(round(time.time() - t), "s")
