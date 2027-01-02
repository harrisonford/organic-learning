"""F43 · Does a stretch of life awake, hungry, with the rule on, take up the brain's hand? Cords that exist, lived on, then the tracking runs.

In F41 hunger gives the robot a hand to the right: it asks nothing with the ball 18 to 40 degrees to its left. The rule says that a contact
is favoured on the unit whose twitch quiets its cell. Awake and hungry, the ball or the prey sits to the left, the left eye's cells keep
firing, and a twitch to the left quiets them: their contacts on the units that turn left should grow until the standing error is small.
That is the fly of Heisenberg, Wolf and Brembs (2001), which brings a stripe to the front again under a changed coupling.

  part A   the three cords of F21 (seeds 1 to 3) as they were after the nest and after their 5 minutes awake in the hunt (both saved then)
  part B   the seven cords of F22 (91 to 97) lived on here: 5 minutes awake in the hunt, hungry as the hunt leaves them, twitching, rule on

python -m experiments.fable.f43 antes                                   copies F21's cords after the nest to out/fable/f19/f43_antes3
python -m experiments.fable.f43 vive f43 "91,92,... minutes=5"          part B's stretch awake; cords in out/fable/f19/f43
python -m experiments.fable.f26 NAME "SEEDS speed=60 hz=100 source=..." "SEEDS speed=60 hz=0 source=..."      the tracking runs
python -m experiments.fable.f43 tabla
"""
import json
import multiprocessing as mp
import os
import shutil
import sys
import time

import numpy as np

from .f01 import G, ready
from .f06 import own
from .f09 import Late
from .f17 import body
from .f18 import Hunt, walked
from .f19 import OUT, live, plugs
from .mano import report

A = (("A before, sated", "f43a_antes", False), ("A after 5 min awake, sated", "f43a_despues", False), ("A before, hungry", "f43a_antes", True), ("A after 5 min awake, hungry", "f43a_despues", True))
B = (("B before, sated", "f34_entero", False), ("B after 5 min awake, sated", "f43b_despues", False), ("B before, hungry", "f34_entero", True), ("B after 5 min awake, hungry", "f43b_despues", True))


def awake(job):
    j = dict(minutes=5., source="f22", arm="azucar") | job
    seed = j["seed"]
    old = json.loads((OUT / j["source"] / f"{j['arm']}_libre_{seed}.json").read_text())
    plug, dn, b, brain = plugs(j["arm"]), G["dn"], body("libre"), own(G["net"][0], 4300 + seed)
    cord = Late(len(dn), b.units, G["sign"][dn], 4300 + seed, old["eta"], tuple(range(1, int(old["branches"]) + 1)))
    cord.s[:] = np.load(OUT / j["source"] / f"{j['arm']}_libre_{seed}.npz")["s"]
    before = cord.w.sum(1)
    day = live(brain, b, cord, Hunt(6000 + seed), j["minutes"] * 60, True, True, True, plug, old["fill"])
    (OUT / j["name"]).mkdir(parents=True, exist_ok=True)
    np.savez_compressed(OUT / j["name"] / f"{j['arm']}_libre_{seed}", s=cord.s, dn=dn)
    j["day"] = dict(meals=int(day["meal"].sum()), walked=round(walked(day), 2), taste=round(float(day["taste"].mean()), 3), need=round(float(day["need"].mean()), 1),
                    contact_before=[round(float(x), 2) for x in before], contact_after=[round(float(x), 2) for x in cord.w.sum(1)])
    (OUT / j["name"] / f"{j['arm']}_libre_{seed}.json").write_text(json.dumps(j))
    return j


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    if sys.argv[1] == "tabla":
        report(A, 3)
        report(B, 7)
        for p in sorted((OUT / "f43").glob("*.json")):
            j = json.loads(p.read_text())
            print(f"cord {j['seed']} awake {j['minutes']:.0f} min: {j['day']['meals']} meals, walked {j['day']['walked']} m, mean need {j['day']['need']} Hz; contact on each unit {j['day']['contact_before']} -> {j['day']['contact_after']}")
        sys.exit()
    if sys.argv[1] == "antes":
        (OUT / "f43_antes3").mkdir(parents=True, exist_ok=True)
        for s in (1, 2, 3):
            shutil.copy(OUT / "f21" / f"azucar_libre_{s}_nido.npz", OUT / "f43_antes3" / f"azucar_libre_{s}.npz")
        sys.exit()
    t, name, jobs = time.time(), sys.argv[2], []
    for spec in sys.argv[3:]:
        seeds, *rest = spec.split()
        opt = {k: (v if k in ("source", "arm") else float(v)) for k, v in (x.split("=") for x in rest)}
        jobs += [dict(name=name, seed=int(s)) | opt for s in seeds.split(",")]
    ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap(awake, jobs, chunksize=1):
            print(f"cord {r['seed']} awake {r['minutes']:.0f} min: {r['day']}", flush=True)
    print(round(time.time() - t), "s")
