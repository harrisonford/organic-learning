"""A look, nothing learns and no body: is a cell's brake its own echo? In L170 each cell kept the fluctuation that less of its own brake follows, and the number moved where the body had no lesson
(`late`) and went to its limit. The map gives AOTU019 as a cell that brakes. If firing more changes the brake a cell receives through the brain alone, the rule raises or lowers its number with
no body: the ideas line's point (its H46). Here the sweep of look_ownbrake at 30 deg/s with no pull: the dot is held at a place of the eye, so what the eye sees does not depend on what the
body does. One cycle with nothing added, then one with 5 mV of own current on each of the four numbered cells in turn (AOTU019 and AOTU025, left and right). Read: the brake each cell receives
(mV/s) and its firing, with and without the current, its own and its twin's.
python -m experiments.lazo.look_echo FOLDER_OF_F03_LIVES [cords] [cycles]; python -m experiments.lazo.look_echo table [cords]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l68, l88, l98, l123, l129, l132
from .l142 import Robot
from .l161 import KINDS
from .look_ownbrake import SIDES, inputs
from .look_says import SPAN
from .world import STEP

G, OUT = l02.G, Path("out/lazo/look_echo")
SPEED, ADDED = 30., 5.                                            # deg/s of the sweep (look_ownbrake's slow one); mV of own current added to one cell


def life(job):
    seed, cycles = job
    f, rider = G["fly"], l123.Rider(seed, True)
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the searching brain of the lives; here it neither learns nor fluctuates
    who = np.concatenate([f.pick(t, s) for t in KINDS for s in SIDES])
    heard = [(src, np.abs(p.b.w[slot]) * (p.b.w[slot] < 0)) for src, slot, _ in G["heard"]]
    x = (SPEED * STEP * np.arange(round(cycles * 4 * SPAN / SPEED / STEP))) % (4 * SPAN)
    place = np.where(x < 2 * SPAN, x - SPAN, 3 * SPAN - x)        # from -120 to 120 and back; + = the dot is to the left
    brake, fired = np.zeros((len(who) + 1, len(who))), np.zeros((len(who) + 1, len(who)))
    for j in range(len(who) + 1):                                 # nothing added, then each cell in turn
        lift = np.zeros(len(who))
        if j:
            lift[j - 1] = ADDED
        r = Robot(p.b, rider, p.goal, 0.)
        p.b.rest()
        for i in range(len(x)):
            a = np.radians(r.body.gaze() + place[i])
            r.body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
            n = p.b.run(STEP * 1e3, r.eye.cells, r.eye(r.body.look()), np.r_[r.goal, who], np.r_[np.broadcast_to(l55.REST, len(r.goal)), lift])
            r.now += (n[rider.dn] / STEP - r.now) * STEP / .05
            r.body.act(np.maximum(0, rider.w @ (r.now * rider.sign)))
            brake[j] += [n[src] @ w for src, w in heard]
            fired[j] += n[who]
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{seed}.npz", brake=brake / len(x) / STEP, fired=fired / len(x) / STEP)
    return seed


def show(seed):
    q = np.load(OUT / f"{seed}.npz")
    b, n = q["brake"], q["fired"]
    names = [f"{t} {s}" for t in KINDS for s in SIDES]
    print(f"cord {seed} | with 5 mV of its own, each cell: " + " | ".join(
        f"{name}: fires {n[0, k]:.0f} > {n[k + 1, k]:.0f}/s, its brake {b[0, k]:.0f} > {b[k + 1, k]:.0f} mV/s ({(b[k + 1, k] / b[0, k] - 1) * 100:+.1f} %), its twin's brake {b[0, k ^ 1]:.0f} > {b[k + 1, k ^ 1]:.0f} ({(b[k + 1, k ^ 1] / b[0, k ^ 1] - 1) * 100:+.1f} %)"
        for k, name in enumerate(names)), flush=True)
    return np.array([b[k + 1, k] / b[0, k] - 1 for k in range(len(names))]), np.array([b[k + 1, k ^ 1] / b[0, k ^ 1] - 1 for k in range(len(names))])


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0 = time.time()
    seeds = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "21,22,23").split(",")]
    if sys.argv[1] != "table":
        G["folder"], cycles = sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 1.
        if cycles != 1.:
            OUT = Path(f"out/tmp/look_echo_{cycles:g}")
        l68.ready()
        l98.setup("steady")
        G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
        f = G["fly"]
        G["heard"] = inputs(G["net"][0], f.type.astype(str), np.concatenate([f.pick(t, s) for t in KINDS for s in SIDES]))      # once, before the fork
        with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 1)), maxtasksperchild=1) as pool:
            for s in pool.imap_unordered(life, [(s, cycles) for s in seeds], chunksize=1):
                print(f"cord {s} done | {round(time.time() - t0)} s", flush=True)
    got = [show(s) for s in seeds if (OUT / f"{s}.npz").exists()]
    if got:
        own, twin = np.mean([g[0] for g in got], 0), np.mean([g[1] for g in got], 0)
        print("mean of the cords, change of its own brake: " + " | ".join(f"{t} {s} {own[2 * i + j] * 100:+.1f} %" for i, t in enumerate(KINDS) for j, s in enumerate(SIDES))
              + " || of its twin's: " + " | ".join(f"{t} {s} {twin[2 * i + j] * 100:+.1f} %" for i, t in enumerate(KINDS) for j, s in enumerate(SIDES)))
    print(round(time.time() - t0), "s")
