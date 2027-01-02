"""L153: everything on, and the body changes. In L152 one brain learns its body and which thing pays at once, from birth, in 64 episodes. In L151 the steering rule alone, following a dot that never goes
away, learned a pull, lost it, learned the opposite one and lost it, and one cord of three ended spinning after 40 minutes. Here the life of L152 goes on four times as long and the body changes under it:
64 episodes pulled, 64 free, 64 pulled the other way, 64 free. Both rules on at every step; nothing is reset and nobody tells it.
change   as said
outside  the same, and the steering rule cannot change what the steering cells say to each other: only what reaches them from outside (L151's looks: what it learns of the body sits between them, and
         there the cord that spins is latched)
short    only the first stage, with the rule of `outside`: L152's `all` life with that rule, to compare with it episode by episode
same     a control: the pull of the first stage stays for the 256 episodes
Looks at birth and after every stage, nothing learning: the dot alone and thing A, from both sides, 8 s, with no pull, the first pull and its opposite.
The map is repaired by hand as in L143 (`even`); the things are the drawn fifths of L136; the first 64 episodes are those of L152.
python -m experiments.lazo.l153 FOLDER_OF_F03_LIVES [arms] [cords] [episodes per stage]; python -m experiments.lazo.l153 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129, l132
from .centre import Centre
from .l136 import SHARE, SIDES, steps
from .l137 import PRIZE
from .l138 import NEAR, SECONDS, START
from .l142 import PULL, Robot
from .l152 import BLOCK, EPISODES, live
from .look_flight import evened

G, OUT = l02.G, Path("out/lazo/l153")
TRIED = (0, 1, -1)                                               # the pulls of the looks, in units of the cord's first pull
ARMS = dict(change=((1, 0, -1, 0), False), outside=((1, 0, -1, 0), True), short=((1,), True), same=((1, 1, 1, 1), False),
            back=((1, -1, 1), False), new=((0, -1, 1), False))                                                       # L156: back to a body it knew, and the same last two stages without having known it      # the pull of each stage; is the rule kept out of the synapses between steering cells


def looks(b, rider, goal, thing, pull):
    """pull (none, the first, its opposite) x what (dot alone, thing A) x side x step: the error, deg (+ = the dot is to the left). Nothing learns"""
    out = []
    for k in TRIED:
        for t in (None, thing):
            for s in (1, -1):
                r = Robot(b, rider, goal, k * pull)
                b.rest()
                out.append([r.step(s * START, t) for _ in range(steps(SECONDS))])
    return np.reshape(out, (len(TRIED), 2, 2, -1))


def life(job):
    arm, seed, episodes = job
    f, rider, pull = G["fly"], l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    kinds, side = f.type.astype(str), f.side.astype(str)
    evened(G["net"][0], kinds, side, "inout")                     # in this process only: every life is its own fork
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the steering rule on its searching brain: the only brain of this life
    stages, outside = ARMS[arm]
    if outside:
        steers = np.zeros(p.b.n, bool)
        steers[p.goal] = True
        p.eta = p.eta * ~steers[p.pre]                            # a synapse whose sender is itself a steering cell never changes
    rng, kc, things = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), [{}, {}]
    for s in SIDES:                                               # the same two things as in L136 to L152
        c = rng.permutation(kc[side[kc] == s])
        n = round(SHARE * len(c))
        things[0][s], things[1][s] = np.sort(c[:n]), np.sort(c[n:2 * n])
    rng, total = np.random.default_rng(140 + seed), episodes * len(stages)
    order = np.concatenate([rng.permutation([(0, 1), (1, -1), (0, -1), (1, 1)]) for _ in range(-(-total // 4))])[:total]
    centre = Centre(p.b, kinds, order=False)
    assert centre.b.w is p.b.w and not np.isin(centre.slot, p.slot).any()      # one set of synapses, and the two rules change different ones
    post, pre = kinds[centre.mb][centre.post], centre.kc[centre.pre]
    mine = [{s: np.isin(pre, t[s]) & (post == "MBON27") for s in SIDES} for t in things]
    tests, logs, kepts, steers = [looks(p.b, rider, p.goal, things[0], pull)], [], [], []
    for i, k in enumerate(stages):
        log, kept, steer = live(p, rider, centre, things, np.flatnonzero(kinds == PRIZE), order[i * episodes:(i + 1) * episodes], k * pull, mine)
        tests.append(looks(p.b, rider, p.goal, things[0], pull))
        logs.append(log), kepts.append(kept), steers.append(steer)
        OUT.mkdir(parents=True, exist_ok=True)                    # saved after every stage: a life cut short by the hour keeps what it lived
        np.savez(OUT / f"{arm}_{seed}.npz", tests=np.array(tests), log=np.array(logs), kept=np.array(kepts), steer=np.array(steers), pull=pull)
        print(f"{arm} cord {seed} stage {i + 1} | {line(np.array(tests), np.array(logs), np.array(kepts), np.array(steers), i)}", flush=True)
    return arm, seed


def line(tests, log, kept, steer, i):
    """stage i: arrivals by block, what is left of each thing on MBON27, the steering synapses, and the looks after it (and those at birth, for the first)"""
    m, sd = np.median(tests[..., steps(2.):], -1), tests[..., steps(2.):].std(-1)          # look x pull x what x side
    arr = lambda which: " ".join("+".join(str(int((t[:, 2] == t[:, 2]).sum())) for t in (b[(b[:, 0] == which) & (b[:, 1] == s)] for s in (1, -1))) for b in np.array_split(log[i], max(1, len(log[i]) // BLOCK)))
    show = lambda j: " || ".join(f"{n}: " + " ".join(f"{w} {m[j, k, q, 0]:+.0f}/{m[j, k, q, 1]:+.0f}" + ("*" if sd[j, k, q].max() >= 20 else "") for q, w in enumerate(("dot", "A"))) for k, n in enumerate(("no pull", "first", "opposite")))
    return ((f"born, where it holds them (left/right; * = not still) {show(0)} ||| " if i == 0 else "") +
            f"arrived from the left+right by block: at A {arr(0)} | at B {arr(1)} | left on MBON27: A {kept[i][-1][0][0]:.2f}/{kept[i][-1][0][1]:.2f} B {kept[i][-1][1][0]:.2f}/{kept[i][-1][1][1]:.2f} | "
            f"steering synapses moved 0.05 or more: {int((np.abs(steer[i][-1] - 1) >= .05).sum())}, largest {steer[i][-1].max():.2f} | after it {show(i + 1)}")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else "change").split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    if sys.argv[1] == "table":
        for arm in arms:
            for s in seeds:
                if (OUT / f"{arm}_{s}.npz").exists():
                    q = np.load(OUT / f"{arm}_{s}.npz")
                    for i in range(len(q["log"])):
                        print(f"{arm} cord {s} stage {i + 1} | {line(q['tests'], q['log'], q['kept'], q['steer'], i)}")
        sys.exit()
    episodes = int(sys.argv[4]) if len(sys.argv) > 4 else EPISODES
    if episodes != EPISODES:
        OUT = Path(f"out/tmp/l153_{episodes}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed in pool.imap_unordered(life, [(a, s, episodes) for s in seeds for a in arms], chunksize=1):
            print(f"{arm} cord {seed} done | {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
