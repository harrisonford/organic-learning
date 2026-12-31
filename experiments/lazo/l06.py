"""L06: does what was learned last? Longer lives, with attempts of constant size or attempts that shrink when it goes well."""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

from . import l02, l05

ARMS = {"constant": dict(calm=False), "calm": dict(calm=True)}


def main(seeds, seconds=900):
    t = time.time()
    l05.OUT = Path("out/lazo/l06")
    l05.OUT.mkdir(parents=True, exist_ok=True)
    l02.ready([0])
    jobs = [dict(arm=a, seed=s, sign=-1, seconds=seconds) | k for s in seeds for a, k in ARMS.items()]
    with mp.get_context("fork").Pool(min(7, len(jobs))) as pool:
        for j in pool.imap_unordered(l05.life, jobs, chunksize=1):
            l05.show([j])
            print("   command every 2 min", j["along"], flush=True)
    print(round(time.time() - t), "s")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    main([int(a) for a in sys.argv[1:]])
