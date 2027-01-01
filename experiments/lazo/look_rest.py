"""How much do the steering cells fire for each value of their resting current, with the see-saw dark and lit? To set that current by what was measured in flies and not by
the score. Brain as born, no body, nothing seen. four: only CB0757 is lit (L81). cut: lit, without the inhibition between the two sides of the see-saw (L83).
look.sh -m experiments.lazo.look_rest mV,mV [seconds] [four|cut]"""
import multiprocessing as mp
import os
import sys
import time

import numpy as np

from . import l02, l55, l65, l68, l78
from .world import STEP

G, WHO = l02.G, ("DNa01", "DNa02", "DNb05", "DNb06", "DNg13")


def go(job):
    rest, lit, seconds = job
    b, f = G["net"][0].twin(77), G["fly"]
    ten = np.flatnonzero(np.isin(f.type, WHO))
    if lit:
        b.__class__ = l65.Lit
        b.light(7, sys.argv[3:] == ["cut"])
    N = np.array([b.run(STEP * 1e3, np.zeros(0, int), np.zeros(0), ten, np.full(len(ten), rest)) / STEP for _ in range(int(seconds / STEP))])[50:]
    X, see = N[:, ten], np.flatnonzero(np.isin(f.type, l55.TURNS))
    sides = [np.convolve(N[:, see[f.side[see] == s]].mean(1), np.ones(10) / 10, "valid") for s in ("left", "right")]
    slow = np.apply_along_axis(lambda x: np.convolve(x, np.ones(10) / 10, "valid"), 0, X)
    return job, {t: (X[:, f.type[ten] == t].mean(), np.percentile(slow[:, f.type[ten] == t], 95)) for t in WHO}, (np.mean(sides), np.corrcoef(*sides)[0, 1] if lit else 0.)


if __name__ == "__main__":
    t = time.time()
    (l78 if sys.argv[3:] == ["four"] else l68).ready()
    J = [(float(v), lit, float(sys.argv[2]) if len(sys.argv) > 2 else 12) for v in sys.argv[1].split(",") for lit in ((1,) if sys.argv[3:] == ["cut"] else (0, 1))]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 5)), maxtasksperchild=2) as q:
        for (rest, lit, _), r, (hz, c) in q.imap(go, J, chunksize=1):
            print(f"{rest:4.1f} mV, see-saw {'lit ' if lit else 'dark'}: " + "  ".join(f"{k} {a:.0f} Hz (top {b:.0f})" for k, (a, b) in r.items()) + f"  see-saw {hz:.0f} Hz, left with right {c:+.2f}", flush=True)
    print(round(time.time() - t), "s")
