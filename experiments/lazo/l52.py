"""L52: does it calm down when its attempts reach every steering cell? L44 learned the inverted body in 7 of 7 lives and never calmed: its attempts, from
CB0500 alone, taught it to hold the target and not to bring it back, and kept knocking it off the front. Here the attempts start in CB0500 and DNae005 (L48)
and are as big as the target slips away over the last 15 s (L44). Lives of 30 minutes on the pivot, born without attempts.
calm: inverted body. normal: normal body. Exams as L44 on new paths, and how long it takes to bring the target back from behind.
python -m experiments.lazo.l52 calm|normal SEEDS [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35
from .l44 import Uneasy, exam
from .l48 import Sources, back, ready
from .teach import SLIP, WEIGHT

OUT, PATHS, KEPT, BEHIND = Path("out/lazo/l52"), (205, 206, 207), 208, ((209, 1), (210, -1))
G = l02.G


class Settles(Uneasy, Sources):
    """size of the attempts from L44, sources and credit from L48"""


def life(job):
    arm, seed, seconds = job
    base, sign = G["net"][0].twin(seed), 1 if arm == "normal" else -1
    p = Settles(base.twin(seed), G["read"], G["lc"], 300., seed).listen(np.arange(1), np.flatnonzero(np.isin(G["fly"].type, SLIP)), 0., WEIGHT)
    p.sizes = []
    err, used, where, snaps = l35.ride(p.b, 500 + seed, seconds, sign, p, pivot=True)
    full, a = seconds >= 60, np.array(p.sizes, "f4")
    after = [l35.clean(base, p.m, s, sign) for s in PATHS] if full else []
    kept = [exam(base, m, KEPT, sign) for m in snaps[4::4]]
    behind = [back(base, p.m, s, d, sign) for s, d in BEHIND] if full else []
    np.savez(OUT / f"{arm}_{seed}", err=err, used=used, where=where, snaps=snaps, m=p.m, after=after, kept=kept, behind=behind, sizes=a)
    part = lambda x: [round(float(y.mean()), 2) for y in np.array_split(x, 15)]
    return arm, seed, dict(clean=after, kept=kept, behind=behind, living=part(np.abs(err) < 60), attempts=part(a)), round(float(np.abs(p.m[p.still] - 1).max()), 6)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, seconds = time.time(), sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 1800
    OUT.mkdir(parents=True, exist_ok=True)
    ready("two")
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, r, carrier in pool.imap_unordered(life, [(arm, int(s), seconds) for s in sys.argv[2].split(",")], chunksize=1):
            print(arm, seed, "  ".join(f"{k} {np.mean(v) if len(v) else 0:.2f} {v}" for k, v in r.items()), "| carriers", carrier, flush=True)
    print(round(time.time() - t), "s")
