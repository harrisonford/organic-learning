"""F17 · A body where one muscle alone does nothing: a drive and a steering (auto.py). Does the rule of the blank cord still take the body,
and does it with premotor cells that twitch pairs of muscles together? The lives are those of f11.py (ten minutes asleep with the dot,
then exams awake); only the body and, in two arms, the cord's premotor cells change.

python -m experiments.fable.f17 f17 "sueno auto 1,2,3 do=exam,luz" "sueno auto_pares 1,2,3 do=exam,luz" ...
python -m experiments.fable.f17 tabla f17

bodies: auto          the car, the cord as always
        auto_rapido   the same, each unit twitching three times as often (as often as a muscle twitches in the arm with premotor cells)
        auto_pares    the car, the cord with premotor cells
        libre_pares   the free rover of F11, the cord with premotor cells
"""
import functools
import json
import multiprocessing as mp
import os
import sys
import time

import numpy as np

from . import cuerpo, f11
from .auto import Auto, Pares
from .cordon import EVERY
from .f01 import body as known
from .f01 import ready
from .f03 import Shared
from .f16_table import FLEES

BODIES = dict(auto=lambda: Auto(), auto_rapido=lambda: Auto(), auto_pares=lambda: Pares(Auto()), libre_pares=lambda: Pares(cuerpo.Body(kind="libre")))


def body(name):
    return BODIES[name]() if name in BODIES else known(name)


def life(job):
    f11.body = body                                              # each life is its own process
    if job["body"] == "auto_rapido":
        f11.Shared = functools.partial(Shared, every=EVERY / 3)
    return f11.life(job)


def table(name):
    rows = sorted((json.loads(p.read_text()) for p in (f11.OUT / name).glob("*.json")), key=lambda j: (j["body"], not j["brain"], j["seed"]))
    for j in rows:
        e, w = j["exam"], np.maximum(np.load(f11.OUT / name / f"{j['arm']}{'' if j['brain'] else '-ojo'}_{j['body']}_{j['seed']}.npz")["s"], 0)
        per = w.sum(1)
        print(f"{j['body']:12s}{'' if j['brain'] else ' NO BRAIN':9s} seed {j['seed']} | front {e['front']:.2f}, ahead {e['ahead']:.2f}, error {e['err']:3.0f} deg | went forward {e['forward']:+.2f} m of "
              f"{e['walked']:.2f} walked | contact by unit {np.round(per[:4], 2).tolist()}" + (f", by premotor cell {np.round(per[4:], 2).tolist()}, share on premotor cells {per[4:].sum() / per.sum():.2f}" if len(per) > 4 else ""))
        lt = j.get("light")
        if lt and j["brain"]:
            turn = {t: (lt[t + " left"]["turn"] - lt[t + " right"]["turn"]) / 2 for t in FLEES + ("LC10a", "LC10d")}
            print(f"    one side lit: of the 8 that flee, away (under -2 deg) {sum(turn[t] < -2 for t in FLEES)} | LC10a {turn['LC10a']:+.0f}, LC10d {turn['LC10d']:+.0f} deg | "
                  + ", ".join(f"{t} {turn[t]:+.0f}" for t in FLEES))


if __name__ == "__main__":
    if sys.argv[1] == "tabla":
        sys.exit(table(sys.argv[2]))
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name = time.time(), sys.argv[1]
    jobs = [j for spec in sys.argv[2:] for j in f11.parse(name, spec)]
    ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap(life, jobs, chunksize=1):
            f11.show(r)
    print(round(time.time() - t), "s")
