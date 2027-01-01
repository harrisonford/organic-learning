"""L117: does it keep the dot it is looking at? L113 measured the time spent on a dot, and a brain that leans to the left passes for one that chooses.
Here each life is run twice, and the robot starts looking at the left dot or at the right one. Who chooses stays where it started; who averages goes to the middle from
both; who leans ends in the same place from both. keeps: how far apart both runs end, in separations: 1 stays with each, 0 the start is forgotten.
Nothing learns. The arms that have a brain have the resting activity of walking.
eye: no brain (L113). walk: the eye of L113, which nobody can silence. soft, no25, no19: walk, no25 and no19 of L115, whose eye the brain can silence.
lived: the brain of that life of L99 after its four bodies, with its learned synapses and in the body it ended in, whose wheels turn the other way. The eye of walk.
python -m experiments.lazo.l117 eye,walk,lived,soft,no25,no19 SEEDS [seconds] [separations]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l35, l65, l68, l98, l113
from .l115 import Softly, cut
from .learn import Plastic
from .world import STEP, Motion, Rover, wrap

OUT, APART = Path("out/lazo/l117"), (80, 120)
G = l02.G


def ride(arm, seed, apart, start, seconds):
    """start: 1 looks at the left dot, -1 at the right one"""
    f, lc, name = G["fly"], G["lc"], 10000 * seed + apart + (start > 0)
    body, speed, out, rng = Rover(), np.zeros(2), [], np.random.default_rng(name)
    if arm == "eye":
        eye = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left")
    else:
        eye, q = l35.Eye(), Plastic(G["net"][0].twin(name), G["read"], lc, 0., 1, learn=False)
        p = l65.Rest(q)
        if arm.startswith("no"):
            cut(q.b, np.flatnonzero(f.type == "AOTU0" + arm[2:]), None)
        if arm == "lived":
            with np.load(f"out/lazo/l99/six_own_{seed}.npz") as z:
                q.put(z["m"][-1])
        world = q.b if arm in ("walk", "lived") else Softly(q.b, name)
    centre = l02.path(seed, seconds)
    for c in centre - centre[0] - start * apart / 2:
        for k, s in enumerate((1, -1)):
            a = np.radians(c + s * apart / 2)
            body.d.mocap_pos[k] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        x = eye(body.look())
        if arm == "eye":
            n = rng.poisson(x * 100 * STEP)
            now = np.array([n[eye.left].mean(), n[~eye.left].mean()]) / STEP
        else:
            n = world.run(STEP * 1e3, eye.cells, x, p.goal, p.own())
            now = np.array([sum(s * n[ix].mean() for ix, s in G["read"][k]) for k in ("left", "right")]) / STEP
        speed += (now - speed) * STEP / .05
        turn = (l113.EYE if arm == "eye" else l35.GAIN) * (speed[0] - speed[1])
        body.drive(0., -turn if arm == "lived" else turn)
        out.append((wrap(body.heading() - c), turn))
    return np.array(out, "f4")


def job(j):
    arm, seed, apart, seconds = j
    logs = np.array([ride(arm, seed, apart, s, seconds) for s in (1, -1)])
    np.save(OUT / f"{arm}_{seed}_{apart}", logs)
    return arm, seed, apart, logs[..., 0]


def ends(at, apart):
    """where each run is in its second half, in separations from the middle; and how long each stays nearer to the dot where it started"""
    late = at[:, at.shape[1] // 2:] / apart
    a, b = (float(np.median(x)) for x in late)
    return round(a - b, 2), round(a, 2), round(b, 2), [round(float((s * x > .25).mean()), 2) for s, x in zip((1, -1), late)]


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arms, seeds = time.time(), sys.argv[1].split(","), [int(s) for s in sys.argv[2].split(",")]
    seconds = float(sys.argv[3]) if len(sys.argv) > 3 else 40
    apart = [int(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 else APART
    OUT = OUT if seconds == 40 else OUT.with_name("l117_short")
    OUT.mkdir(parents=True, exist_ok=True)
    l113.two()
    l68.ready()
    l98.setup("steady")
    R = {}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=4) as pool:
        for arm, seed, s, at in pool.imap(job, [(a, s, d, seconds) for a in arms for d in apart for s in seeds], chunksize=1):
            r = ends(at, s)
            R.setdefault((arm, s), []).append(r[0])
            print(f"{arm} {seed} apart {s:>3} keeps {r[0]:>5}  from the left ends at {r[1]:>5}, from the right at {r[2]:>5}  time on its dot's side {r[3]}", flush=True)
    for (arm, s), v in R.items():
        print(f"{arm:5} apart {s}: keeps {np.mean(v):.2f}, over .6 in {sum(x > .6 for x in v)} of {len(v)}")
    print(round(time.time() - t), "s")
