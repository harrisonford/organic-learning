"""L15: half an hour of life in the inverted body, with attempts that shrink when it goes well."""
import os
import sys
import time
from pathlib import Path

import multiprocessing as mp

from . import l02, l05

if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t = time.time()
    l05.OUT = Path("out/lazo/l15")
    l05.OUT.mkdir(parents=True, exist_ok=True)
    l02.ready([0])
    jobs = [dict(arm="calm", seed=int(s), sign=-1, seconds=int(sys.argv[2]), calm=True) for s in sys.argv[1].split(",")]
    with mp.get_context("fork").Pool(7) as pool:
        for j in pool.imap_unordered(l05.life, jobs, chunksize=1):
            l05.show([j])
    print(round(time.time() - t), "s")
