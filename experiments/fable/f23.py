"""F23: the five taste classes of the fly's map that F19e left out. The runner, the protocol and the measures are F19's, untouched;
this file only names the other classes, so that the mouth can be wired to them, and holds what each class does on the bench.

python -m experiments.fable.f23 NAME "ARM BODY SEEDS [options of f19]" ...     lives, as f19 runs them, in out/fable/f19/NAME
python -m experiments.fable.f19 tabla NAME                                    their table
python -m experiments.fable.f23 dosis NAME [NAME ...]                         the push of every life against what its taste does on the bench
"""
import json
import multiprocessing as mp
import os
import sys
import time

import numpy as np

from . import f19
from .cordon import FULL

NEW = dict(faringe="accessory_pharyngeal_nerve_sensory_group1", savtv="SA_VTV_pro_meso_meta", glutamato="glutamate", aversivo="putative_aversive", dulcesal="sugar/low_salt")
# bench of 2027-01-01 (python -m experiments.fable.dulce otros CL210): what is left of the firing of the 89 output cells the walking command
# fires when the taste is on too, how many of them fall under half, and the Hz the taste fires in all the output cells when it is on alone
BENCH = dict(clavija=(.04, 87, 399), atractivo=(.18, 76, 910), azucar=(.36, 70, 1247), faringe=(.36, 69, 1936), dulcesal=(.70, 14, 470), sal=(.72, 43, 1103),
             aversivo=(.80, 0, 113), glutamato=(.91, 1, 0), agua=(.97, 0, 263), amargo=(.99, 0, 138), savtv=(1.10, 28, 1608))
SKIP = {("f19e", "clavija")}            # the arm that ran by my mistake with 148 cells (see F19e.md); the arm as written is in f19e_73


def push(folder, j):
    """hunger alone through the cord, forward minus back: as f19 stores it, or from the saved cord for the lives of before it was stored"""
    if "push" in j:
        return j["push"]["net"]
    z, v, c = np.load("out/fable/sentidos/dulce_CL210.npz"), np.load("out/fable/sentidos/visual.npz", allow_pickle=True), np.load(folder / f"{j['arm']}_{j['body']}_{j['seed']}.npz")
    w = np.maximum(0, c["s"])
    u = (w.sum(0) if w.ndim == 3 else w) @ (z["alone"] * v["sign"] / FULL)
    return float(u[0] + u[2] - u[1] - u[3])


if __name__ == "__main__":
    f19.TASTE.update(NEW)
    if sys.argv[1] == "dosis":
        from scipy.stats import spearmanr
        rows = []
        for name in sys.argv[2:]:
            for p in sorted((f19.OUT / name).glob("*.json")):
                j = json.loads(p.read_text())
                if j["brain"] and j["body"] == "libre" and j["arm"] in BENCH and (name, j["arm"]) not in SKIP and not j.get("cap") and not j.get("awake"):
                    rows.append((j["arm"], j["seed"], push(f19.OUT / name, j), j["hunt"]["meals"]))
        print("taste      | left of the walking command | cut of 89 | Hz the taste fires alone | push, each life | mean | meals")
        for arm in sorted({r[0] for r in rows}, key=lambda a: BENCH[a][0]):
            g = sorted(r for r in rows if r[0] == arm)
            print(f"{arm:10s} | {BENCH[arm][0]:.2f} | {BENCH[arm][1]:2d} | {BENCH[arm][2]:4d} | " + " ".join(f"{r[2]:+.2f}" for r in g) + f" | {np.mean([r[2] for r in g]):+.2f} | "
                  + " ".join(str(r[3]) for r in g))
        p = [r[2] for r in rows]
        for what, x in (("what the taste cuts (1 - left)", [1 - BENCH[r[0]][0] for r in rows]), ("how many of the 89 fall under half", [BENCH[r[0]][1] for r in rows]),
                        ("the Hz the taste fires alone", [BENCH[r[0]][2] for r in rows])):
            r = spearmanr(x, p)
            print(f"rank correlation of the push with {what}, {len(rows)} lives: {r.statistic:+.3f} (p {r.pvalue:.2g})")
        sys.exit()
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name = time.time(), sys.argv[1]
    jobs = []
    for spec in sys.argv[2:]:
        arm, bod, seeds, *rest = spec.split()
        jobs += [dict(name=name, arm=arm, body=bod, seed=int(s)) | {k: float(v) for k, v in (x.split("=") for x in rest)} for s in seeds.split(",")]
    f19.ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap(f19.life, jobs, chunksize=1):
            f19.show(r)
    print(round(time.time() - t), "s")
