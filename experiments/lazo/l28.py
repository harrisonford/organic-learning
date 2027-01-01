"""L28: lives that got stuck go on learning for five minutes, from the centre of the target's circle or away from it.
Same synapses at the start, same rule, target paths and attempts in both arms. centre: the body is put back at the centre every minute.
away: it starts .35 m from the centre and is never put back. Then the clean minute of L15, from the centre.
python -m experiments.lazo.l28 [seconds]"""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02
from .l05 import GAIN, STEP, Motion, Rover, wrap
from .l18 import clean
from .learn import Plastic

OUT = Path("out/lazo/l28")
STUCK = {"L15 47": ("l15/calm_0_47", 1), "L17 new 43": ("l17/new_43", 1), "L17 again 43": ("l17/again_43", 1),            # file, minute 15
         "L23 41": ("l23/same_41", -1), "L23 46": ("l23/same_46", -1)}                                                    # -1: DNb06 read with the other sign
PATHS, AWAY = (121, 122, 123), .35                              # new; m, about where the stuck lives stood
G = l02.G


def go_on(job):
    name, seed, arm, seconds = job
    file, dnb06 = STUCK[name]
    if dnb06 < 0:                                               # one process per job: the readout changed here is only this job's
        G["read"] = {side: [(ix, 1) for ix, _ in cells] for side, cells in G["read"].items()}
    with np.load(f"out/lazo/{file}.npz") as z:
        m = (z["snaps"][15] if len(z["snaps"]) > 15 else z["m"]).astype("f4")
    f, lc = G["fly"], G["lc"]
    brain = G["net"][0].twin(5000 + seed)
    p = Plastic(brain, G["read"], lc, 300., 5000 + seed, calm=True)
    p.m = m.copy()
    p.put()
    rng, rate, err, where = np.random.default_rng(5000 + seed), np.zeros(2), [], []
    turn, side = rng.uniform(-np.pi, np.pi, 2)
    for i, a in enumerate(np.radians(l02.path(5000 + seed, seconds))):
        if i == 0 or (arm == "centre" and i % round(60 / STEP) == 0):
            eye, body = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), Rover()
            if arm == "away":
                body.d.qpos[:2] = AWAY * np.cos(side), AWAY * np.sin(side)
            body.d.qpos[3:7] = np.cos(turn / 2), 0, 0, np.sin(turn / 2)
        body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        n = brain.run(STEP * 1e3, lc, eye(body.look()) * 100., p.goal, p.own())
        now = np.array([sum(s * n[ix].mean() for ix, s in G["read"][k]) for k in ("left", "right")]) / STEP
        rate += (now - rate) * STEP / .05
        body.drive(0., -GAIN * (rate[0] - rate[1]))
        p.step(n, eye.seen)
        err.append(wrap(np.degrees(a) - body.heading()))
        where.append(body.d.qpos[:2].copy())
    e, r = np.abs(np.array(err)) < 60, np.hypot(*np.array(where).T)
    k = round(60 / STEP)
    return dict(life=name, seed=seed, arm=arm, after=[clean(G["net"][0], p.m, s, -1) for s in PATHS] if seconds >= 60 else [],
                front=[round(float(x.mean()), 2) for x in np.split(e, range(k, len(e), k))], away=[round(float(x.mean()), 2) for x in np.split(r, range(k, len(r), k))])


if __name__ == "__main__":
    import pandas as pd
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, seconds = time.time(), int(sys.argv[1]) if len(sys.argv) > 1 else 300
    OUT.mkdir(parents=True, exist_ok=True)
    l02.ready([0])
    jobs = [(name, s, arm, seconds) for s in (1, 2, 3) for name in STUCK for arm in ("centre", "away")]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        rows = list(pool.imap_unordered(go_on, jobs, chunksize=1))
    (OUT / "rescue.json").write_text(json.dumps(rows))
    d = pd.DataFrame(rows).sort_values(["life", "seed", "arm"])
    d["clean"] = [np.mean(x) if x else np.nan for x in d.after]
    print(d[["life", "seed", "arm", "clean", "front", "away"]].round(2).to_string(index=False))
    print(d.assign(knows=d.clean >= .8).pivot_table(index="life", columns="arm", values=["knows", "clean"], margins=True).round(2).to_string())
    print(round(time.time() - t), "s")
