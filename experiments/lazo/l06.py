"""L06: does what was learned last? Longer lives, with attempts of constant size or attempts that shrink when it goes well."""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l05

ARMS = {"constant": dict(calm=False), "calm": dict(calm=True), "yoked": dict(calm=False)}


def main(arm, seeds, seconds=900):
    """yoked: the consequences that another constant life got. Run constant first"""
    t = time.time()
    l05.OUT = Path("out/lazo/l06")
    l05.OUT.mkdir(parents=True, exist_ok=True)
    l02.ready([0])
    jobs = [dict(arm=arm, seed=s, sign=-1, seconds=seconds) | ARMS[arm] for s in seeds]
    if arm == "yoked":
        for i, j in enumerate(jobs):
            with np.load(l05.OUT / f"constant_0_{seeds[(i + 1) % len(seeds)]}.npz") as z:
                j["slips"] = z["used"].astype(float)
    with mp.get_context("fork").Pool(7) as pool:
        for j in pool.imap_unordered(l05.life, jobs, chunksize=1):
            l05.show([j])
            print("   command every 2 min", j["along"], flush=True)
    print(round(time.time() - t), "s")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    main(sys.argv[1], [int(a) for a in sys.argv[2:]])
