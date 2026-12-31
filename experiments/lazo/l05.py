"""L05: a body that turns the wrong way. Can the wiring relearn to pursue from the consequences of its own acts?"""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l04, learn
from .learn import Plastic
from .world import STEP, Motion, Rover, wrap

OUT = Path("out/lazo/l05")
G = l02.G
GAIN = 3.


def episode(brain, plastic, seed, seconds, body_sign, spin=0., learn=True, slips=None, tries=True):
    f, lc = G["fly"], G["lc"]
    eye, body = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), Rover()
    b = np.radians(l02.path(seed, seconds) + spin)
    rate, err, used = np.zeros(2), [], []
    keep, plastic.learn = plastic.learn, learn
    plastic.snaps = []
    for i, a in enumerate(b):
        if i % round(60 / STEP) == 0:
            plastic.snaps.append(plastic.m.copy())
        body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        n = brain.run(STEP * 1e3, lc, eye(body.look()) * 100., plastic.goal, plastic.own() if tries else 0.)
        now = np.array([sum(s * n[ix].mean() for ix, s in G["read"][k]) for k in ("left", "right")]) / STEP
        rate += (now - rate) * STEP / .05
        body.drive(0., body_sign * GAIN * (rate[0] - rate[1]))
        plastic.step(n, slips[i % len(slips)] if slips is not None else eye.seen if plastic.credit == "attempt" else None)
        err.append(wrap(np.degrees(a) - body.heading()))
        used.append(plastic.slip)
    plastic.learn = keep
    return np.array(err, "f4"), np.array(used, "f4")


def front(e):
    return float((np.abs(e[50:]) < 60).mean())


def exam(brain, plastic, sign, seeds=(41, 42)):
    return float(np.mean([front(episode(brain, plastic, s, 9, sign, q, learn=False, tries=False)[0]) for s in seeds for q in (0, 120, 240)]))


def command(brain, seed):
    """turn command (left - right, Hz) with the dot swept to the left and to the right, body still"""
    G["net"]["now"] = brain
    v = [l04.turn(l04.sweep(("now", q, 900 + seed))[1]) for q in (1, -1)]
    return [round(float(a - b), 1) for a, b in v]


def life(job):
    j = dict(wiring=0, trace=.3, seconds=120, arm="plastic", credit="attempt") | job
    learn.TRACE = j["trace"]
    brain = G["net"][j["wiring"]].twin(j["seed"])
    p = Plastic(brain, G["read"], G["lc"], j["eta"], j["seed"], credit=j["credit"])
    err, slip = episode(brain, p, 500 + j["seed"], j["seconds"], j["sign"], learn=j["arm"] != "frozen", slips=j.get("slips"))
    w = round(30 / STEP)
    curve = [round(float((np.abs(err[i:i + w]) < 60).mean()), 2) for i in range(0, len(err) - w + 1, w)]
    j.pop("slips", None)
    final, along = p.m.copy(), []
    for m in p.snaps[1:]:
        p.put(m)
        along.append(command(brain, j["seed"]))
    p.put(final)
    tests = [exam(brain, p, j["sign"])] if j.get("exam") else []
    return j | dict(curve=curve, along=along, exam=tests, command=command(brain, j["seed"]), changed=round(float((np.abs(np.log(p.m)) > .1).mean()), 3),
                    bound=round(float(((p.m > .99 * learn.K) | (p.m < 1.01 / learn.K)).mean()), 3)), slip


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    OUT.mkdir(parents=True, exist_ok=True)
    t = time.time()
    l02.ready([0])
    jobs = [dict(seed=s, sign=-1, eta=e) for e in (300., 1000., 3000.) for s in (1, 2)] + [dict(seed=1, sign=1, eta=1000.)]
    with mp.get_context("fork").Pool(7) as pool:
        for r, slip in pool.imap_unordered(life, [j | dict(seconds=300, exam=1) for j in jobs], chunksize=1):
            print("body", "normal  " if r["sign"] > 0 else "INVERTED", {k: r[k] for k in ("eta", "seed", "curve", "along", "command", "exam", "changed", "bound")}, flush=True)
    print(round(time.time() - t), "s")
