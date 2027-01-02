"""A look, nothing learns: does the map's complaint still speak when the thing moves slowly in the eye? look_says moved the dot at 30 and 90 deg/s. In a life the thing drifts more slowly than that
while the robot holds it against a pull, and a still thing seen from a body that advances would slide at about 13 deg/s at 40 deg (the ideas line's H42). The same look, slower.
crawl   the dot crosses the eye at 13 deg/s, no pull
creep   at 5 deg/s, no pull
Read as in look_says, by place (bins of 15 deg) and by way (coming, leaving), beside what the same cells fired at 30 deg/s.
python -m experiments.lazo.look_crawl FOLDER_OF_F03_LIVES [cords] [share of the seconds]; python -m experiments.lazo.look_crawl table [cords]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l98, l129, look_says
from .look_says import FIELD, life, sides

G = l02.G
look_says.ARMS = ARMS = dict(crawl=(13., 0, 74.), creep=(5., 0, 96.))       # in this process and its forks: deg/s of the dot in the eye, no pull, seconds (two turns of the sweep, one turn)
look_says.OUT = OUT = Path("out/lazo/look_crawl")
KINDS, FAST = ("TuTuAa", "AOTU041", "LC10a", "AOTU019", "AOTU025"), Path("out/lazo/look_says")


def show(q, seed):
    fast = np.load(FAST / f"{seed}.npz") if (FAST / f"{seed}.npz").exists() else None
    out = {}
    for kind in KINDS:
        same = sides(q, (kind,))[0]
        ref = sides(fast, (kind,))[0][0] if fast is not None else None          # the arm `slow` of look_says: 30 deg/s
        for j, arm in enumerate(ARMS):
            d = (same[j, 0] - same[j, 1])[FIELD]
            says, less = int((d >= 1.).sum()), int((same[j, 0][FIELD] < ref[0][FIELD]).sum()) if ref is not None else -1
            out[kind, arm] = says, less
            print(f"cord {seed} {kind:<8} {arm:<5} | of that side, leaving/coming by place from -120 to +120: " + " ".join(f"{a:.0f}/{b:.0f}" for a, b in zip(same[j, 0], same[j, 1]))
                  + f" | says it is leaving (1 spike/s or more apart) in {says} of 14 | fires less than at 30 deg/s in {less} of 14"
                  + (f" | leaving, as a share of 30 deg/s: {np.median(same[j, 0][FIELD] / np.maximum(ref[0][FIELD], 1e-9)):.2f}" if ref is not None else ""))
    return out


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0 = time.time()
    seeds = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "21,22,23").split(",")]
    share = float(sys.argv[3]) if len(sys.argv) > 3 else 1.
    if sys.argv[1] != "table":
        G["folder"] = sys.argv[1]
        if share != 1:
            look_says.OUT = OUT = Path(f"out/tmp/look_crawl_{share}")
        l68.ready()
        l98.setup("steady")
        G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
        with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
            for seed in pool.imap_unordered(life, [(s, share) for s in seeds], chunksize=1):
                print(f"cord {seed} done | {round(time.time() - t0)} s", flush=True)
    got = {s: show(np.load(OUT / f"{s}.npz"), s) for s in seeds if (OUT / f"{s}.npz").exists()}
    for arm in ARMS:
        print(f"\n{arm}: TuTuAa says it in {[v['TuTuAa', arm][0] for v in got.values()]} of 14 bins, fires less than at 30 deg/s in {[v['TuTuAa', arm][1] for v in got.values()]} | "
              f"AOTU019 says it in {[v['AOTU019', arm][0] for v in got.values()]} | LC10a in {[v['LC10a', arm][0] for v in got.values()]}")
    print(round(time.time() - t0), "s")
