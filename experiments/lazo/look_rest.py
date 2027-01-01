"""How much do the steering cells fire for each value of their resting current, with the see-saw dark and lit? To set that current by what was measured in flies and not by
the score. Brain as born, no body, nothing seen. four: only CB0757 is lit (L81).
look.sh -m experiments.lazo.look_rest mV,mV [seconds] [four]"""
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
        b.light(7)
    X = np.array([b.run(STEP * 1e3, np.zeros(0, int), np.zeros(0), ten, np.full(len(ten), rest))[ten] / STEP for _ in range(int(seconds / STEP))])[50:]
    slow = np.apply_along_axis(lambda x: np.convolve(x, np.ones(10) / 10, "valid"), 0, X)
    return job, {t: (X[:, f.type[ten] == t].mean(), np.percentile(slow[:, f.type[ten] == t], 95)) for t in WHO}


if __name__ == "__main__":
    t = time.time()
    (l78 if sys.argv[3:] == ["four"] else l68).ready()
    J = [(float(v), lit, float(sys.argv[2]) if len(sys.argv) > 2 else 12) for v in sys.argv[1].split(",") for lit in (0, 1)]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 5)), maxtasksperchild=2) as q:
        for (rest, lit, _), r in q.imap(go, J, chunksize=1):
            print(f"{rest:4.1f} mV, see-saw {'lit ' if lit else 'dark'}: " + "  ".join(f"{k} {a:.0f} Hz (top {b:.0f})" for k, (a, b) in r.items()), flush=True)
    print(round(time.time() - t), "s")
