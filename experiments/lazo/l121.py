"""L121: the same question as L120, asked to a body learned BELOW the brain. In Fable's F03 (PR 27) a cord born blank wires the fly's 1303 descending cells to the four motor units of two wheels, by twitching while it
sees a dot; then both wheels answer the other way, and it learns again. Nothing changes inside the brain. Here its seven lives are read as in L120: the cells of one side of a population fire alone, no body,
and the turn that the cord asks for is read, with the contacts it had after the normal body and after eight minutes of the inverted one. Nothing learns.
Toward: half of (asked when the left side fires minus asked when the right does), in units of what the LC10a ask for with the first cord.
python -m experiments.lazo.l121 FOLDER_OF_F03_LIVES SEEDS"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68
from .l120 import POPS
from .world import STEP

OUT, G = Path("out/lazo/l121"), l02.G
WAY, FULL = np.array([-1, 1, 1, -1]), 100.                       # F03: + the unit turns left; Hz at which a descending cell counts as fully active


def fired(b, cells, hz, dn, seconds=3., skip=.5):
    b.rest()
    n = np.zeros(len(dn))
    for i in range(round((seconds + skip) / STEP)):
        x = b.run(STEP * 1e3, cells, np.full(len(cells), float(hz)))[dn]
        n += x * (i >= round(skip / STEP))
    return n / seconds


def job(j):
    folder, seed = j
    f = G["fly"]
    with np.load(Path(folder) / f"repartida_quieto_eje_invertido_{seed}.npz") as z:
        dn, cords = z["dn"], [np.maximum(z["snaps"][k], 0) for k in (0, -1)]
    b, sign = G["net"][0].twin(3000 + seed), f.sign()[dn]
    r = [[fired(b, np.flatnonzero((f.type == t) & (f.side == s)), hz, dn) for s in ("left", "right")] for t, hz in POPS]
    return seed, np.array([[[WAY @ (w @ (x * sign / FULL)) for x in two] for two in r] for w in cords])


if __name__ == "__main__":
    t, folder, seeds = time.time(), sys.argv[1], [int(s) for s in sys.argv[2].split(",")]
    OUT.mkdir(parents=True, exist_ok=True)
    l68.ready()
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        R = dict(pool.imap_unordered(job, [(folder, s) for s in seeds]))
    R = np.array([R[s] for s in seeds])                          # life, cord, population, side that fires
    np.savez(OUT / "_".join(map(str, seeds)), asked=R, pops=[f"{a} {b}" for a, b in POPS])
    T = (R[..., 0] - R[..., 1]) / 2
    T = T / np.abs(T[:, :1, :1])
    print("asked toward the side that fires, in units of what the LC10a at 20 Hz ask for with the first cord; mean of the lives, and each life")
    for p, (name, hz) in enumerate(POPS):
        for b, cord in enumerate(("normal", "inverted")):
            print(f"{name:>6} {hz:>3} Hz {cord:<8} {T[:, b, p].mean():6.2f} | " + " ".join(f"{x:5.2f}" for x in T[:, b, p]) + (f" | turned around in {(np.sign(T[:, 1, p]) != np.sign(T[:, 0, p])).sum()}" if b else ""))
    print(round(time.time() - t), "s")
