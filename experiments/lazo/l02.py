"""L02: the fly's wiring turns a rover after a dark dot. Nothing learns."""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from .brain import Fly, Spikes
from .retina import views
from .world import STEP, Motion, Rover, wrap

OUT = Path("out/lazo/l02b")
READ = {"DNa01": 1, "DNa02": 1, "DNb05": 1, "DNg13": 1, "DNb06": -1}      # Yang et al. 2024
G = {}


def path(seed, seconds, speed=75.):
    rng = np.random.default_rng(seed)
    v, out, b = speed * rng.choice([-1, 1]), [], rng.uniform(-180, 180)
    left = 0
    for _ in range(round(seconds / STEP)):
        if left <= 0:
            v, left = -v, rng.uniform(1, 3)
        b += v * STEP
        left -= STEP
        out.append(b)
    return np.array(out)


def life(job):
    arm, wiring, seed, gain, seconds = job
    f, lc = G["fly"], G["lc"]
    brain = G["net"][wiring].twin(1000 + seed)
    eye = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left")
    cells = lc
    if arm == "crossed":
        cells = np.r_[lc[f.side[lc] == "right"], lc[f.side[lc] == "left"]]
        lf = f.side[lc] == "left"                      # each eye's drive goes to cells of the other side, frontal to frontal
        order = lambda ix: ix[np.argsort(G["az"][lc[ix]])]
        L, R = order(np.flatnonzero(lf)), order(np.flatnonzero(~lf))
        cross = np.zeros(len(lc), int)
        cross[R] = L[np.linspace(0, len(L) - 1, len(R)).round().astype(int)]
        cross[L] = R[np.linspace(0, len(R) - 1, len(L)).round().astype(int)]
        cells = lc
    body, goal = Rover(), path(seed, seconds)
    rate, log = np.zeros(2), []
    for b in goal:
        body.place(b, .55)
        x = eye(body.look())
        if arm == "crossed":
            x = x[cross]
        n = brain.run(STEP * 1e3, cells, x * (0. if arm == "blind" else 100.))
        now = np.array([sum(s * n[ix].mean() for ix, s in G["read"][k]) for k in ("left", "right")]) / STEP
        rate += (now - rate) * STEP / .05
        turn = gain * (rate[0] - rate[1])
        body.drive(0., turn)
        h = body.heading()
        log.append([b, h, wrap(b - h), *rate, turn, x[eye.left].max(), x[~eye.left].max(), n.sum()])
    log = np.array(log, "f4")
    np.save(OUT / f"{arm}_{wiring}_{seed}_{gain}.npy", log)
    e = np.abs(log[50:, 2])
    return dict(arm=arm, wiring=wiring, seed=seed, gain=gain, ahead=float((e < 30).mean()), front=float((e < 60).mean()), err=float(np.median(e)),
                spikes=float(log[:, -1].mean() / STEP), turn=float(np.abs(log[:, 5]).mean()))


def ready(wirings):
    f = Fly()
    g = f.graph()
    az, el, _ = views(f, g)
    lc = f.pick("LC10a")
    lc = lc[~np.isnan(az[lc])]
    G.update(fly=f, az=az, el=el, lc=lc, net={w: Spikes(f.graph(w) if w else g) for w in wirings},
             read={s: [(f.pick(t, s), k) for t, k in READ.items()] for s in ("left", "right")})


def go(jobs, workers=7):
    OUT.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MUJOCO_GL", "egl")
    ready(sorted({j[1] for j in jobs}))
    with mp.get_context("fork").Pool(workers, maxtasksperchild=4) as pool:
        for r in pool.imap_unordered(life, jobs):
            yield r


if __name__ == "__main__":
    t, quick = time.time(), "--quick" in sys.argv
    seeds = (11,) if quick else range(11, 19)
    jobs = [("real", 0, s, 1.5, 20) for s in seeds]
    if not quick:
        jobs += [("rewired", w, s, 1.5, 20) for w in (4901, 4902, 4903) for s in seeds]
        jobs += [(a, 0, s, 1.5, 20) for a in ("blind", "crossed") for s in seeds]
        jobs += [("real", 0, s, g, 20) for g in (3.,) for s in seeds]
    rows = list(go(jobs))
    (OUT / ("quick.json" if quick else "rows.json")).write_text(json.dumps(rows))
    import pandas as pd
    d = pd.DataFrame(rows)
    for k in ("ahead", "front"):
        print(k, d.pivot_table(index=["arm", "wiring", "gain"], columns="seed", values=k).round(2).to_string())
    print(d.groupby(["arm", "wiring", "gain"])[["ahead", "front", "err", "spikes", "turn"]].mean().round(2).to_string())
    print(round(time.time() - t), "s")
