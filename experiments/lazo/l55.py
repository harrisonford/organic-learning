"""L55: chasing with nothing from the program but the speed. The brains of L48 two, inverted body, and their own attempts, as big as the target slips away.
A calm brain that starts with the target behind gets no signal, does not try, and drives away. In the fly DNa02 is silent when it stands and fires when it
walks (Yang et al. 2024): here the ten steering cells may have a resting current while the robot drives. Nothing learns. The chase of L51, new paths.
bare: no resting current. rest: with it. still: with it, without attempts. lal, cut: with it and the ten LAL cells of L54 lit evenly, their link across the
midline whole or cut. born: with it, a brain that never lived.
python -m experiments.lazo.l55 SEEDS PATHS [arms] [seconds]"""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35, l44
from .l11 import GAIN, wander
from .l48 import ready
from .l52 import Settles
from .teach import SLIP, WEIGHT
from .world import STEP, Rover, wrap

OUT, ARMS = Path("out/lazo/l55"), ("bare", "rest", "still", "lal", "cut", "born")
REST, LIT, TIRE, TAU, NOISE = 9., 14., 15., .6, 2.               # mV; as in the looks of L54, none fitted here
TURNS = ("CB0757", "LAL124", "LAL125,LAL108")
G, FROM = l02.G, "out/lazo/l48/two_{}.npz"


def across(b, turns):
    """the synapses among these cells that cross the midline; only their own rows are read"""
    f, out = G["fly"], []
    for c in turns:
        k = np.arange(b.ptr[c], b.ptr[c + 1])
        out.append(k[np.isin(b.dst[k], turns) & (f.side[b.dst[k]] != f.side[c])])
    return np.concatenate(out)


class Quiet(Settles):
    def size(self):
        return 0.


def run(job):
    arm, seed, path, spin, seconds = job
    f, k, a = G["fly"], 10000 * seed + 10 * path + spin, np.radians(spin)
    p = (Quiet if arm == "still" else Settles)(G["net"][0].twin(k), G["read"], G["lc"], 0., k)
    p.listen(np.arange(1), np.flatnonzero(np.isin(f.type, SLIP)), 0., WEIGHT).sizes = []
    if arm != "born":
        with np.load(FROM.format(seed)) as z:
            p.m[:] = z["m"]
        p.put()
    b, turns = p.b, np.flatnonzero(np.isin(f.type, TURNS))
    if arm == "cut":
        b.w[across(b, turns)] = 0
    rest, lit = 0. if arm == "bare" else REST, arm in ("lal", "cut")
    eye, body, rate, log, rng = l35.Eye(), Rover(), np.zeros(2), [], np.random.default_rng(k)
    z, tired = np.zeros(len(turns)), np.zeros(len(turns))
    for g in wander(path, seconds, .10, 99) @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]):
        body.d.mocap_pos[0] = [*g, .17]
        z += -z * STEP / .1 + np.sqrt(2 * STEP / .1) * rng.normal(size=len(turns)) * NOISE
        mv = np.maximum(0, LIT + z) - TIRE * tired if lit else np.zeros(len(turns))
        n = b.run(STEP * 1e3, eye.cells, eye(body.look()), np.r_[p.goal, turns], np.r_[np.broadcast_to(p.own(), len(p.goal)) + rest, mv])
        tired += (n[turns] / STEP / 100 - tired) * STEP / TAU
        now = np.array([sum(s * n[ix].mean() for ix, s in G["read"][side]) for side in ("left", "right")]) / STEP
        rate += (now - rate) * STEP / .05
        body.drive(.15, -GAIN * (rate[0] - rate[1]))
        p.step(n, 0.)
        d = g - body.d.qpos[:2]
        log.append([wrap(np.degrees(np.arctan2(d[1], d[0])) - body.heading()), np.hypot(*d)])
    log = np.array(log)
    half = log[len(log) // 2:]
    return dict(arm=arm, seed=seed, path=path, spin=spin, touch=float((half[:, 1] < .3).mean()), dist=float(half[:, 1].mean()),
                front=float((np.abs(log[50:, 0]) < 60).mean()), tries=float(np.mean(p.sizes)))


if __name__ == "__main__":
    import pandas as pd
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, seeds, paths = time.time(), *[[int(x) for x in a.split(",")] for a in sys.argv[1:3]]
    arms = sys.argv[3].split(",") if len(sys.argv) > 3 else ARMS
    OUT.mkdir(parents=True, exist_ok=True)
    ready("two")
    jobs = [(a, s, p, q, float(sys.argv[4]) if len(sys.argv) > 4 else 45.) for a in arms for s in seeds for p in paths for q in (0, 120, 240)]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=6) as pool:
        rows = []
        with open(OUT / f"{'_'.join(arms)}_{seeds[0]}_{seeds[-1]}.jsonl", "w") as file:             # every chase is kept as it ends
            for r in pool.imap_unordered(run, jobs):
                rows.append(r)
                print(json.dumps(r), file=file, flush=True)
    d = pd.DataFrame(rows)
    for k in ("touch", "dist", "front", "tries"):
        print(k, d.pivot_table(index="arm", columns="seed", values=k, margins=True).round(2).to_string())
    for k in ("path", "spin"):
        print("touch by", k, d.pivot_table(index="arm", columns=k, values="touch").round(2).to_string())
    print("runs over .5", d.assign(ok=d.touch > .5).groupby("arm").ok.agg(["sum", "size"]).to_string())
    print(round(time.time() - t), "s")
