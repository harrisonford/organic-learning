"""A replay of how a long life starts to spin: is it the rule still learning, or the brain it had by then? In L151 the cord 22 follows well for five minutes of its last stage (no pull) and then the dot
is held further and further to one side until it is lost and the robot spins. Here that stage is lived again from the synapses saved at its start (after the opposite pull), ten minutes, no pull:
on    the steering rule learns, as in the life
off   the rule does not learn; its search stays
each on the life's own path of the dot and on two other paths. The noise is not the life's (it had run half an hour by then), so `on` on its own path is a second draw of the same stage, not a copy.
Per minute: share of the time with the dot in front (under 20 deg), where it is held (median), share beyond 60 deg, full turns; and the steering synapses are saved every minute.
python -m experiments.lazo.look_onset FOLDER_OF_F03_LIVES [cord] [stage whose start is replayed, 1 to 4]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129, l132
from .l136 import steps
from .l142 import PULL, Robot
from .l151 import STAGES

G, OUT, SECONDS = l02.G, Path("out/lazo/look_onset"), 600.


def life(job):
    arm, k, seed, stage = job
    rider, pull = l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)
    p.m[:] = np.load(f"out/lazo/l151/{seed}.npz")["steer"][stage - 1]      # the synapses that stage started from
    p.put()
    p.eta *= arm == "on"
    r, errs, steer = Robot(p.b, rider, p.goal, STAGES[stage - 1] * pull), [], [p.m.copy()]
    for i, a in enumerate(l02.path(13200 + 1000 * (stage - 1) + seed + 100 * k, SECONDS)):      # k = 0: the path of the life
        errs.append(r.step(a, rule=p))
        if (i + 1) % steps(60.) == 0:
            steer.append(p.m.copy())
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{seed}_{stage}_{arm}_{k}.npz", errs=np.array(errs), steer=np.array(steer))
    return arm, k, np.array(errs), np.array(steer)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    seed, stage = int(sys.argv[2]) if len(sys.argv) > 2 else 22, int(sys.argv[3]) if len(sys.argv) > 3 else 4
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, k, errs, steer in pool.imap_unordered(life, [(a, k, seed, stage) for k in range(3) for a in ("on", "off")], chunksize=1):
            per, turns = np.array_split(errs, 10), np.abs(np.diff(np.unwrap(np.radians(errs))[::steps(60.) - 1][:11])) / (2 * np.pi)
            print(f"cord {seed} stage {stage} | {arm:<3} path {k} | per minute, in front: {' '.join(f'{(np.abs(x) < 20).mean():.2f}' for x in per)} | held at: {' '.join(f'{np.median(x):+.0f}' for x in per)} | "
                  f"beyond 60 deg: {' '.join(f'{(np.abs(x) > 60).mean():.2f}' for x in per)} | turns: {' '.join(f'{v:.0f}' for v in turns)} | "
                  f"synapses 0.05 or more from the start: {' '.join(str(int((np.abs(s - steer[0]) >= .05).sum())) for s in steer[1:])} | {round(time.time() - t0)} s", flush=True)
