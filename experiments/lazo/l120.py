"""L120: a brain learned the inverted body by following a dot. Did the senses it never used there learn it too? No body: the cells of one side of a population fire alone at a set rate (the bench of Fable's F13),
and the turn that the ten steering cells ask for is read. Toward: half of (asked when the left side fires minus asked when the right does), so what this brain asks whoever fires drops out.
Brains: born, and with the synapses that the lives of L112 had after the inverted body (ten minutes) and at the end (forty). Nothing learns here.
An inverted body turns against what is asked. Following a dot there needs toward < 0; getting away from what grows needs toward > 0.
python -m experiments.lazo.l120 SEEDS [l112|l99] [exam]       exam: the steering cells rest with the currents those lives had (L80), and not with 9 mV each"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35, l55, l68, l98
from .learn import Plastic
from .world import STEP

OUT, G = Path("out/lazo/l120"), l02.G
POPS = (("LC10a", 20), ("LC10a", 40), ("LPLC2", 100), ("LC6", 100), ("LC4", 100), ("LC16", 100), ("LPLC1", 100), ("PFL3", 40))


def asked(q, cells, hz, seconds=3., skip=.5):
    """deg/s to the left"""
    q.b.rest()
    out = []
    for i in range(round((seconds + skip) / STEP)):
        n = q.b.run(STEP * 1e3, cells, np.full(len(cells), float(hz)), q.goal, l55.REST) / STEP
        out.append(l35.GAIN * sum(k * sum(s * n[ix].mean() for ix, s in G["read"][e]) for e, k in (("left", 1), ("right", -1))))
    return float(np.mean(out[round(skip / STEP):]))


def job(j):
    seed, life = j
    f = G["fly"]
    with np.load(f"out/lazo/{life}/six_own_{seed}.npz") as z:
        M = [np.ones_like(z["m"][0]), z["m"][0], z["m"][3]]
    q, res = Plastic(G["net"][0].twin(12000 + seed), G["read"], G["lc"], 0., 1, learn=False), []
    for m in M:
        q.put(m)
        res.append([[asked(q, np.flatnonzero((f.type == t) & (f.side == s)), hz) for s in ("left", "right")] for t, hz in POPS])
    return seed, np.array(res)


if __name__ == "__main__":
    t, seeds, life = time.time(), [int(s) for s in sys.argv[1].split(",")], sys.argv[2] if len(sys.argv) > 2 else "l112"
    OUT.mkdir(parents=True, exist_ok=True)
    l68.ready()
    if exam := "exam" in sys.argv[3:]:
        l98.setup("steady")
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        R = dict(pool.imap_unordered(job, [(s, life) for s in seeds]))
    R = np.array([R[s] for s in seeds])                          # life, brain, population, side that fires
    np.savez(OUT / f"{life}{'_exam' * exam}_{'_'.join(map(str, seeds))}", asked=R, pops=[f"{a} {b}" for a, b in POPS])
    T = (R[..., 0] - R[..., 1]) / 2
    print("deg/s asked toward the side that fires; mean of the lives, and each life")
    for p, (name, hz) in enumerate(POPS):
        for b, brain in enumerate(("born", "inverted", "end")):
            print(f"{name:>6} {hz:>3} Hz {brain:<8} {T[:, b, p].mean():6.0f} | " + " ".join(f"{x:5.0f}" for x in T[:, b, p]) + (f" | same sign as born in {(np.sign(T[:, b, p]) == np.sign(T[:, 0, p])).sum()}" if b else ""))
    print(round(time.time() - t), "s")
