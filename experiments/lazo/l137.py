"""L137: the robot is born avoiding any thing its learning centre sees (L136). Does it learn to stop avoiding the one that came with a prize, and does it keep that while it learns another?
The rule is the fly's (centre.py) and so are the map for where dopamine falls and the way from the output cells to the body. Two plugs are by hand: a thing is a fifth of the seeing Kenyon cells (KCg-d) of the side where it shows,
and the prize is the dopamine cells that touch most the output cell that turns the robot away (PAM01 onto MBON27, by the map's contacts), fired by programme: no line of the body or the head fires them in this model (L135).
prize     thing A for 1.5 s, the prize during its last second; 1 s later thing B alone. Six times, three on each side
unprize   the prize first, thing A 1.5 s after it ends, then thing B
both      as prize, and then six more times with the prize on thing B and thing A alone
Before, and after each part, with the rule off: deg the robot turns toward each thing in a second, half of (shown on the left minus shown on the right), nothing to see. Cords of F03, inverted wheels, the 45 output cells awake.
python -m experiments.lazo.l137 FOLDER_OF_F03_LIVES [arms] [cords] [share of the KCg-d in a thing] [trials]; python -m experiments.lazo.l137 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129
from .centre import Centre
from .l136 import OUTS, SHARE, SIDES, TRIALS, show, steps, turn
from .learn import Plastic

G, OUT = l02.G, Path("out/lazo/l137")
PRIZE, REPS = "PAM01", 3
READ = OUTS + ("PPL101", "PPL103", "PAM01", "PAM08", "PAM", "KCg-d")
PARTS = dict(prize=(("paired", 0),), unprize=(("unpaired", 0),), both=(("paired", 0), ("paired", 1)))


def teach(b, rider, p, centre, taught, alone, teacher, order, trials, watch):
    """trials in a row, the rule on. Returns the Hz of the watched cells while the teacher fires"""
    plan, t, when = [], 0., []
    for k in range(trials):
        s = SIDES[k % 2]
        if order == "unpaired":
            plan += [(teacher, steps(t + .5), steps(t + 1.5)), (taught[s], steps(t + 3.), steps(t + 4.5)), (alone[s], steps(t + 5.5), steps(t + 7.))]
            when.append((steps(t + .5), steps(t + 1.5)))
            t += 11.
        else:
            plan += [(taught[s], steps(t + .5), steps(t + 2.)), (teacher, steps(t + 1.), steps(t + 2.)), (alone[s], steps(t + 3.), steps(t + 4.5))]
            when.append((steps(t + 1.), steps(t + 2.)))
            t += 8.5
    b.rest()
    log = show(b, rider, p, plan, steps(t), centre, watch)[1]
    centre.put()
    return np.mean([log[a + 5:z].mean(0) for a, z in when], 0)


def life(job):
    arm, seed, share, trials = job
    f, rider = G["fly"], l123.Rider(seed, True)
    l129.awake(seed, l88.RATE)
    b = G["net"][0].twin(7700 + seed)
    p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
    kinds, side = f.type.astype(str), f.side.astype(str)
    named = lambda t: np.char.startswith(kinds, t) if t == "PAM" else kinds == t
    rng, kc, things = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), [{}, {}]
    for s in SIDES:                                               # the same two things as in L136
        c = rng.permutation(kc[side[kc] == s])
        k = round(share * len(c))
        things[0][s], things[1][s] = np.sort(c[:k]), np.sort(c[k:2 * k])
    watch = {s: [np.flatnonzero(named(t) & (side == s)) for t in READ] for s in SIDES}
    centre, reps = Centre(b, kinds), REPS if trials == TRIALS else 1
    post, mine = kinds[centre.mb][centre.post], [np.isin(centre.kc[centre.pre], np.r_[thing["left"], thing["right"]]) for thing in things]
    tests, kept, fired = [turn(b, rider, p, things, watch, reps)], [], []
    for order, k in PARTS[arm]:
        fired.append(teach(b, rider, p, centre, things[k], things[1 - k], np.flatnonzero(kinds == PRIZE), order, trials, [np.flatnonzero(named(t)) for t in READ]))
        tests.append(turn(b, rider, p, things, watch, reps))
        kept.append([[centre.m[own & (post == t)].mean() if (own & (post == t)).any() else np.nan for t in OUTS] for own in mine])
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{arm}_{seed}.npz", turn=[t[0] for t in tests], hz=[t[1] for t in tests], kept=kept, fired=fired, read=np.array(READ), outs=np.array(OUTS))
    return arm, seed, np.array([t[0] for t in tests]), np.array(kept)


def table(arms, seeds):
    for arm in arms:
        z = [np.load(OUT / f"{arm}_{s}.npz") for s in seeds if (OUT / f"{arm}_{s}.npz").exists()]
        if not z:
            continue
        T, K, H = np.array([q["turn"] for q in z]), np.mean([q["kept"] for q in z], 0), np.mean([q["hz"] for q in z], 0)       # cords x tests x things
        print(f"{arm:<8} {len(z)} cords | toward A, test by test:", " > ".join(str(T[:, k, 0].round().astype(int).tolist()) for k in range(T.shape[1])), "| toward B:", " > ".join(str(T[:, k, 1].round().astype(int).tolist()) for k in range(T.shape[1])))
        for k in range(len(K)):
            print(f"         after part {k + 1}, what is left of what A says:", " ".join(f"{t} {v:.2f}" for t, v in zip(OUTS, K[k][0])), "| of what B says:", " ".join(f"{t} {v:.2f}" for t, v in zip(OUTS, K[k][1])))
            print(f"         Hz while the prize fires, part {k + 1}:", " ".join(f"{t} {v:.0f}" for t, v in zip(READ, np.mean([q["fired"][k] for q in z], 0))))
        for name, k in (("A", 0), ("B", 1)):
            print(f"         Hz of its side while {name} shows, test by test:", " ".join(f"{t} " + ">".join(f"{H[j][k][i]:.0f}" for j in range(len(H))) for i, t in enumerate(READ)))


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    if sys.argv[1] == "table":
        sys.exit(table(PARTS, (21, 22, 23)))
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else "prize,unprize,both").split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    share, trials = float(sys.argv[4]) if len(sys.argv) > 4 else SHARE, int(sys.argv[5]) if len(sys.argv) > 5 else TRIALS
    if (share, trials) != (SHARE, TRIALS):
        OUT = Path(f"out/tmp/l137_{share}_{trials}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed, T, K in pool.imap_unordered(life, [(a, s, share, trials) for s in seeds for a in arms], chunksize=1):
            print(f"{arm:<8} cord {seed} | toward A {' > '.join(f'{x:+.0f}' for x in T[:, 0])} deg, toward B {' > '.join(f'{x:+.0f}' for x in T[:, 1])} | left of A on MBON27 {' '.join(f'{k[0][2]:.2f}' for k in K)}, of B on MBON27 {' '.join(f'{k[1][2]:.2f}' for k in K)} | {round(time.time() - t0)} s", flush=True)
    table(arms, seeds)
    print(round(time.time() - t0), "s")
