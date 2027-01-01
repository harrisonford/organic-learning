"""Do the descending cells of the left answer more to what is on the left than those of the right to what is on the right, before anything is learned? Asked by Fable, who finds it
in the cells that fire after a jerk, in seven lives of a brain that never learns (DNa02, DNae002, DNa15 1.4 times, DNa04 1.9). Here: brain as born, body held, no search, the target
swinging 10 deg around a place, and the same place mirrored. With no current on any cell, and with that of driving (l80.AWAKE). The world is the same seen in a mirror (look_mirror).
look.sh -m experiments.lazo.look_born_sides [noises]"""
import multiprocessing as mp
import os
import sys

import numpy as np

from . import l02, l80
from .world import STEP, Motion, Rover

AT, TYPES = (30, 60, 90), ("DNa02", "DNae002", "DNa15", "DNa04", "DNa01", "DNg13", "DNb05", "DNb06", "AOTU025")
G = l02.G


def place(job):
    awake, az, seed = job
    f, lc = G["fly"], G["lc"]
    b, body, eye, N = G["net"][0].twin(seed), Rover(), Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), 0.
    c = np.flatnonzero(np.isin(f.type, list(l80.AWAKE)))
    mv = np.array([l80.AWAKE[t] for t in f.type[c]], "f4") * awake
    for i in range(200):
        body.place(az + 10 * np.sin(2 * np.pi * i * STEP / .8), .55)
        body.mj.mj_forward(body.model, body.d)
        n = b.run(STEP * 1e3, lc, eye(body.look()) * 100., c, mv)
        if i >= 40:
            N = N + n
    return awake, az, N / (160 * STEP)


if __name__ == "__main__":
    l02.ready([0])
    f, noises = G["fly"], int(sys.argv[1]) if len(sys.argv) > 1 else 3
    side = {s: {t: np.flatnonzero((f.type == t) & (f.side == s)) for t in np.unique(f.type) if t.startswith("DN") or t in TYPES} for s in ("left", "right")}
    got = {}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 4))) as pool:
        for awake, az, r in pool.imap_unordered(place, [(w, s * a, 780 + k) for w in (0, 1) for a in AT for s in (-1, 1) for k in range(noises)], chunksize=1):
            got.setdefault((awake, az), []).append(r)
    for w in (0, 1):
        print("with the current of driving" if w else "with no current", "- Hz of the left cells with the target on the left : of the right cells with it on the right, at", AT, flush=True)
        L, R = ({t: np.array([np.mean([r[c].mean() for r in got[w, sg * a]]) for a in AT]) for t, c in side[s].items() if len(c)} for s, sg in (("left", 1), ("right", -1)))
        for t in TYPES:
            print(f"  {t:<8} {' '.join(f'{a:5.1f}:{b:<5.1f}' for a, b in zip(L[t], R[t]))}  mean {L[t].mean():.1f}:{R[t].mean():.1f}")
        both = [t for t in L if t in R and t.startswith("DN") and max(L[t].mean(), R[t].mean()) >= 1]
        print(f"  of {len(both)} descending types that fire at 1 Hz or more, the left is ahead in {sum(L[t].mean() > R[t].mean() for t in both)}; all together {sum(L[t].mean() for t in both):.0f}:{sum(R[t].mean() for t in both):.0f} Hz")
