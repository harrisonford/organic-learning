"""L139: the prize of L137 with the fly's whole rule (centre.py, order=True): dopamine with or just after a thing weakens what that thing says; dopamine just BEFORE a thing strengthens it, and one pairing in one order
turns back the other (Handler et al. 2019, https://doi.org/10.1016/j.cell.2019.05.040). With the whole rule, is what was learned about thing A kept when thing B is learned next?
The robot, the two things and the prize by hand are those of L137 (six trials, three on each side; before and after each part, the rule off, deg the robot turns toward each thing in a second).
prize     thing A with the prize; thing B appears 1 s after the prize ends
both      as prize, and then the prize on thing B, with thing A 1 s after it ends
apart     as both, but in both parts the thing without prize appears 5 s after the prize ends
half      as both, with the half rule of L137 (the same numbers as L137, to compare)
relief    the teacher is the dopamine that touches the output cells that pull toward (PPL103, by hand, as in L136 plug): thing A with it, thing B 1 s after it ends
python -m experiments.lazo.l139 FOLDER_OF_F03_LIVES [arms] [cords] [share of the KCg-d in a thing] [trials]; python -m experiments.lazo.l139 table"""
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

G, OUT = l02.G, Path("out/lazo/l139")
REPS = 3
READ = OUTS + ("PPL103", "PAM01", "PAM", "KCg-d")
ARMS = dict(prize=("PAM01", True, 1., 1), both=("PAM01", True, 1., 2), apart=("PAM01", True, 5., 2), half=("PAM01", False, 1., 2), relief=("PPL103", True, 1., 1))       # teacher, whole rule, s after it ends, parts


def teach(b, rider, p, centre, taught, alone, teacher, gap, trials, watch):
    """trials in a row, the rule on: the taught thing for 1.5 s with the teacher in its last second, the other thing `gap` s after the teacher ends. Returns the Hz of the watched cells while the teacher fires"""
    plan, t, when = [], 0., []
    for k in range(trials):
        s = SIDES[k % 2]
        plan += [(taught[s], steps(t + .5), steps(t + 2.)), (teacher, steps(t + 1.), steps(t + 2.)), (alone[s], steps(t + 2. + gap), steps(t + 3.5 + gap))]
        when.append((steps(t + 1.), steps(t + 2.)))
        t += 7.5 + gap                                            # the next teacher comes 5 s after this other thing is gone
    b.rest()
    log = show(b, rider, p, plan, steps(t), centre, watch)[1]
    centre.put()
    return np.mean([log[a + 5:z].mean(0) for a, z in when], 0)


def life(job):
    arm, seed, share, trials = job
    teacher, whole, gap, parts = ARMS[arm]
    f, rider = G["fly"], l123.Rider(seed, True)
    l129.awake(seed, l88.RATE)
    b = G["net"][0].twin(7700 + seed)
    p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
    kinds, side = f.type.astype(str), f.side.astype(str)
    named = lambda t: np.char.startswith(kinds, t) if t == "PAM" else kinds == t
    rng, kc, things = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), [{}, {}]
    for s in SIDES:                                               # the same two things as in L136 and L137
        c = rng.permutation(kc[side[kc] == s])
        k = round(share * len(c))
        things[0][s], things[1][s] = np.sort(c[:k]), np.sort(c[k:2 * k])
    watch = {s: [np.flatnonzero(named(t) & (side == s)) for t in READ] for s in SIDES}
    centre, reps = Centre(b, kinds, order=whole), REPS if trials == TRIALS else 1
    post, mine = kinds[centre.mb][centre.post], [np.isin(centre.kc[centre.pre], np.r_[thing["left"], thing["right"]]) for thing in things]
    tests, kept, fired = [turn(b, rider, p, things, watch, reps)], [], []
    for k in range(parts):
        centre.x[:], centre.y[:] = 0., 0.                         # the tests took longer than any mark lasts
        fired.append(teach(b, rider, p, centre, things[k], things[1 - k], np.flatnonzero(kinds == teacher), gap, trials, [np.flatnonzero(named(t)) for t in READ]))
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
        print(f"{arm:<7} {len(z)} cords | toward A, test by test:", " > ".join(str(T[:, k, 0].round().astype(int).tolist()) for k in range(T.shape[1])), "| toward B:", " > ".join(str(T[:, k, 1].round().astype(int).tolist()) for k in range(T.shape[1])))
        for k in range(len(K)):
            print(f"        after part {k + 1}, what A says, times what it said at birth:", " ".join(f"{t} {v:.2f}" for t, v in zip(OUTS, K[k][0])), "| what B says:", " ".join(f"{t} {v:.2f}" for t, v in zip(OUTS, K[k][1])))
        for name, k in (("A", 0), ("B", 1)):
            print(f"        Hz of its side while {name} shows, test by test:", " ".join(f"{t} " + ">".join(f"{H[j][k][i]:.0f}" for j in range(len(H))) for i, t in enumerate(READ)))


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    if sys.argv[1] == "table":
        sys.exit(table(ARMS, (21, 22, 23)))
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(ARMS)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    share, trials = float(sys.argv[4]) if len(sys.argv) > 4 else SHARE, int(sys.argv[5]) if len(sys.argv) > 5 else TRIALS
    if (share, trials) != (SHARE, TRIALS):
        OUT = Path(f"out/tmp/l139_{share}_{trials}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed, T, K in pool.imap_unordered(life, [(a, s, share, trials) for s in seeds for a in arms], chunksize=1):
            i = OUTS.index("MBON32" if arm == "relief" else "MBON27")
            print(f"{arm:<7} cord {seed} | toward A {' > '.join(f'{x:+.0f}' for x in T[:, 0])} deg, toward B {' > '.join(f'{x:+.0f}' for x in T[:, 1])} | {OUTS[i]}: A says x{' x'.join(f'{k[0][i]:.2f}' for k in K)}, B says x{' x'.join(f'{k[1][i]:.2f}' for k in K)} | {round(time.time() - t0)} s", flush=True)
    table(arms, seeds)
    print(round(time.time() - t0), "s")
