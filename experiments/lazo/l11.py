"""L11: is what was learned turning in place of any use for reaching a target while driving? Nothing learns here.
The synapses are those at the end of the L06 lives, all of them, none picked."""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02
from .l03 import GAIN, wander
from .learn import Plastic
from .world import STEP, Motion, Rover, wrap

LIVES, OUT = Path("out/lazo/l06"), Path("out/lazo/l11")
G = l02.G
ARMS = dict(learned=("constant", -1), yoked=("yoked", -1), born=(None, -1), normal=(None, 1))     # whose synapses, which body


def reach(job):
    arm, seed, path, spin, seconds = job
    whose, sign = ARMS[arm]
    brain = G["net"][0].twin(10000 * seed + 10 * path + spin)
    m = np.load(LIVES / f"{whose}_0_{seed}.npz")["m"] if whose else None
    return dict(arm=arm, seed=seed) | drive(brain, m, sign, seed, path, spin, seconds)


def drive(brain, m, sign, seed, path, spin, seconds):
    """forward at a fixed speed, the brain steers, the target strolls"""
    f, lc = G["fly"], G["lc"]
    p = Plastic(brain, G["read"], lc, 0., 10000 * seed + 10 * path + spin, learn=False)
    if m is not None:
        p.m = m
        p.put()
    eye, body = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), Rover()
    a = np.radians(spin)
    goal = wander(path, seconds, .10, 99) @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])
    rate, log = np.zeros(2), []
    for g in goal:
        body.d.mocap_pos[0] = [*g, .17]
        n = brain.run(STEP * 1e3, lc, eye(body.look()) * 100., p.goal, p.own())
        now = np.array([sum(s * n[ix].mean() for ix, s in G["read"][k]) for k in ("left", "right")]) / STEP
        rate += (now - rate) * STEP / .05
        body.drive(.15, sign * GAIN * (rate[0] - rate[1]))
        d = g - body.d.qpos[:2]
        log.append([wrap(np.degrees(np.arctan2(d[1], d[0])) - body.heading()), np.hypot(*d)])
    log = np.array(log, "f4")
    half = log[len(log) // 2:]
    return dict(path=path, spin=spin, touch=float((half[:, 1] < .3).mean()), dist=float(half[:, 1].mean()),
                front=float((np.abs(log[50:, 0]) < 60).mean()))


def main(seeds, paths, seconds):
    import pandas as pd
    t = time.time()
    OUT.mkdir(parents=True, exist_ok=True)
    l02.ready([0])
    jobs = [(a, s, p, q, seconds) for s in seeds for p in paths for q in (0, 120, 240) for a in ARMS]
    with mp.get_context("fork").Pool(7, maxtasksperchild=6) as pool:
        rows = list(pool.imap_unordered(reach, jobs))
    (OUT / f"{seeds[0]}_{seeds[-1]}.json").write_text(json.dumps(rows))
    d = pd.DataFrame(rows)
    for k in ("touch", "dist", "front"):
        print(k, d.pivot_table(index="arm", columns="seed", values=k, margins=True).round(2).to_string())
    print("touch by starting bearing", d.pivot_table(index="arm", columns="spin", values="touch").round(2).to_string())
    print(round(time.time() - t), "s")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    main(*[[int(x) for x in a.split(",")] for a in sys.argv[1:3]], int(sys.argv[3]) if len(sys.argv) > 3 else 45)
