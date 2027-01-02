"""L163: the number of a cell, in the life with things and a prize. In L158 everything AOTU019 says, times 3 by hand, made a changing body cost nothing, with no body rule. In L161 a free body that
follows a dot raised by itself the own current of the two AOTU019 cells (the rule of learn.py put on the cell: the current fluctuates and keeps the fluctuation that seeing more follows). Here the life
of L158 (two things, a prize at thing A; the cord's pull, its opposite, the first again; 64 episodes each) is lived with no hand knob and with that rule on the four cells of the two pursuit roads,
0 mV at birth. The steering rule does not learn (its search stays); the learning centre learns as always.
cells     from birth
played    after ten minutes of free play with a dot that wanders (the life `free` of L161, here in this life's map), which leaves the cells with the numbers of that play
L158's `alone` is the same life with the hand knob and no rule on the cells; L152's `still` has neither.
Looks at birth (and after the play) and after every stage, nothing learning and no fluctuation, as in L153.
python -m experiments.lazo.l163 FOLDER_OF_F03_LIVES [arms] [cords] [episodes per stage]; python -m experiments.lazo.l163 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l55, l68, l88, l98, l123, l129, l132
from .centre import Centre
from .l136 import SHARE, SIDES, steps
from .l137 import PRIZE
from .l142 import LONG, PULL, Robot
from .l152 import EPISODES, live
from .l153 import line, looks
from .l161 import KINDS, Cells, robot
from .learn import MET
from .look_flight import evened
from .world import STEP, wrap

G, OUT = l02.G, Path("out/lazo/l163")
STAGES = (1, -1, 1)
ARMS = dict(cells=0., played=LONG)                                # s of free play before the life


def numbered(num):
    """Robot.step of l142 with the cells of `num` held by their own current. With a rule (in the life) the current fluctuates and learns; without one (in the looks) it is only held"""
    def step(self, at, thing=None, fire=(), centre=None, rule=None):
        a = np.radians(0. if at is None else at)
        self.body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), -5. if at is None else .17]
        cells, hz = [self.eye.cells], [self.eye(self.body.look())]
        seen = min(1., self.eye.near.seen / MET)
        if thing is not None and at is not None and seen > 0:
            left = float(np.clip(.5 + wrap(at - self.body.gaze()) / 10., 0., 1.))      # in front, within 5 deg, both sides share it
            cells += [thing["left"], thing["right"]]
            hz += [np.full(len(thing["left"]), self.rate * seen * left), np.full(len(thing["right"]), self.rate * seen * (1. - left))]
        if len(fire):
            cells, hz = cells + [fire], hz + [np.full(len(fire), 100.)]
        own = l55.REST if rule is None else rule.own()
        n = self.b.run(STEP * 1e3, np.concatenate(cells), np.concatenate(hz), np.r_[self.goal, num.who],
                       np.r_[np.broadcast_to(own, len(self.goal)), num.lift if rule is None else num.own()])
        self.now += (n[self.rider.dn] / STEP - self.now) * STEP / .05
        self.body.act(np.maximum(0, self.rider.w @ (self.now * self.rider.sign)))
        if centre is not None:
            centre.step(n)
        if rule is not None:
            rule.step(n, self.eye.near.seen)
            num.step(self.eye.near.seen)
        return 0. if at is None else float(wrap(at - self.body.gaze()))
    return step


def life(job):
    arm, seed, episodes = job
    f, rider, pull = G["fly"], l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    kinds, side, b = f.type.astype(str), f.side.astype(str), G["net"][0]
    evened(b, kinds, side, "inout")                               # in this process only: every life is its own fork
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the steering rule on its searching brain: the only brain of this life, with its own copy of the synapses
    who = np.concatenate([f.pick(t, s) for t in KINDS for s in ("left", "right")])
    assert len(who) == 2 * len(KINDS), len(who)
    num = Cells(who, 161 + seed, p.eta)                           # the steering rule's own rate, as in L161
    p.eta *= 0                                                    # the steering rule does not learn; its search stays
    Robot.step = numbered(num)                                    # in this process only: every robot of this life carries the four numbers
    rng, kc, things = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), [{}, {}]
    for s in SIDES:                                               # the same two things as in L136 to L158
        c = rng.permutation(kc[side[kc] == s])
        n = round(SHARE * len(c))
        things[0][s], things[1][s] = np.sort(c[:n]), np.sort(c[n:2 * n])
    rng, total = np.random.default_rng(140 + seed), episodes * len(STAGES)
    order = np.concatenate([rng.permutation([(0, 1), (1, -1), (0, -1), (1, 1)]) for _ in range(-(-total // 4))])[:total]     # the episodes of L156
    centre = Centre(p.b, kinds, order=False)
    assert centre.b.w is p.b.w and not np.isin(centre.slot, p.slot).any()      # one set of synapses, and the two rules change different ones
    post, pre = kinds[centre.mb][centre.post], centre.kc[centre.pre]
    mine = [{s: np.isin(pre, t[s]) & (post == "MBON27") for s in SIDES} for t in things]
    tests, logs, kepts, steers, nums = [looks(p.b, rider, p.goal, things[0], pull)], [], [], [], [num.lift.copy()]
    play = ARMS[arm] * episodes / EPISODES                        # a short trial plays in proportion
    if play:
        r = robot(p, rider, 0., 0.)                               # L161's robot and its free life
        p.b.rest()
        for a in l02.path(13200 + seed, play):
            r.step(a, num, rule=p, learn=True)
        tests[0] = looks(p.b, rider, p.goal, things[0], pull)     # the looks before the first stage are those after the play
    nums.append(num.lift.copy())
    for i, k in enumerate(STAGES):
        log, kept, steer = live(p, rider, centre, things, np.flatnonzero(kinds == PRIZE), order[i * episodes:(i + 1) * episodes], k * pull, mine)
        tests.append(looks(p.b, rider, p.goal, things[0], pull))
        logs.append(log), kepts.append(kept), steers.append(steer), nums.append(num.lift.copy())
        OUT.mkdir(parents=True, exist_ok=True)                    # saved after every stage: a life cut short by the hour keeps what it lived
        np.savez(OUT / f"{arm}_{seed}.npz", tests=np.array(tests), log=np.array(logs), kept=np.array(kepts), steer=np.array(steers), pull=pull, nums=np.array(nums))
        print(f"{arm} cord {seed} stage {i + 1} | {line(np.array(tests), np.array(logs), np.array(kepts), np.array(steers), i)} | own current, mV (left/right), at birth, after the play and after each stage: "
              + " | ".join(f"{t} " + " > ".join(f"{q[2 * j]:+.1f}/{q[2 * j + 1]:+.1f}" for q in nums) for j, t in enumerate(KINDS)), flush=True)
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
        OUT = Path(f"out/tmp/l163_{episodes}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed in pool.imap_unordered(life, [(a, s, episodes) for s in seeds for a in arms], chunksize=1):
            print(f"{arm} cord {seed} done | {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
