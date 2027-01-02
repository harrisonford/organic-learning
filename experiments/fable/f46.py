"""F46 · Is the car a matter of patience? The cords of F21 lived on awake, hungry, twitching, with the rule on: two hours instead of minutes.

Every life of the car so far was 10 minutes of nest and 5 to 15 awake. In F10 the body that answers late needed up to 90 minutes of a slower
rule to follow. Here nothing is changed but the length of the life. The rover of F21 lives on too: does a hunter that works stay one?

  stages   from F21 (5 minutes awake): +15 -> 20, +30 -> 50, +60 -> 110 minutes awake, each a new day (other places, other draw of the brain)
  after each stage, the three-minute hunt of always, nothing learning (f19_caza)

python -m experiments.fable.f46 vive NAME "SEEDS minutes=15 source=f21 body=auto day=1"      cords in out/fable/f19/NAME
python -m experiments.fable.f46 tabla
"""
import json
import multiprocessing as mp
import os
import sys
import time

import numpy as np

from .f01 import G, ready
from .f06 import own
from .f09 import Late
from .f17 import body
from .f18 import Hunt, walked
from .f19 import OUT, live, plugs

STAGES = (("f21", 5), ("f46_20", 20), ("f46_50", 50), ("f46_110", 110))


def awake(job):
    j = dict(minutes=15., source="f21", arm="azucar", body="auto", day=1.) | job
    seed, tag = j["seed"], f"{j['arm']}_{j['body']}_{j['seed']}"
    old = json.loads((OUT / j["source"] / f"{tag}.json").read_text())
    draw = 4600 + 100 * int(j["day"]) + seed
    plug, dn, b, brain = plugs(j["arm"]), G["dn"], body(j["body"]), own(G["net"][0], draw)
    cord = Late(len(dn), b.units, G["sign"][dn], draw, old["eta"], tuple(range(1, int(old["branches"]) + 1)))
    cord.s[:] = np.load(OUT / j["source"] / f"{tag}.npz")["s"]
    before = cord.w.sum(1)
    day = live(brain, b, cord, Hunt(6000 + 100 * int(j["day"]) + seed), j["minutes"] * 60, True, True, True, plug, old["fill"])
    (OUT / j["name"]).mkdir(parents=True, exist_ok=True)
    np.savez_compressed(OUT / j["name"] / tag, s=cord.s, dn=dn)
    j |= dict(eta=old["eta"], branches=old["branches"], fill=old["fill"],
              day_lived=dict(meals=int(day["meal"].sum()), walked=round(walked(day), 2), taste=round(float(day["taste"].mean()), 3), need=round(float(day["need"].mean()), 1),
                             contact_before=[round(float(x), 2) for x in before], contact_after=[round(float(x), 2) for x in cord.w.sum(1)]))
    (OUT / j["name"] / f"{tag}.json").write_text(json.dumps(j))
    return j


def table():
    print("body seed | awake min: meals in the 3-minute hunt, walked m, toward the prey | ... ; then, for each stage lived here: meals during the stage, contact per unit after it")
    for bod in ("auto", "libre"):
        for seed in (1, 2, 3):
            row, lived = [], []
            for name, mins in STAGES:
                if name == "f21":
                    p = OUT / "f21" / f"azucar_{bod}_{seed}.json"
                    h = json.loads(p.read_text())["hunt"] if p.exists() else None
                else:
                    p = OUT / name.replace("f46_", "f46h_") / f"azucar_{bod}_{seed}.json"
                    g = sorted((OUT / name.replace("f46_", "f46h_")).glob(f"azucar_{bod}_{seed}*.json"))
                    h = json.loads(g[0].read_text())["hunt"] if g else None
                    q = OUT / name / f"azucar_{bod}_{seed}.json"
                    if q.exists():
                        d = json.loads(q.read_text())["day_lived"]
                        lived.append(f"{mins}: {d['meals']} meals, {d['contact_after']}")
                row.append(f"{mins}: {h['meals']:2d}, {h['walked']:5.1f}, {h['toward']:.2f}" if h else f"{mins}: -")
            print(f"{bod:5s} {seed} | " + " | ".join(row) + " || " + " ; ".join(lived))


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    if sys.argv[1] == "tabla":
        table()
        sys.exit()
    t, name, jobs = time.time(), sys.argv[2], []
    for spec in sys.argv[3:]:
        seeds, *rest = spec.split()
        opt = {k: (v if k in ("source", "arm", "body") else float(v)) for k, v in (x.split("=") for x in rest)}
        jobs += [dict(name=name, seed=int(s)) | opt for s in seeds.split(",")]
    ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap(awake, jobs, chunksize=1):
            print(r["name"], r["body"], r["seed"], r["day_lived"], flush=True)
    print(round(time.time() - t), "s")
