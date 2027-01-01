"""L27: learning on the job. The brain learns the inverted body while it drives after a target that strolls, not turning in place.
Encounters of 45 s: the body starts at the centre and the target 1 m away at any bearing. Brain, synapses and attempts go on from one to the next.
Then the test of L22, with its paths, nothing learning, and the clean minute in place of L15.
python -m experiments.lazo.l27 fly|shuffled SEEDS [encounters]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02
from .l03 import GAIN, wander
from .l11 import drive
from .l18 import PATHS, clean, wired
from .learn import Plastic
from .world import STEP, Motion, Rover, wrap

OUT = Path("out/lazo/l27")
G = l02.G
BOUT, SPEED = 45, .15                                           # s, m/s: those of L11


def meet(brain, p, seed, k):
    """one encounter with learning; bearing and distance to the target at every step"""
    f, lc = G["fly"], G["lc"]
    eye, body = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), Rover()
    a = np.random.default_rng((seed, k)).uniform(0, 2 * np.pi)
    goal = wander(10000 * seed + k, BOUT, .10, 99) @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])
    rate, log = np.zeros(2), []
    for g in goal:
        body.d.mocap_pos[0] = [*g, .17]
        n = brain.run(STEP * 1e3, lc, eye(body.look()) * 100., p.goal, p.own())
        now = np.array([sum(s * n[ix].mean() for ix, s in G["read"][q]) for q in ("left", "right")]) / STEP
        rate += (now - rate) * STEP / .05
        body.drive(SPEED, -GAIN * (rate[0] - rate[1]))
        p.step(n, eye.seen)
        d = g - body.d.qpos[:2]
        log.append([wrap(np.degrees(np.arctan2(d[1], d[0])) - body.heading()), np.hypot(*d)])
    return np.array(log, "f4")


def life(job):
    who, seed, bouts = job
    base = wired(seed, seed) if who == "shuffled" else G["net"][0].twin(seed)
    brain = base.twin(seed)
    p = Plastic(brain, G["read"], G["lc"], 300., seed, calm=True)
    logs, snaps = [], []
    for k in range(bouts):
        snaps.append(p.m.copy())
        logs.append(meet(brain, p, seed, k))
    m = p.m.copy()
    test = [drive(base.twin(10000 * seed + 10 * path + spin), m, -1, seed, path, spin, 45) for path in (43, 44) for spin in (0, 120, 240)] if bouts > 1 else []
    after = [clean(base, m, s, -1) for s in PATHS] if bouts > 1 else []
    log = np.array(logs)
    np.savez(OUT / f"{who}_{seed}", log=log, m=m, snaps=np.array(snaps, "f4"), after=after, touch=[t["touch"] for t in test], dist=[t["dist"] for t in test])
    return who, seed, [t["touch"] for t in test], [t["dist"] for t in test], after, (np.abs(log[..., 0]) < 60).mean(1), (log[..., 1] < .3).mean(1)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, who, bouts = time.time(), sys.argv[1], int(sys.argv[3]) if len(sys.argv) > 3 else 20
    OUT.mkdir(parents=True, exist_ok=True)
    l02.ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(life, [(who, int(s), bouts) for s in sys.argv[2].split(",")], chunksize=1):
            print(f"{r[0]} seed {r[1]}  test: near the target {np.mean(r[2]) if r[2] else 0:.3f}, distance {np.mean(r[3]) if r[3] else 0:.2f} m | clean minute in place {np.mean(r[4]) if r[4] else 0:.2f}"
                  f" | while learning, by encounter: in front {np.round(r[5], 2).tolist()} near {np.round(r[6], 2).tolist()}", flush=True)
    print(round(time.time() - t), "s")
