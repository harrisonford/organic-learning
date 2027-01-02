"""L167: a body that changes little by little. In L163 the life with things and a prize was lived with no hand knob and the rule of L161 on the four cells of the two pursuit roads. Each life
learned one pull and not the other: where the pull took the thing out of the eye there was nothing for the cell to keep (its rule keeps the fluctuation that seeing more follows), and what it had
learned under one pull lowered the cell of the other side. A body seldom changes at once: it grows, wears, heals. Here the life of L163 `cells` (same cords, things, order of episodes and
fluctuations) is lived with every change of the pull coming in steps: in the first half of each stage the pull walks from the one before to the new one in four steps of 8 episodes (a quarter,
half, three quarters, all the way); the second half is lived at the new pull, so its arrivals compare with L163's.
slow      the pull of each stage arrives in four steps
The same life with the pull changed at once is L163 `cells`. Looks at birth and after every stage, nothing learning and no fluctuation, as in L163.
python -m experiments.lazo.l167 FOLDER_OF_F03_LIVES [arms] [cords] [episodes per stage]; python -m experiments.lazo.l167 table"""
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
from .l140 import EATS, HOLD, PAUSE
from .l142 import PULL, Robot
from .l152 import BLOCK, EPISODES
from .l153 import line, looks
from .l161 import KINDS, Cells
from .l163 import STAGES, numbered
from .look_flight import evened
from .world import STEP

G, OUT = l02.G, Path("out/lazo/l167")
ARMS = dict(slow=4)                                               # steps in which the pull of a stage arrives, over the first half of the stage


def walk(before, new, episodes, n):
    """the pull of every episode of a stage, in units of the cord's pull: the first half walks from `before` to `new` in n steps, the second half is at `new`"""
    k = np.minimum(np.arange(episodes) // max(1, episodes // (2 * n)) + 1, n) / n
    return before + (new - before) * k


def live(p, rider, centre, things, prize, order, pulls, mine):
    """l152.live, with the pull of each episode given (deg/s): the same robot through the stage, its pull set before every episode"""
    r, none, log, kept, steer = Robot(p.b, rider, p.goal, pulls[0]), np.zeros(0, int), [], [], []
    p.b.rest()
    for k, (which, side) in enumerate(order):
        r.body.pull = pulls[k]
        at, held, front, took, err = r.body.gaze() + side * START, 0, 0, np.nan, []
        for i in range(steps(SECONDS)):
            err.append(r.step(at, things[which], none, centre, p))
            near = abs(err[-1]) < NEAR
            held, front = (held + 1) * near, front + near
            if held >= steps(HOLD):
                took = (i + 1) * STEP
                break
        if took == took:                                          # it arrived: the thing stays a second, with the prize if it is thing A
            for _ in range(steps(EATS)):
                r.step(at, things[which], prize if which == 0 else none, centre, p)
        for _ in range(steps(PAUSE)):
            r.step(None, None, none, centre, p)
        log.append((which, side, took, front / (i + 1), float(np.median(err[-steps(1.):]))))
        if (k + 1) % BLOCK == 0 or k + 1 == len(order):
            kept.append([[float(centre.m[own[s]].mean()) for s in SIDES] for own in mine])
            steer.append(p.m.copy())
    return np.array(log), np.array(kept), np.array(steer)


def life(job):
    arm, seed, episodes = job
    f, rider, pull = G["fly"], l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    kinds, side, b = f.type.astype(str), f.side.astype(str), G["net"][0]
    evened(b, kinds, side, "inout")                               # in this process only: every life is its own fork
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the steering rule on its searching brain: the only brain of this life
    who = np.concatenate([f.pick(t, s) for t in KINDS for s in ("left", "right")])
    assert len(who) == 2 * len(KINDS), len(who)
    num = Cells(who, 161 + seed, p.eta)                           # as in L163: the steering rule's own rate, the same fluctuations
    p.eta *= 0                                                    # the steering rule does not learn; its search stays
    Robot.step = numbered(num)                                    # in this process only: every robot of this life carries the four numbers
    rng, kc, things = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), [{}, {}]
    for s in SIDES:                                               # the same two things as in L136 to L163
        c = rng.permutation(kc[side[kc] == s])
        n = round(SHARE * len(c))
        things[0][s], things[1][s] = np.sort(c[:n]), np.sort(c[n:2 * n])
    rng, total = np.random.default_rng(140 + seed), episodes * len(STAGES)
    order = np.concatenate([rng.permutation([(0, 1), (1, -1), (0, -1), (1, 1)]) for _ in range(-(-total // 4))])[:total]     # the episodes of L156
    centre = Centre(p.b, kinds, order=False)
    assert centre.b.w is p.b.w and not np.isin(centre.slot, p.slot).any()      # one set of synapses, and the two rules change different ones
    post, pre = kinds[centre.mb][centre.post], centre.kc[centre.pre]
    mine = [{s: np.isin(pre, t[s]) & (post == "MBON27") for s in SIDES} for t in things]
    tests, logs, kepts, steers, nums, walked = [looks(p.b, rider, p.goal, things[0], pull)], [], [], [], [num.lift.copy(), num.lift.copy()], []
    for i, k in enumerate(STAGES):
        units = walk(STAGES[i - 1] if i else 0., k, episodes, ARMS[arm])
        log, kept, steer = live(p, rider, centre, things, np.flatnonzero(kinds == PRIZE), order[i * episodes:(i + 1) * episodes], units * pull, mine)
        tests.append(looks(p.b, rider, p.goal, things[0], pull))
        logs.append(log), kepts.append(kept), steers.append(steer), nums.append(num.lift.copy()), walked.append(units * pull)
        OUT.mkdir(parents=True, exist_ok=True)                    # saved after every stage: a life cut short by the hour keeps what it lived
        np.savez(OUT / f"{arm}_{seed}.npz", tests=np.array(tests), log=np.array(logs), kept=np.array(kepts), steer=np.array(steers), pull=pull, nums=np.array(nums), pulls=np.array(walked))
        print(f"{arm} cord {seed} stage {i + 1} | pull by eighth of the stage: {' '.join(f'{v:+.0f}' for v in (units * pull)[::max(1, episodes // 8)])} | "
              f"{line(np.array(tests), np.array(logs), np.array(kepts), np.array(steers), i)} | own current, mV (left/right), at birth and after each stage: "
              + " | ".join(f"{t} " + " > ".join(f"{q[2 * j]:+.1f}/{q[2 * j + 1]:+.1f}" for q in nums[1:]) for j, t in enumerate(KINDS)), flush=True)
    return arm, seed


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0 = time.time()
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(ARMS)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    if sys.argv[1] == "table":
        for arm in arms:
            for s in seeds:
                if (OUT / f"{arm}_{s}.npz").exists():
                    q = np.load(OUT / f"{arm}_{s}.npz")
                    for i in range(len(q["log"])):
                        print(f"{arm} cord {s} stage {i + 1} | {line(q['tests'], q['log'], q['kept'], q['steer'], i)} | own current after it: {np.round(q['nums'][i + 2], 1)}")
        sys.exit()
    G["folder"], episodes = sys.argv[1], int(sys.argv[4]) if len(sys.argv) > 4 else EPISODES
    if episodes != EPISODES:
        OUT = Path(f"out/tmp/l167_{episodes}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed in pool.imap_unordered(life, [(a, s, episodes) for s in seeds for a in arms], chunksize=1):
            print(f"{arm} cord {seed} done | {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
