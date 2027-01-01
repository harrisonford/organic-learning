"""L05: a body that turns the wrong way. Can the wiring relearn to pursue from the consequences of its own acts?"""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l04, learn
from .brain import Spikes
from .learn import Plastic
from .world import STEP, Motion, Rover, wrap

OUT = Path("out/lazo/l05")
G = l02.G
GAIN = 3.
ETA = 300.


def episode(brain, plastic, seed, seconds, body_sign, spin=0., learn=True, slips=None, tries=True):
    f, lc = G["fly"], G["lc"]
    eye, body = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), Rover()
    b = np.radians(l02.path(seed, seconds) + spin)
    rate, err, used = np.zeros(2), [], []
    keep, plastic.learn = plastic.learn, learn
    plastic.snaps, plastic.where = [], []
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
        plastic.where.append(body.d.qpos[:2].copy())
    plastic.learn = keep
    return np.array(err, "f4"), np.array(used, "f4")


def front(e):
    return float((np.abs(e[50:]) < 60).mean())


def exam(brain, plastic, sign, seeds=(51, 52)):
    return float(np.mean([front(episode(brain, plastic, s, 9, sign, q, learn=False, tries=False)[0]) for s in seeds for q in (0, 120, 240)]))


def command(brain, seed):
    """turn command (left - right, Hz) with the dot swept to the left and to the right, body still"""
    G["net"]["now"] = brain
    v = [l04.turn(l04.sweep(("now", q, 900 + seed))[1]) for q in (1, -1)]
    return [round(float(a - b), 1) for a, b in v]


def life(job):
    j = dict(wiring=0, trace=.3, seconds=300, credit="attempt", eta=ETA, calm=False) | job
    learn.TRACE = j["trace"]
    brain = G["net"][j["wiring"]].twin(j["seed"])
    p = Plastic(brain, G["read"], G["lc"], j["eta"], j["seed"], credit=j["credit"], calm=j["calm"])
    j["born"] = exam(brain, p, j["sign"])
    j["command_born"] = command(brain, j["seed"])
    brain.rest()
    err, used = episode(brain, p, 500 + j["seed"], j["seconds"], j["sign"], slips=j.pop("slips", None))
    where = np.array(p.where, "f4")                             # metres from the centre of the target's circle, .55 m
    snaps = np.array(p.snaps, "f4")                             # synapse sizes at the start of every minute
    w = round(30 / STEP)
    j["curve"] = [round(float((np.abs(err[i:i + w]) < 60).mean()), 2) for i in range(0, len(err) - w + 1, w)]
    j["command"] = command(brain, j["seed"])
    last, j["along"] = p.m.copy(), []
    for m in p.snaps[2::2]:                                     # the command every 2 minutes of life
        p.put(m)
        j["along"].append(command(brain, j["seed"]))
    p.put(last)
    j["after"] = exam(brain, p, j["sign"])
    j["other_body"] = exam(brain, p, -j["sign"]) if j["arm"] != "rewired" else float("nan")
    j["changed"] = round(float((np.abs(np.log(p.m)) > .1).mean()), 3)
    j["bound"] = round(float(((p.m > .99 * learn.K) | (p.m < 1.01 / learn.K)).mean()), 3)
    name = f"{j['arm']}_{j['wiring']}_{j['seed']}"
    np.savez(OUT / name, used=used, err=err, m=p.m, where=where, snaps=snaps)
    (OUT / f"{name}.json").write_text(json.dumps(j))
    return j


def show(rows):
    for j in rows:
        print(f"{j['arm']:8s} {j['wiring']:4d} seed {j['seed']}  exam at birth {j['born']:.2f} after {j['after']:.2f} in the other body {j['other_body']:.2f}"
              f"  command {j['command_born']} -> {j['command']}  while learning {j['curve']}  changed {j['changed']} at limit {j['bound']}", flush=True)


SEEDS = range(11, 18)


def main(arm):
    """plastic, yoked (needs plastic first), normal, rewired, table"""
    if arm == "table":
        show([json.loads(f.read_text()) for f in sorted(OUT.glob("*_*_*.json"))])
        return
    t = time.time()
    OUT.mkdir(parents=True, exist_ok=True)
    l02.ready([0])
    jobs = [dict(arm=arm, seed=s, sign=1 if arm == "normal" else -1) for s in SEEDS]
    if arm == "yoked":                                          # the consequences another life got, out of step with its own acts
        for i, j in enumerate(jobs):
            with np.load(OUT / f"plastic_0_{SEEDS[(i + 1) % len(SEEDS)]}.npz") as z:
                j["slips"] = z["used"].astype(float)
    if arm == "rewired":
        for r in (4901, 4902, 4903):
            G["net"][r] = Spikes(G["fly"].graph(r))
            G["net"][r].w *= np.float32(3)                      # the strength at which they move the robot, L03
        jobs = [dict(arm=arm, wiring=r, seed=s, sign=-1) for s in SEEDS[:2] for r in (4901, 4902, 4903)]
    with mp.get_context("fork").Pool(4 if arm == "rewired" else 7) as pool:
        for j in pool.imap_unordered(life, jobs, chunksize=1):
            show([j])
    print(round(time.time() - t), "s")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    main(sys.argv[1])
