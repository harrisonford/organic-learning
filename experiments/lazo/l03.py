"""L03: real wiring against rewired brains that also move the robot. A: turning in place. B: driving after the target."""
import json
import sys
import time
from pathlib import Path

import multiprocessing as mp
import os

import numpy as np

from . import l02
from .brain import Spikes
from .learn import Plastic
from .world import STEP, Motion, Rover, wrap

OUT = Path("out/lazo/l03")
G = l02.G
GAIN = 3.


def wander(seed, seconds, speed, far=1.6):
    """positions of a target that starts 1 m away and strolls"""
    rng = np.random.default_rng(seed)
    p, way, out = np.array([1., 0.]), rng.uniform(-np.pi, np.pi), []
    for _ in range(round(seconds / STEP)):
        way += rng.normal(0, 1.2) * np.sqrt(STEP)
        q = p + speed * STEP * np.array([np.cos(way), np.sin(way)])
        if np.linalg.norm(q) > far:
            way += np.pi / 2
            q = p
        p = q
        out.append(p)
    return np.array(out)


def crossing(az, left):
    """each eye's drive goes to the other side's cells, matched by eccentricity"""
    L, R = [ix[np.argsort(az[ix])] for ix in (np.flatnonzero(left), np.flatnonzero(~left))]
    c = np.zeros(len(az), int)
    c[R] = L[np.linspace(0, len(L) - 1, len(R)).round().astype(int)]
    c[L] = R[np.linspace(0, len(R) - 1, len(L)).round().astype(int)]
    return c


def life(job):
    part, arm, wiring, seed, spin = job
    f, lc = G["fly"], G["lc"]
    left = f.side[lc] == "left"
    brain = G["net"][wiring].twin(100 * seed + spin)
    eye, body = Motion(G["az"][lc], G["el"][lc], left), Rover()
    cross = crossing(G["az"][lc], left)
    if part == "A":
        b = np.radians(l02.path(seed, 11) + spin)
        goal = .55 * np.c_[np.cos(b), np.sin(b)]
    else:
        a = np.radians(spin)
        goal = wander(seed, *((45, .10, 99) if part == "U" else (30, .10))) @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])
    tries = Plastic(brain, G["read"], lc, 0., 100 * seed + spin, learn=False) if part in "TU" else None      # L07: B with the attempts of L05
    rate, log = np.zeros(2), []
    for g in goal:
        body.d.mocap_pos[0] = [*g, .17]
        x = eye(body.look())
        x = x[cross] if arm == "crossed" else x
        n = brain.run(STEP * 1e3, lc, x * (0. if arm == "straight" else 100.),
                      *((tries.goal, tries.own()) if tries else ()))
        now = np.array([sum(s * n[ix].mean() for ix, s in G["read"][k]) for k in ("left", "right")]) / STEP
        rate += (now - rate) * STEP / .05
        body.drive(0. if part == "A" else .15, GAIN * (rate[0] - rate[1]))
        d = g - body.d.qpos[:2]
        h = body.heading()
        log.append([*g, *body.d.qpos[:2], h, wrap(np.degrees(np.arctan2(d[1], d[0])) - h), np.hypot(*d), *rate, n.sum()])
    log = np.array(log, "f4")
    np.save(OUT / f"{part}_{arm}_{wiring}_{seed}_{spin}.npy", log)
    e = np.abs(log[50:, 5])
    return dict(part=part, arm=arm, wiring=wiring, seed=seed, spin=spin, front=float((e < 60).mean()), ahead=float((e < 30).mean()),
                dist=float(log[len(log) // 2:, 6].mean()), touch=float((log[len(log) // 2:, 6] < .3).mean()))


def main(part, only=""):
    OUT.mkdir(parents=True, exist_ok=True)
    t = time.time()
    l02.ready([0])
    for r in (4901, 4902, 4903) if only != "fast" else ():
        s = Spikes(G["fly"].graph(r))
        s.w *= np.float32(3)
        G["net"][r] = s
    arms = [("real", 0), ("crossed", 0), ("rewired", 4901), ("rewired", 4902), ("rewired", 4903)] + ([("straight", 0)] if part != "A" else [])
    arms = [a for a in arms if (a[0] == "rewired") == (only == "rewired")] if only else arms
    jobs = [(part, *a, s, q) for s in dict(T=(31, 32, 33, 34), U=(35, 36, 37, 38)).get(part, (21, 22, 23, 24))
            for q in ((120, 240) if part == "U" else (0, 120, 240)) for a in arms]
    with mp.get_context("fork").Pool(7, maxtasksperchild=6) as pool:
        rows = list(pool.imap_unordered(life, jobs))
    (OUT / f"{part}{only}.json").write_text(json.dumps(rows))
    import pandas as pd
    d = pd.DataFrame(rows)
    if part != "A":
        print("distance by starting bearing", d.pivot_table(index=["arm", "wiring"], columns="spin", values="dist").round(2).to_string())
    for k in (["front"] if part == "A" else ["dist", "touch"]):
        print(k, d.pivot_table(index=["arm", "wiring"], columns="seed", values=k, margins=True).round(2).to_string())
    print(d.groupby(["arm", "wiring"])[["ahead", "front"]].mean().round(2).to_string(), round(time.time() - t), "s")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    main(*sys.argv[1:])
