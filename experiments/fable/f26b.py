"""F26b · Which part of what hunger does to following is the brain's and which is the cord's? Nothing learns: saved cords, free rover.

The runs of F26 again (f26.follow, untouched), with one more arm: hunger PASTED. The walking command stays silent in the brain, and the
firing that hunger alone gives the output cells on the bench (out/fable/sentidos/dulce_CL210.npz, `alone`) is added to them after the
brain. The cord gets the same push, but the eye and hunger never meet inside the brain. A bench control: no animal does this.

Read from the traces at the same place of the ball: the turn the cord asks TOWARDS the ball while it is 10 to 30 degrees off the heading.

python -m experiments.fable.f26b NAME "SEEDS [paste=1 + the options of f26]" ...
python -m experiments.fable.f26b tabla NAME [NAME ...]
"""
import json
import multiprocessing as mp
import os
import sys
import time

import numpy as np

from experiments.lazo.world import STEP

from . import f26
from .f01 import G, ready
from .f11 import Eye
from .f19 import AHEAD, OUT, SETS

NEAR, OFF = 10., 30.


class Paste:
    """a brain whose output cells also get a fixed firing, added after it"""
    def __init__(self, brain, dn, hz):
        self.brain, self.dn, self.add = brain, dn, hz * STEP

    def run(self, ms, cells, rates):
        n = np.asarray(self.brain.run(ms, cells, rates), float).copy()
        n[self.dn] += self.add
        return n


def follow(job):
    if not job.get("brain", 1):                               # no brain (after PR 39): the cord hears the eye, hunger and taste cells themselves
        G["dn"] = np.load(OUT / job.get("source", "f19c") / f"{job.get('arm', 'azucar')}_libre_{job['seed']}.npz")["dn"]
        f26.own = lambda net, seed: Eye(G["fly"].n, seed)
        job = job | dict(state="sin")                         # only names the file
    if job.get("paste"):
        real, alone = f26.own, np.load(SETS)["alone"]
        f26.own = lambda net, seed: Paste(real(net, seed), G["dn"], alone)
        job = job | dict(state="pegado")                      # only names the file: no cell type has this name, so no cell fires for it
    return f26.follow(job)


def towards(path):
    z = np.load(path)
    bear, ask = z["bear"], z["ask"]
    m = (np.abs(bear) >= NEAR) & (np.abs(bear) <= OFF)
    side = [float((ask[m & (bear > 0)]).mean()) if (m & (bear > 0)).sum() > 20 else float("nan"), float((-ask[m & (bear < 0)]).mean()) if (m & (bear < 0)).sum() > 20 else float("nan")]
    return float(np.nanmean(side)), side, float(m.mean()), float(ask.mean()), float((np.abs(bear) < AHEAD).mean()), float(np.median(bear))


if __name__ == "__main__":
    if sys.argv[1] == "tabla":
        rows = []
        for name in sys.argv[2:]:
            for p in sorted((OUT / name).glob("*.npz")):
                j = json.loads(p.with_suffix(".json").read_text())
                rows.append((j, towards(p)))
        key = lambda j: "pasted hunger" if j.get("paste") else (f"hunger {j['hz']:.0f} Hz" if j["hz"] else "sated") + (" no brain" if not j.get("brain", 1) else f" + {j['state']}" if j["state"] else "")
        rows.sort(key=lambda r: (r[0]["speed"], key(r[0]), r[0]["seed"]))
        base = {(j["seed"], j["speed"], j.get("source", "f19c"), j.get("brain", 1)): t[0] for j, t in rows if key(j).startswith("sated") and (not j["state"] or j["state"] == "sin")}
        print("ball deg/s | condition | cord | turn asked towards a ball 10-30 deg off (ball on the left, on the right) | against sated | time the ball is there | mean turn asked (+ left) | ball ahead")
        for j, (t, side, share, lean, ahead, offset) in rows:
            b = base.get((j["seed"], j["speed"], j.get("source", "f19c"), j.get("brain", 1)))
            print(f"{j['speed']:3.0f} | {key(j):24s} | {j['seed']:2d} | {t:+.3f} ({side[0]:+.3f}, {side[1]:+.3f}) | {t / b if b else float('nan'):5.2f} | {share:.2f} | {lean:+.3f} | {ahead:.2f} | ball at {offset:+5.1f} deg (median)")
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
            f26.show(r)
    print(round(time.time() - t), "s")
