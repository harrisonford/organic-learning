"""F24: a bench control for the car, not a proposal for any body: the hunts of saved cords with the drive's reverse switched off.
Nothing is learned. The runner is f19_caza's, untouched; this file only hands it a car whose back unit is not heard.

python -m experiments.fable.f24 NAME FROM "ARM BODY SEEDS [options of f19_caza]" ...      hunts in out/fable/f19/NAME
python -m experiments.fable.f19_caza tabla NAME
python -m experiments.fable.f24 lado NAME [NAME ...]       from the saved tracks: the speed along the heading with the prey on each side
"""
import multiprocessing as mp
import os
import sys
import time

import numpy as np

from experiments.lazo.world import STEP

from . import f19_caza

BACK = 1                                # the car's units: 0 drive forward, 1 drive back, 2 and 3 the two steering muscles
given = f19_caza.body


def body(kind):
    b = given(kind)
    act = b.act

    def forward_only(units):
        u = np.array(units, float)
        u[BACK] = 0.
        return act(u)
    b.act = forward_only
    return b


if __name__ == "__main__":
    if sys.argv[1] == "lado":
        for name in sys.argv[2:]:
            for p in sorted((f19_caza.OUT / name).glob("*.npz")):
                z = np.load(p)
                if "bear" not in z.files:
                    continue
                v, a, b = np.diff(z["pos"], axis=0) / STEP, np.radians(z["gaze"][:-1]), z["bear"][:-1]
                go = v[:, 0] * np.cos(a) + v[:, 1] * np.sin(a)
                side = (("left", (b > 10) & (b <= 135)), ("right", (b < -10) & (b >= -135)), ("ahead", np.abs(b) <= 10), ("behind", np.abs(b) > 135))
                print(f"{name:14s} {p.stem[:34]:34s} | " + " | ".join(f"{k}: {m.mean():.2f} of the time, {go[m].mean() if m.any() else 0:+.2f} m/s" for k, m in side))
        sys.exit()
    f19_caza.body = body
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name, source, jobs = time.time(), sys.argv[1], sys.argv[2], []
    for spec in sys.argv[3:]:
        arm, bod, seeds, *rest = spec.split()
        jobs += [{"name": name, "from": source, "arm": arm, "body": bod, "seed": int(s)} | {k: float(v) for k, v in (x.split("=") for x in rest)} for s in seeds.split(",")]
    f19_caza.ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap(f19_caza.hunt, jobs, chunksize=1):
            f19_caza.show(r)
    print(round(time.time() - t), "s")
