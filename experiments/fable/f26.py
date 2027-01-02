"""F26 · Does the same robot follow an object harder when it is hungry? Nothing learns: saved cords of F19c, the free rover.

A dark ball goes round the robot at a set distance from it and comes along if the robot moves, so the mouth never reaches it and the
distance does not change. The same cord is run sated (the walking command of hunger silent), hungry (at 100 Hz), and with other state
cells of the fly firing by programme (a bench control). Read: what the cord asks the wheels to turn for each degree the ball is off the
heading, and how much of the time the ball is kept ahead.

python -m experiments.fable.f26 NAME "SEEDS [speed=30 hz=0 state=pC1d+pC1e state_hz=100 seconds=60 source=f19c arm=azucar]" ...
        source is a folder of out/fable/f19 (or a path from it) that holds ARM_libre_SEED.npz; state=azarN is four central cells drawn by lot
python -m experiments.fable.f26 tabla NAME
"""
import json
import multiprocessing as mp
import os
import sys
import time

import numpy as np

from experiments.lazo.world import STEP, Motion, wrap

from .f01 import G, ready
from .f03 import Shared
from .f06 import own
from .f09 import Late
from .f17 import body
from .f19 import AHEAD, OUT, WALK
from .sentidos import WAY

FAR, TURNS, SKIP = .8, 15., 2.          # m from the robot; the ball changes its way round every TURNS seconds; seconds left out of the reading


def follow(job):
    j = dict(speed=30., hz=0., state="", state_hz=100., seconds=60., source="f19c", arm="azucar") | job
    seed, f, lc, dn = j["seed"], G["fly"], G["lc"], G["dn"]
    s, b, brain = np.load(OUT / j["source"] / f"{j['arm']}_libre_{seed}.npz")["s"], body("libre"), own(G["net"][0], 3000 + seed)
    cord = Late(len(dn), b.units, G["sign"][dn], 3000 + seed, .5, tuple(range(1, len(s) + 1))) if s.ndim == 3 else Shared(len(dn), b.units, G["sign"][dn], 3000 + seed)
    cord.s[:] = s
    walk = np.flatnonzero(f.type == WALK)
    if j["state"].startswith("azar"):                           # four cholinergic central cells drawn by lot
        state = np.random.default_rng(int(j["state"][4:] or 1)).choice(np.flatnonzero((f.kind == "central") & (f.tx == "acetylcholine")), 4, replace=False)
    else:
        state = np.flatnonzero(np.isin(f.type, j["state"].split("+"))) if j["state"] else np.zeros(0, int)
    eye, rover, rng = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), b.model.body("rover").id, np.random.default_rng(8000 + seed)
    cells, a, way = np.r_[lc, walk, state], rng.uniform(-180, 180), rng.choice([-1, 1])
    r = dict(bear=[], ask=[], gaze=[], pos=[])
    for i in range(round(j["seconds"] / STEP)):
        pos = b.d.xpos[rover][:2].copy()
        a += way * (-1) ** (i * STEP // TURNS) * j["speed"] * STEP
        at = pos + FAR * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        b.d.mocap_pos[0] = [at[0], at[1], .17]
        n = brain.run(STEP * 1e3, cells, np.r_[eye(b.look()) * 100., np.full(len(walk), j["hz"]), np.full(len(state), j["state_hz"])])[dn]
        u = cord.step(n, False, False, None, True)
        b.act(u)
        for k, v in zip(r, (float(wrap(a - b.gaze())), float(u @ WAY), b.gaze(), pos)):
            r[k].append(v)
    r = {k: np.array(v)[round(SKIP / STEP):] for k, v in r.items()}
    near = np.abs(r["bear"]) <= 60
    slope = float(np.polyfit(r["bear"][near], r["ask"][near], 1)[0]) if near.sum() > 50 else float("nan")
    go = np.diff(r["pos"], axis=0)
    j["read"] = dict(slope=round(slope, 5), ahead=round(float((np.abs(r["bear"]) < AHEAD).mean()), 3), err=round(float(np.abs(r["bear"]).mean()), 1),
                     ask=round(float(np.abs(r["ask"]).mean()), 3), turned=round(float(np.abs(wrap(np.diff(r["gaze"]))).sum() / (len(r["gaze"]) * STEP)), 1),
                     forward=round(float((go[:, 0] * np.cos(np.radians(r["gaze"][:-1])) + go[:, 1] * np.sin(np.radians(r["gaze"][:-1]))).sum()), 2),
                     near=round(float(near.mean()), 3))
    (OUT / j["name"]).mkdir(parents=True, exist_ok=True)
    stem = OUT / j["name"] / f"{seed}_speed{j['speed']:g}_hz{j['hz']:g}_{j['state'] or 'none'}"
    np.savez_compressed(f"{stem}.npz", bear=r["bear"].astype(np.float32), ask=r["ask"].astype(np.float32))      # the trace, for readings by bearing
    stem.with_name(stem.name + ".json").write_text(json.dumps(j))
    return j


def show(j):
    h = j["read"]
    what = (f"hunger {j['hz']:.0f} Hz" if j["hz"] else "sated") + (f" + {j['state']}" if j["state"] else "")
    print(f"cord {j['seed']} ball at {j['speed']:3.0f} deg/s | {what:26s} | asks {h['slope'] * 1e3:+6.2f} (x0.001) of turn per deg off | ball ahead {h['ahead']:.2f} of the time, "
          f"off by {h['err']:5.1f} deg | turned {h['turned']:5.1f} deg/s, advanced {h['forward']:+.2f} m", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "tabla":
        rows = sorted((json.loads(p.read_text()) for p in (OUT / sys.argv[2]).glob("*.json")), key=lambda j: (j["speed"], j["seed"], j["hz"], j["state"]))
        for j in rows:
            show(j)
        base = {(j["seed"], j["speed"]): j["read"] for j in rows if not j["hz"] and not j["state"]}
        print("\nagainst the same cord sated: what it asks per degree (ratio) | ball ahead (difference)")
        for j in rows:
            if (j["hz"] or j["state"]) and (j["seed"], j["speed"]) in base:
                s = base[j["seed"], j["speed"]]
                print(f"cord {j['seed']} {j['speed']:3.0f} deg/s {(f'hunger {j[chr(104) + chr(122)]:.0f} Hz' if j['hz'] else '') + (' ' + j['state'] if j['state'] else ''):22s} | "
                      f"{j['read']['slope'] / s['slope']:5.2f} | {j['read']['ahead'] - s['ahead']:+.2f}")
        sys.exit()
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name, jobs = time.time(), sys.argv[1], []
    for spec in sys.argv[2:]:
        seeds, *rest = spec.split()
        opt = {k: (v if k in ("state", "source", "arm") else float(v)) for k, v in (x.split("=") for x in rest)}
        jobs += [dict(name=name, seed=int(s)) | opt for s in seeds.split(",")]
    ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap(follow, jobs, chunksize=1):
            show(r)
    print(round(time.time() - t), "s")
