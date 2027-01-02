"""L136: does the fly's learning centre learn by itself, in the robot, which of two things came with pain? Its own rule (centre.py), its own pain line (L135: LgAG3, six sensory cells of the legs), and its own map for where the
dopamine falls and for what the output cells then do to the body (L134). Nobody cuts a connection here.
A thing is a fifth of the seeing Kenyon cells (KCg-d) of the side where it shows, fired by programme: that plug is by hand (L135: the robot's eye does not reach them, the fly's own visual cells reach them weakly). Things A and B share no cell.
paired    thing A for 1.5 s, the pain line during its last second; 1 s later thing B alone. Six times, three on each side
unpaired  the pain line first, thing A 1.5 s after it ends, then thing B
none      the two things, no pain
plug      as paired, but the teacher is by hand: instead of the pain line, the dopamine cells that touch the output cells that steer (PPL103) fire by programme
Before and after, with the rule off: deg the robot turns toward each thing in a second, half of (shown on the left minus shown on the right), nothing to see. Cords of F03, inverted wheels, the 45 output cells awake (as L134).
python -m experiments.lazo.l136 FOLDER_OF_F03_LIVES [arms] [cords] [share of the KCg-d in a thing] [trials]; python -m experiments.lazo.l136 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l68, l88, l98, l123, l129
from .centre import Centre
from .learn import Plastic
from .world import STEP

G, OUT = l02.G, Path("out/lazo/l136")
PAIN, PLUG, TRIALS, SHARE = "LgAG3", "PPL103", 6, .2
OUTS = ("MBON11", "MBON04", "MBON27", "MBON32", "MBON35", "MBON26", "MBON29", "MBON30", "MBON33", "MBON20")
READ = OUTS + ("PPL101", "PPL102", "PPL103", "PPL107", "PAM", "KCg-d")
SIDES = ("left", "right")
steps = lambda seconds: round(seconds / STEP)


def show(b, rider, p, plan, n, centre=None, watch=()):
    """the robot for n steps with nothing to see. plan: (cells, first step, step after the last) fired by programme at 100 Hz. Returns its gaze, deg, and the Hz of every watched group in every step"""
    run, i, log = b.run, [0], []

    def both(ms, cells=(), hz=(), *q, **w):
        on = [c for c, a, z in plan if a <= i[0] < z]
        if on:
            more = np.concatenate(on)
            cells, hz = np.r_[cells, more], np.r_[hz, np.full(len(more), 100.)]
        got = run(ms, cells, hz, *q, **w)
        if centre is not None:
            centre.step(got)
        log.append([got[ix].mean() / STEP for ix in watch])
        i[0] += 1
        return got

    b.run = both
    try:
        x = rider.ride(b, np.zeros(n), 0., p.goal, l55.REST, hide=True)[0]
    finally:
        b.run = run
    return x, np.array(log)


def turn(b, rider, p, things, watch, reps):
    """deg toward each thing, and the Hz of the watched cells of its side while it shows"""
    a, z, deg, hz = steps(.4), steps(1.4), [], []
    for thing in things:
        g, h = [], []
        for _ in range(reps):
            for s in SIDES:
                b.rest()
                x, log = show(b, rider, p, [(thing[s], a, z)], z, watch=watch[s])
                g.append(x[-1] - x[a - 1])
                h.append(log[a + 5:].mean(0))
        g = np.reshape(g, (reps, 2))
        deg.append(float((g[:, 0] - g[:, 1]).mean() / 2))
        hz.append(np.mean(h, 0))
    return np.array(deg), np.array(hz)


def life(job):
    arm, seed, share, trials = job
    f, rider = G["fly"], l123.Rider(seed, True)
    l129.awake(seed, l88.RATE)
    b = G["net"][0].twin(7700 + seed)
    p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
    kinds, side = f.type.astype(str), f.side.astype(str)
    named = lambda t: np.char.startswith(kinds, t) if t == "PAM" else kinds == t
    rng, kc, things = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), [{}, {}]
    for s in SIDES:
        c = rng.permutation(kc[side[kc] == s])
        k = round(share * len(c))
        things[0][s], things[1][s] = np.sort(c[:k]), np.sort(c[k:2 * k])
    hurt = np.flatnonzero(kinds == (PLUG if arm == "plug" else PAIN))
    watch = {s: [np.flatnonzero(named(t) & (side == s)) for t in READ] for s in SIDES}
    centre, reps = Centre(b, kinds), 2 if trials == TRIALS else 1
    old = turn(b, rider, p, things, watch, reps)
    plan, t, when = [], 0., []
    for k in range(trials):
        s = SIDES[k % 2]
        if arm == "unpaired":
            plan += [(hurt, steps(t + .5), steps(t + 1.5)), (things[0][s], steps(t + 3.), steps(t + 4.5)), (things[1][s], steps(t + 5.5), steps(t + 7.))]
            when.append((steps(t + .5), steps(t + 1.5)))
            t += 11.
        else:
            plan += [(things[0][s], steps(t + .5), steps(t + 2.)), (things[1][s], steps(t + 3.), steps(t + 4.5))] + ([] if arm == "none" else [(hurt, steps(t + 1.), steps(t + 2.))])
            when.append((steps(t + 1.), steps(t + 2.)))
            t += 8.5
    b.rest()
    x, log = show(b, rider, p, plan, steps(t), centre, [np.flatnonzero(named(t)) for t in READ])
    centre.put()
    new = turn(b, rider, p, things, watch, reps)
    post = kinds[centre.mb][centre.post]
    kept = np.array([[centre.m[np.isin(centre.kc[centre.pre], np.r_[thing["left"], thing["right"]]) & (post == t)].mean() for t in OUTS] for thing in things])
    pain = np.mean([log[a + 5:z].mean(0) for a, z in when], 0)
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{arm}_{seed}.npz", old=old[0], new=new[0], old_hz=old[1], new_hz=new[1], kept=kept, pain=pain, log=log.astype("f4"), gaze=x.astype("f4"), plan=np.array([(a, z) for _, a, z in plan]), read=np.array(READ), outs=np.array(OUTS))
    return arm, seed, old, new, kept, pain


def table(arms, seeds):
    for arm in arms:
        z = [np.load(OUT / f"{arm}_{s}.npz") for s in seeds if (OUT / f"{arm}_{s}.npz").exists()]
        if not z:
            continue
        old, new, kept = np.array([q["old"] for q in z]), np.array([q["new"] for q in z]), np.mean([q["kept"] for q in z], 0)
        print(f"{arm:<8} {len(z)} cords | turn toward A before {old[:, 0].round()} after {new[:, 0].round()} change {np.mean(new[:, 0] - old[:, 0]):+.0f} | toward B before {old[:, 1].round()} after {new[:, 1].round()} change {np.mean(new[:, 1] - old[:, 1]):+.0f}")
        print("         what is left of what A says:", " ".join(f"{t} {v:.2f}" for t, v in zip(OUTS, kept[0])), "| of what B says:", " ".join(f"{t} {v:.2f}" for t, v in zip(OUTS, kept[1])))
        print("         Hz while it hurts:", " ".join(f"{t} {v:.0f}" for t, v in zip(READ, np.mean([q["pain"] for q in z], 0))))
        for name, k in (("A", 0), ("B", 1)):
            print(f"         Hz of its side while {name} shows, before > after:", " ".join(f"{t} {a:.0f}>{c:.0f}" for t, a, c in zip(READ, np.mean([q["old_hz"][k] for q in z], 0), np.mean([q["new_hz"][k] for q in z], 0))))


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    if sys.argv[1] == "table":
        sys.exit(table("paired,unpaired,none,plug".split(","), (21, 22, 23)))
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else "paired,unpaired,none,plug").split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    share, trials = float(sys.argv[4]) if len(sys.argv) > 4 else SHARE, int(sys.argv[5]) if len(sys.argv) > 5 else TRIALS
    if (share, trials) != (SHARE, TRIALS):
        OUT = Path(f"out/tmp/l136_{share}_{trials}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed, old, new, kept, pain in pool.imap_unordered(life, [(a, s, share, trials) for s in seeds for a in arms], chunksize=1):
            print(f"{arm:<8} cord {seed} | toward A {old[0][0]:+.0f} > {new[0][0]:+.0f} deg, toward B {old[0][1]:+.0f} > {new[0][1]:+.0f} | left of A on MBON11 {kept[0][0]:.2f} MBON32 {kept[0][3]:.2f} MBON27 {kept[0][2]:.2f}, of B on MBON11 {kept[1][0]:.2f} | {round(time.time() - t0)} s", flush=True)
    table(arms, seeds)
    print(round(time.time() - t0), "s")
