"""How strong must contacts be for a rewired brain to move the steering neurons as much as the real one does?"""
import multiprocessing as mp
import os

import numpy as np

from . import l02
from .brain import Spikes
from .world import STEP, Motion, Rover


def one(job):
    wiring, k, way = job
    G = l02.G
    f, lc = G["fly"], G["lc"]
    brain, body = G["net"][wiring, k].twin(5), Rover()
    eye = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left")
    out, total = [], 0
    for b in np.arange(-150, 150, 75 * STEP * 2)[::way]:
        body.place(b, .55)
        body.mj.mj_forward(body.model, body.d)
        n = brain.run(20, lc, eye(body.look()) * 100)
        out.append([b, *[sum(n[ix].mean() for ix, _ in G["read"][s]) / STEP for s in ("left", "right")],
                    *[sum(q * n[ix].mean() for ix, q in G["read"][s]) / STEP for s in ("left", "right")]])
        total += n.sum()
    o = np.array(out)
    return job, o[:, 1:3].sum(1).mean(), np.abs(o[:, 3] - o[:, 4]).mean(), total / (len(o) * STEP) / f.n


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    l02.ready([0])
    nets, jobs = {(0, 1.): l02.G["net"][0]}, [(0, 1., w) for w in (1, -1)]
    for r in (4901, 4902, 4903):
        base = Spikes(l02.G["fly"].graph(r))
        for k in (1.5, 2., 3., 4.5, 7.):
            t = base.twin(1)
            t.w = base.w * np.float32(k)
            nets[r, k] = t
            jobs += [(r, k, w) for w in (1, -1)]
    l02.G["net"] = nets
    with mp.get_context("fork").Pool(7) as pool:
        for j, a, b, c in sorted(pool.imap_unordered(one, jobs)):
            print(j, f"steering L+R {a:6.0f} Hz   |L-R| {b:5.0f} Hz   mean brain rate {c:6.2f} Hz")
