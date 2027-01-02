"""F44 · Is hunger's hand what keeps the car from its prey? Hunts of saved car cords with hunger on its four right cells only.
Nothing learns. A bench control to test an explanation, not a proposal for any body or mechanism.

In F24 the car turned right when the prey was on its right and did not turn when it was on its left. In F41 and F42 hunger gives this brain
a hand to the right that is in the map, and hunger on the four right CL210 cells alone gives twice the eye's gain almost without a hand.

python -m experiments.fable.f44 NAME FROM "ARM BODY SEEDS [reverse=0 only=right, and the options of f19_caza]" ...      hunts in out/fable/f19/NAME
python -m experiments.fable.f44 tabla NAME [NAME ...]
"""
import json
import multiprocessing as mp
import os
import sys
import time

import numpy as np

from experiments.lazo.world import STEP, wrap

from . import f19_caza, f24
from .f06 import own
from .f42 import Some, silent

given = f19_caza.body


def hunt(job):
    f19_caza.body = f24.body if not job.get("reverse", 1) else given
    f19_caza.own = (lambda net, seed: Some(own(net, seed), silent(job))) if job.get("only") else own
    return f19_caza.hunt(job)


def table(names):
    print("hunt | meals | walked m | toward the prey | prey on the left: share of the time, turn deg/s (+ left) | prey on the right: share, turn deg/s")
    for name in names:
        for p in sorted((f19_caza.OUT / name).glob("*.json")):
            j, z = json.loads(p.read_text()), np.load(p.with_suffix(".npz"))
            turn, b = wrap(np.diff(z["gaze"])) / STEP, z["bear"][:-1]
            left, right = (b > 10) & (b <= 135), (b < -10) & (b >= -135)
            print(f"{name:14s} {j['arm']} {j['body']} {j['seed']} | {j['hunt']['meals']:3d} | {j['hunt']['walked']:6.1f} | {j['hunt']['toward']:.2f} | "
                  f"{left.mean():.2f}, {turn[left].mean() if left.any() else 0:+6.1f} | {right.mean():.2f}, {turn[right].mean() if right.any() else 0:+6.1f}")


if __name__ == "__main__":
    if sys.argv[1] == "tabla":
        table(sys.argv[2:])
        sys.exit()
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name, source, jobs = time.time(), sys.argv[1], sys.argv[2], []
    for spec in sys.argv[3:]:
        arm, bod, seeds, *rest = spec.split()
        jobs += [{"name": name, "from": source, "arm": arm, "body": bod, "seed": int(s)} | {k: (v if k == "only" else float(v)) for k, v in (x.split("=") for x in rest)} for s in seeds.split(",")]
    f19_caza.ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap(hunt, jobs, chunksize=1):
            f19_caza.show(r)
    print(round(time.time() - t), "s")
