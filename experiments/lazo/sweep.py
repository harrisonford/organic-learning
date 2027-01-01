"""Open loop: a dot sweeps past a still robot. Which way would the wiring turn, by bearing and direction?"""
import multiprocessing as mp
import sys

import numpy as np

from . import l02
from .world import STEP, Motion, Rover


def one(job):
    wiring, way, seed, top = job
    G = l02.G
    f, lc = G["fly"], G["lc"]
    brain, body = G["net"][wiring].twin(seed), Rover()
    eye = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left")
    out = []
    for b in np.arange(-150, 150, 75 * STEP)[::way]:
        body.place(b, .55)
        body.mj.mj_forward(body.model, body.d)
        x = eye(body.look())
        n = brain.run(20, lc, x * top)
        out.append([b, *[sum(s * n[ix].mean() for ix, s in G["read"][k]) / STEP for k in ("left", "right")],
                    x[eye.left].max(), x[~eye.left].max(), x[eye.left].sum(), x[~eye.left].sum()])
    return job, np.array(out)[::way]


if __name__ == "__main__":
    l02.ready([0])
    tops = [float(a) for a in sys.argv[1:]] or [100.]
    jobs = [(0, w, s, t) for t in tops for w in (1, -1) for s in range(1, 7)]
    with mp.get_context("fork").Pool(6) as pool:
        res = pool.map(one, jobs)
    for t in tops:
        for w in (1, -1):
            m = np.mean([r for j, r in res if j[1] == w and j[3] == t], axis=0)
            print(f"top {t:.0f} Hz, dot moving to the {'left' if w > 0 else 'right'}")
            for k in range(0, 200, 20):
                q = m[k:k + 20].mean(0)
                print(f"  bearing {q[0]:5.0f}  L {q[1]:5.0f}  R {q[2]:5.0f}  turn {q[1]-q[2]:5.0f} Hz   eye L {q[3]:.2f} ({q[5]:.0f} cells) R {q[4]:.2f} ({q[6]:.0f})")
