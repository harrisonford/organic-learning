"""How hard each brain asks to turn with the target at each angle, in the state it drives in. The body is held, so it is no exam: the ball goes past the whole eye at 75 deg/s and .35 m,
both ways, and the real eye sees it (look_eyes_awake lights LC10a alone, by hand). Turns are those of the inverted body, + = left; az + = target to the left.
If a body pulls with P deg/s, holding the target needs an angle where the brain asks for -P. So the curve says, with no exam, which pulls a brain could drive:
from -(the most it asks with the target to the left) to -(the most it asks with the target to the right).
Each curve is kept in out/lazo/curve as stage_life_noise. look.sh -m experiments.lazo.look_curve SEEDS pattern stages [passes each way] [noise seed] [folder]"""
import multiprocessing as mp
import os
import sys
from pathlib import Path

import numpy as np

from . import l02, l35, l65, l68, l80
from .l11 import GAIN
from .learn import Plastic
from .world import STEP, Rover

OUT = Path("out/lazo/curve", *sys.argv[6:7])                   # other brains in a folder of their own, or look_band would mix them
G, PASSES, NOISE = l02.G, int(sys.argv[4]) if len(sys.argv) > 4 else 3, int(sys.argv[5]) if len(sys.argv) > 5 else 91
SPEED, FAR, BIN = 75., .35, 15.
EDGES = np.arange(-97.5, 98, BIN)


def go(job):
    s, k = job
    b, eye, body = G["net"][0].twin(NOISE), l35.Eye(), Rover()
    p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
    if k >= 0:
        with np.load(sys.argv[2].format(s)) as z:
            p.put(z["m"][k])
    b.__class__ = l65.Lit
    b.light(NOISE)
    ten, az, turn, rate = p.goal, [], [], np.zeros(2)
    rest, sweep = l80.rest(ten), np.arange(-130, 130, SPEED * STEP)
    for a in np.concatenate([sweep, sweep[::-1]] * PASSES):
        body.place(a, FAR)
        body.mj.mj_forward(body.model, body.d)
        n = b.run(STEP * 1e3, eye.cells, eye(body.look()), ten, rest)
        now = np.array([sum(w * n[ix].mean() for ix, w in G["read"][q]) for q in ("left", "right")]) / STEP
        rate += (now - rate) * STEP / .05                       # as in l61.meet
        az.append(a), turn.append(-GAIN * (rate[0] - rate[1]))
    az, turn = np.array(az), np.array(turn)
    return s, k, [float(turn[(az >= i) & (az < i + BIN)].mean()) for i in EDGES[:-1]]


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    l68.ready()
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = [(int(s), k) for k in map(int, sys.argv[3].split(",")) for s in sys.argv[1].split(",")]
    mid = (EDGES[:-1] + BIN / 2).astype(int)
    print("target at      ", *(f"{a:+5d}" for a in mid))
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 2)), maxtasksperchild=4) as q:
        for s, k, y in q.imap(go, jobs, chunksize=1):
            np.save(OUT / f"{k}_{s}_{NOISE}", y)
            left, right = max(y[i] for i, a in enumerate(mid) if a > 0), min(y[i] for i, a in enumerate(mid) if a < 0)
            print("born           " if k < 0 else f"life {s} stage {k + 1}", *(f"{v:+5.0f}" for v in y), f"  could drive pulls from {-left:+.0f} to {-right:+.0f}", flush=True)
