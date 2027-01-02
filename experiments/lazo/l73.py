"""L73: one brain, one life. It is born in the inverted body and learns it; then the body starts to pull to one side at 180 deg/s, then to the other, then heals.
Nobody says so, nothing is reset and nothing is chosen between stages: the same rule goes on. The steering cells have the resting activity of walking all along
(L55, L69), the attempts are as big as its own signal says the target slips away (L52, L72), the rule hears the two AOTU025. Odd seeds are pulled left first.
own: hears its own cells. lent: the same life with the signal of the life two seeds on, wounded to the same sides.
Who tries: six (CB0757 and LAL124 take turns, L68), ten (and LAL125/LAL108, L65), program (CB0500 and DNae005 lit by a number of mine, L52).
Exam before the life and after every stage, nothing learns, no attempts: the clean minute without pull, with the first pull and with the second.
The lives and the exams go apart, to fit in an hour each: run own or lent, then exam or examlent, which reads the synapses left by every stage. Nothing of an exam touches the life.
python -m experiments.lazo.l73 own|lent|exam|examlent SEEDS six|ten|program [seconds per stage]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35, l48, l61, l65, l68
from .l37 import Burst
from .l45 import PULL, Hurt
from .learn import SIZE

OUT, PATH = Path("out/lazo/l73"), 262
G, STAGES = l02.G, ("inverted", "pulled", "other side", "healed")
READY = dict(six=l68.ready, ten=l65.ready, program=lambda: l48.ready("two"))


def pulls(seed):
    first = PULL if seed % 2 else -PULL
    return 0., first, -first, 0.


def exam(job):
    """born and after each stage: the clean minute without pull, with the first and with the second"""
    arm, seed, who, _ = job
    l35.Rover, arm, base = Hurt, "lent" if arm == "examlent" else "own", G["net"][0].twin(seed)     # one process per life
    with np.load(OUT / f"{who}_{arm}_{seed}.npz") as z:
        M = [np.ones_like(z["m"][0]), *z["m"]]
    know = []
    for m in M:
        know.append([])
        for Hurt.pull in pulls(seed)[:3]:
            know[-1].append(l65.clean(base, m, PATH))
    np.savez(OUT / f"{who}_{arm}_{seed}_know", know=know)
    return arm, seed, know


def life(job):
    arm, seed, who, seconds = job
    l35.Rover, base, lent = Hurt, G["net"][0].twin(seed), None  # one process per life
    if who == "program":
        p = l61.rule(base, 7300 + seed, 300., np.ones(1, "f4"))
    else:
        p = l65.rule(base, 7300 + seed, 300., "uneasy")
    if arm == "lent":
        with np.load(OUT / f"{who}_own_{seed + 2 if seed < 46 else 88 - seed}.npz") as z:
            lent = z["used"]

        def step(n, consequence):                               # as in L57
            Burst.step(p, n, consequence)
            p.sizes.append(p.size() / SIZE)
        p.step = step
    errs, heard, M = [], [], []
    for k, Hurt.pull in enumerate(pulls(seed)):
        err, used, _, _ = l35.ride(p.b, 7300 + 100 * k + seed, seconds, -1, p, None if lent is None else lent[k], pivot=True)
        errs.append(err), heard.append(used), M.append(p.m.copy())
        sizes = np.array(p.sizes, "f4").reshape(k + 1, -1)
        np.savez(OUT / f"{who}_{arm}_{seed}", err=errs, used=heard, sizes=sizes, m=M, pulls=pulls(seed))
    part = lambda x: [round(float(y.mean()), 2) for y in np.array_split(x, 5)]
    return arm, seed, [part(np.abs(e) < 60) for e in errs], [part(s) for s in sizes]


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm, who, seconds = time.time(), sys.argv[1], sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else 600
    OUT.mkdir(parents=True, exist_ok=True)
    READY[who]()
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        jobs = [(arm, int(s), who, seconds) for s in sys.argv[2].split(",")]
        for arm, seed, *r in pool.imap_unordered(exam if arm.startswith("exam") else life, jobs, chunksize=1):
            print(f"{who} {arm} life {seed}" + (f"  exam without pull, first, second: born {r[0][0]}" if len(r) == 1 else ""))
            for k, name in enumerate(STAGES):
                print(f"    {name:<10} " + (f"exam {r[0][k + 1]}" if len(r) == 1 else f"in front by fifths {r[0][k]}  attempts {r[1][k]}"), flush=True)
    print(round(time.time() - t), "s")
