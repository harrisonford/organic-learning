"""L70: born in the inverted body and learning it while it drives, with nothing written by the program about where to turn. The cells that take turns (L65) are at
once its search and its attempts, the steering cells have the resting activity of walking (L55; Yang 2024), the rule hears the two AOTU025. 20 encounters of 45 s,
those of L63, where the attempts were still written by the program.
own: hears its own cells. lent: the same life with the signal of another of the seven. born: only the exams.
Exam, nothing learns: six new encounters with the turning cells dark and the same six with them lit, and the clean minute with the resting activity.
six: as in L68, without LAL125/LAL108; ten: as in L65.
python -m experiments.lazo.l70 own|lent|born SEEDS [encounters] [six|ten]"""
import gc
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l61, l65, l68
from .l37 import Burst
from .learn import SIZE, Plastic

OUT, PATHS = Path("out/lazo/l70"), (256, 257, 258)
G = l02.G


def chase(base, m, seed, lit):
    """six new encounters; a brain at a time"""
    out = []
    for k in range(1000, 1006):
        if lit:
            q = l65.rule(base, 10000 * seed + k, 0., "turns", m)
            q.step = lambda n, consequence=None: None           # the cells take turns, nothing learns
            t = l61.meet(q.b, q, seed, k)
        else:
            q = Plastic(base.twin(10000 * seed + k), G["read"], G["lc"], 0., 1, learn=False)
            q.put(m)
            t = l61.meet(q.b, l65.Rest(q), seed, k)
        out.append(round(float((t[len(t) // 2:, 1] < .3).mean()), 2))
        q = None
    return out


def life(job):
    arm, seed, bouts = job
    base, heard, logs, snaps, m = G["net"][0].twin(seed), [], [], [], None
    if arm != "born":
        p = l65.rule(base, 7000 + seed, 300., "turns")
        if arm == "lent":
            with np.load(OUT / f"own_{seed % 7 + 41}.npz") as z:
                lent = z["used"]

        def step(n, consequence=None):
            if arm == "lent":
                Burst.step(p, n, lent[len(heard)])
                p.sizes.append(p.size() / SIZE)
            else:
                l65.Turns.step(p, n, consequence)
            heard.append(p.slip)
        p.step = step
        for k in range(bouts):
            snaps.append(p.m.copy())
            logs.append(l61.meet(p.b, p, 6300 + seed, k))       # the encounters of L63
        m = p.m.copy()
        del p, step
        gc.collect()
    log, full = np.array(logs), bouts > 1
    r = dict(dark=chase(base, m, seed, False), lit=chase(base, m, seed, True), clean=[l65.clean(base, m, s) for s in PATHS]) if full else {}
    np.savez(OUT / f"{arm}_{seed}", log=log, used=np.array(heard, "f4"), m=np.zeros(0) if m is None else m, snaps=np.array(snaps, "f4"), **r)
    if len(log):
        r.update(front=(np.abs(log[..., 0]) < 60).mean(1).round(2).tolist(), near=(log[..., 1] < .3).mean(1).round(2).tolist())
    return arm, seed, r


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, bouts, who = time.time(), sys.argv[1], int(sys.argv[3]) if len(sys.argv) > 3 else 20, sys.argv[4] if len(sys.argv) > 4 else "six"
    (l68 if who == "six" else l65).ready()
    if who == "six":
        OUT = OUT.with_name("l70_six")                          # never over the lives of the ten
    OUT.mkdir(parents=True, exist_ok=True)
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, r in pool.imap_unordered(life, [(arm, int(s), bouts) for s in sys.argv[2].split(",")], chunksize=1):
            print(arm, seed, "  ".join(f"{k} {np.mean(v) if len(v) else 0:.2f} {v}" for k, v in r.items()), flush=True)
    print(round(time.time() - t), "s")
