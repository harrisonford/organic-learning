"""L17: a life changes body and changes back. Each stage starts with the synapses that the one before left, 15 minutes, calm rule of L06.
back: the lives of L15 (30 minutes in the inverted body) get the normal body. again: those get the inverted one once more.
first: newborn brains in the normal body. new: those get the inverted one for the first time, same paths and attempts as again.
python -m experiments.lazo.l17 back|again|first|new SEEDS [seconds], or table SEEDS"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02
from .l05 import episode
from .learn import Plastic
from .world import STEP

OUT = Path("out/lazo/l17")
G = l02.G
FROM = dict(back="out/lazo/l15/calm_0_{}.npz", again="out/lazo/l17/back_{}.npz", first="", new="out/lazo/l17/first_{}.npz")
BODY = dict(back=1, first=1, again=-1, new=-1)
PATH = dict(back=600, first=600, again=700, new=700)


def when(err, level=.9, span=60):
    """s until the target has been in front 90 % of a whole minute; the length of the stage if never"""
    n = round(span / STEP)
    run = np.convolve(np.abs(err) < 60, np.ones(n) / n, "valid")
    hit = np.flatnonzero(run >= level)
    return float((hit[0] + n) * STEP) if len(hit) else len(err) * STEP


def told(name, err):
    f, n = np.abs(err) < 60, round(60 / STEP)
    at = when(err)
    return f"{name:9s} first minute {f[:n].mean():.2f}  last five {f[-5 * n:].mean():.2f}  90 % " + (f"at {at:4.0f} s" if at < len(err) * STEP else "never")


def stage(job):
    name, seed, seconds = job
    brain = G["net"][0].twin(PATH[name] + seed)
    p = Plastic(brain, G["read"], G["lc"], 300., PATH[name] + seed, calm=True)
    if FROM[name]:
        with np.load(FROM[name].format(seed)) as z:
            p.m = z["m"].astype(p.m.dtype)
        p.put()
    err, _ = episode(brain, p, PATH[name] + seed, seconds, BODY[name])
    np.savez(OUT / f"{name}_{seed}{'' if seconds == 900 else '_short'}", err=err, m=p.m, snaps=np.array(p.snaps, "f4"), where=np.array(p.where, "f4"))
    return seed, told(name, err)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    what, seeds = sys.argv[1], [int(s) for s in sys.argv[2].split(",")]
    if what == "table":
        for s in seeds:
            for name in ("L15", "back", "again", "first", "new"):
                f = Path(FROM["back"].format(s)) if name == "L15" else OUT / f"{name}_{s}.npz"
                if f.exists():
                    print(s, told(name, np.load(f)["err"]))
        sys.exit()
    OUT.mkdir(parents=True, exist_ok=True)
    t = time.time()
    l02.ready([0])
    with mp.get_context("fork").Pool(7) as pool:
        for seed, text in pool.imap_unordered(stage, [(what, s, float(sys.argv[3]) if len(sys.argv) > 3 else 900) for s in seeds], chunksize=1):
            print(seed, text, flush=True)
    print(round(time.time() - t), "s")
