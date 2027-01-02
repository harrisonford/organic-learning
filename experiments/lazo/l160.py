"""L160: the eye the fly has, in place of the knob. The robot's camera drives one class of the eye cells that talk to the fly's pursuit roads (LC10a, 234 cells). With the other three classes
driven too (LC10b, c and d: 709 cells in all, each with the same kind of field as the LC10a cells at its own place), the newborn robot leaves a dot 10 to 19 deg nearer under a pull, with nothing
set by hand in the brain (look_lc10). Here the life of L158 (pull, the opposite pull, the first pull again; 64 episodes each; the steering rule does not learn, its search stays) is lived with:
eye     the four classes driven, the map as it is
both    the four classes driven and everything AOTU019 says times 3
L158's `alone` is the same life with the camera's own eye and the knob; L152's `still`, with neither.
Looks at birth and after every stage, nothing learning, as in L153.
python -m experiments.lazo.l160 FOLDER_OF_F03_LIVES [arms] [cords] [episodes per stage]; python -m experiments.lazo.l160 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129, l132
from .centre import Centre
from .l136 import SHARE, SIDES
from .l137 import PRIZE
from .l142 import PULL, Robot
from .l152 import EPISODES, live
from .l153 import line, looks
from .look_flight import evened
from .look_lc10 import Whole, extra

G, OUT = l02.G, Path("out/lazo/l160")
KNOB, STAGES, CLASSES = "AOTU019", (1, -1, 1), ("LC10b", "LC10c", "LC10d")
ARMS = dict(eye=1., both=3.)                                      # what everything AOTU019 says is multiplied by


def life(job):
    arm, seed, episodes = job
    f, rider, pull = G["fly"], l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    kinds, side, b = f.type.astype(str), f.side.astype(str), G["net"][0]
    evened(b, kinds, side, "inout")                               # in this process only: every life is its own fork
    rows = np.concatenate([np.arange(b.ptr[c], b.ptr[c + 1]) for c in np.flatnonzero(kinds == KNOB)])
    b.w[rows] *= ARMS[arm]                                        # the knob, by hand, before the rule is made
    turned = b.w[rows].copy()
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the steering rule on its searching brain: the only brain of this life, with its own copy of the synapses
    assert np.array_equal(p.b.w[rows], turned) and np.array_equal(p.w0, p.b.w[p.slot])
    knob = kinds[p.pre] == KNOB
    p.eta *= 0                                                    # the steering rule does not learn; its search stays
    more, born = extra(CLASSES), Robot.__init__

    def whole(self, *a, **k):                                     # in this process only: every robot of this life sees with the four classes
        born(self, *a, **k)
        self.eye = Whole(self.eye, more)
    Robot.__init__ = whole
    rng, kc, things = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), [{}, {}]
    for s in SIDES:                                               # the same two things as in L136 to L156
        c = rng.permutation(kc[side[kc] == s])
        n = round(SHARE * len(c))
        things[0][s], things[1][s] = np.sort(c[:n]), np.sort(c[n:2 * n])
    rng, total = np.random.default_rng(140 + seed), episodes * len(STAGES)
    order = np.concatenate([rng.permutation([(0, 1), (1, -1), (0, -1), (1, 1)]) for _ in range(-(-total // 4))])[:total]     # the episodes of L156
    centre = Centre(p.b, kinds, order=False)
    assert centre.b.w is p.b.w and not np.isin(centre.slot, p.slot).any()      # one set of synapses, and the two rules change different ones
    post, pre = kinds[centre.mb][centre.post], centre.kc[centre.pre]
    mine = [{s: np.isin(pre, t[s]) & (post == "MBON27") for s in SIDES} for t in things]
    tests, logs, kepts, steers = [looks(p.b, rider, p.goal, things[0], pull)], [], [], []
    for i, k in enumerate(STAGES):
        log, kept, steer = live(p, rider, centre, things, np.flatnonzero(kinds == PRIZE), order[i * episodes:(i + 1) * episodes], k * pull, mine)
        tests.append(looks(p.b, rider, p.goal, things[0], pull))
        logs.append(log), kepts.append(kept), steers.append(steer)
        OUT.mkdir(parents=True, exist_ok=True)                    # saved after every stage: a life cut short by the hour keeps what it lived
        np.savez(OUT / f"{arm}_{seed}.npz", tests=np.array(tests), log=np.array(logs), kept=np.array(kepts), steer=np.array(steers), pull=pull, knob=knob)
        print(f"{arm} cord {seed} stage {i + 1} | {line(np.array(tests), np.array(logs), np.array(kepts), np.array(steers), i)} | "
              f"of the knob's {int(knob.sum())} synapses on steering cells, moved 0.05 or more: {int((np.abs(steer[-1][knob] - 1) >= .05).sum())}", flush=True)
    return arm, seed


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(ARMS)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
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
        OUT = Path(f"out/tmp/l160_{episodes}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed in pool.imap_unordered(life, [(a, s, episodes) for s in seeds for a in arms], chunksize=1):
            print(f"{arm} cord {seed} done | {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
