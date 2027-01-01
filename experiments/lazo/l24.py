"""L24: when the brain does not learn the inverted body without DNb06, is it the rule or the wiring? Nothing learns here.
Best case by hand: every synapse onto the steering cells is set to its limit, x10 if it pushes the way this body needs and x1/10 if not.
Which way it pushes is measured: how much more its source fires with the dot on the left than on the right, body still.
python -m experiments.lazo.l24 [seconds]"""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02
from .l02 import STEP, Rover
from .l05 import Motion, episode
from .l19 import deaf
from .learn import K, Plastic

OUT = Path("out/lazo/l24")
G = l02.G
PATHS = (114, 115, 116)                                         # new
ARMS = [("all", ""), ("no DNb06", "DNb06"), ("no DNb06, DNg13", "DNb06+DNg13")]


def lean(p):
    """Hz: how much more each source of these synapses fires with the dot on the left than on the right, within 60 deg, both ways"""
    f, lc = G["fly"], G["lc"]
    total, k = np.zeros((2, len(p.src))), np.zeros(2)
    for rep in range(3):
        for way in (1, -1):
            eye, body = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), Rover()
            for b in np.arange(-60, 60, 75 * STEP) * way:
                body.place(b, .55)
                body.mj.mj_forward(body.model, body.d)
                n = p.b.run(STEP * 1e3, lc, eye(body.look()) * 100.)
                total[int(b > 0)] += n[p.src]
                k[int(b > 0)] += 1
    return (total[1] / k[1] - total[0] / k[0]) / STEP


def run(job):                                                   # one process per job: the readout changed here is only this job's
    arm, names, way, path, seconds = job
    if names:
        deaf(names.split("+"))
    p = Plastic(G["net"][0].twin(800), G["read"], G["lc"], 0., 1, learn=False)
    push = p.turn[p.post] * p.w0 * lean(p)[p.at]                # its share of the command to the left with the dot on the left
    want = -1 if way == "inverted" else 1
    m = np.where(push * want > 0, K, np.where(push * want < 0, 1 / K, 1.)).astype("f4")
    b = G["net"][0].twin(300 + path)
    q = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
    q.put(m)
    err, used = episode(b, q, path, seconds, want, spin=120. * (path % 3), learn=False, tries=False)
    return dict(arm=arm, body=way, path=path, front=round(float((np.abs(err[500:]) < 60).mean()), 2), up=int((m > 1).sum()), down=int((m < 1).sum()), silent=int((m == 1).sum()),
                mv_for=round(float(np.abs(push[push * want > 0]).sum())), mv_against=round(float(np.abs(push[push * want < 0]).sum())))


if __name__ == "__main__":
    import pandas as pd
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, seconds = time.time(), float(sys.argv[1]) if len(sys.argv) > 1 else 60
    OUT.mkdir(parents=True, exist_ok=True)
    l02.ready([0])
    jobs = [(*a, w, p, seconds) for a in ARMS for w in ("inverted", "whole") for p in PATHS]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        rows = list(pool.imap_unordered(run, jobs, chunksize=1))
    if seconds >= 60:
        (OUT / "best.json").write_text(json.dumps(rows))
    d = pd.DataFrame(rows)
    print(d.pivot_table(index=["arm", "body"], values=["front", "up", "down", "silent", "mv_for", "mv_against"]).round(2).to_string())
    print(d.sort_values(["arm", "body", "path"])[["arm", "body", "path", "front"]].to_string(index=False))
    print(round(time.time() - t), "s")
