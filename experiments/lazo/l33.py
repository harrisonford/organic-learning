"""L33: 15 minutes of life with the body put back at the centre every minute, heading kept, as a fly turning on a pivot.
normal: newborn brains in the body they were born for, the paths and attempts of L17 first. inverted: the lives of L15 again.
free: as normal but never put back, only to know where the body stood: it has to repeat the stored life. Then the clean minute.
python -m experiments.lazo.l33 "normal 41,42" "free 42" ... [short]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02
from .l05 import GAIN, STEP, Motion, Rover, command, exam, wrap
from .l18 import clean
from .learn import Plastic

OUT = Path("out/lazo/l33")
PATHS = (133, 134, 135)                                         # new
ARMS = dict(normal=(1, 600, 600, True), free=(1, 600, 600, False), inverted=(-1, 500, 0, True))       # body, path, brain and attempts, put back
G = l02.G


def raised(brain, p, path, seconds, sign, back, spin=0.):
    """l05.episode with the body put back at the centre at every whole minute"""
    f, lc = G["fly"], G["lc"]
    eye, body, rate, err, where, snaps = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), Rover(), np.zeros(2), [], [], []
    for i, a in enumerate(np.radians(l02.path(path, seconds) + spin)):
        if i % round(60 / STEP) == 0:
            snaps.append(p.m.copy())
            if back:
                body.d.qpos[:2] = 0
        body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        n = brain.run(STEP * 1e3, lc, eye(body.look()) * 100., p.goal, p.own())
        now = np.array([sum(s * n[ix].mean() for ix, s in G["read"][k]) for k in ("left", "right")]) / STEP
        rate += (now - rate) * STEP / .05
        body.drive(0., sign * GAIN * (rate[0] - rate[1]))
        p.step(n, eye.seen)
        err.append(wrap(np.degrees(a) - body.heading()))
        where.append(body.d.qpos[:2].copy())
    return np.array(err, "f4"), np.array(where, "f4"), np.array(snaps, "f4")


def life(job):
    arm, seed, seconds = job
    sign, path, own, back = ARMS[arm]
    base = G["net"][0]
    brain = base.twin(own + seed)
    p = Plastic(brain, G["read"], G["lc"], 300., own + seed, calm=True)
    if arm == "inverted":                                       # what L15 did before its lives began: same chance from there on
        exam(brain, p, sign)
        command(brain, seed)
        brain.rest()
    err, where, snaps = raised(brain, p, path + seed, seconds, sign, back)
    after = [clean(base, p.m, s, sign) for s in PATHS] if seconds >= 60 else []
    np.savez(OUT / f"{arm}_{seed}", err=err, where=where, snaps=snaps, m=p.m, after=after)
    cut = lambda x: [round(float(y.mean()), 2) for y in np.array_split(x, 15)]
    return arm, seed, after, cut(np.abs(err) < 60), cut(np.hypot(*where.T))


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, seconds = time.time(), 6 if sys.argv[-1] == "short" else 900
    OUT.mkdir(parents=True, exist_ok=True)
    l02.ready([0])
    jobs = [(a.split()[0], int(s), seconds) for a in sys.argv[1:] if a != "short" for s in a.split()[1].split(",")]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(life, jobs, chunksize=1):
            print(f"{r[0]} seed {r[1]}  clean minute {np.mean(r[2]) if r[2] else 0:.2f} {r[2]} | in front by minute {r[3]} | m from the centre {r[4]}", flush=True)
    print(round(time.time() - t), "s")
