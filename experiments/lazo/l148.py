"""L148: the two learnings in one life, where both can be seen. L142 asked it on the map as it is with a sated robot, where the thing is learned in one cord of three, and looked at the body's learning
on a brain without the search, where it does not show. Here: the map with the thin side of the learning centre raised by hand (L143: the sated robot learns the thing in 3 of 3), and every look also on
the searching brain of L132, nothing learning.
things_body   the 32 episodes of L140 (half rule; arriving at thing A fires the prize), no pull; then the pull of 120 deg/s comes and ten minutes following a dot with the steering rule of L132 (`quick`)
body_things   the ten minutes pulled first; then the 32 episodes, still pulled
Looks at birth and after each stage: the dot alone, thing A, thing B, from both sides, 8 s, without the pull and with it; on the brain without the search and on the searching one.
python -m experiments.lazo.l148 FOLDER_OF_F03_LIVES [arms] [cords] [seconds of the pulled stage] [episodes]; python -m experiments.lazo.l148 table"""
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
from .l140 import EPISODES
from .l142 import LONG, PULL, front, live, looks, pulled
from .look_flight import evened

G, OUT = l02.G, Path("out/lazo/l148b")                           # out/lazo/l148 holds the first run, where the two brains did not share their synapses
ARMS, WHAT = dict(things_body=("things", "body"), body_things=("body", "things")), ("dot", "A", "B")


def arrived(log, k):
    """for the thing k: arrivals from the left and from the right"""
    return [int((t[:, 2] == t[:, 2]).sum()) for t in (log[(log[:, 0] == k) & (log[:, 1] == s)] for s in (1, -1))]


def life(job):
    arm, seed, seconds, episodes = job
    f, rider, pull = G["fly"], l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    kinds, side = f.type.astype(str), f.side.astype(str)
    evened(G["net"][0], kinds, side, "inout")                     # in this process only: every life is its own fork
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # the steering rule on its searching brain
    b = G["net"][0].twin(7700 + seed)                             # no search: the episodes
    b.w = p.b.w                                                   # the same synapses, really: the rule gives its brain its own copy (learn.own). In the first run (out/lazo/l148) this line was
    assert np.shares_memory(b.w, p.b.w)                           # missing, and what each brain learned never reached the other
    rng, kc, things = np.random.default_rng(136 + seed), np.flatnonzero(kinds == "KCg-d"), [{}, {}]
    for s in SIDES:                                               # the same two things as in L136 to L147
        c = rng.permutation(kc[side[kc] == s])
        k = round(SHARE * len(c))
        things[0][s], things[1][s] = np.sort(c[:k]), np.sort(c[k:2 * k])
    rng = np.random.default_rng(140 + seed)
    order = np.concatenate([rng.permutation([(0, 1), (1, -1), (0, -1), (1, 1)]) for _ in range(-(-episodes // 4))])[:episodes]
    centre = Centre(b, kinds, order=False)
    post, pre = kinds[centre.mb][centre.post], centre.kc[centre.pre]
    both = lambda: (looks(b, rider, p.goal, things, pull), looks(p.b, rider, p.goal, things, pull))       # without the search, with it: pull (none, this one) x what x side x step
    tests, kept, log, curve, now = [both()], [], None, None, 0.
    for stage in ARMS[arm]:
        if stage == "things":
            log = live(b, rider, p.goal, centre, things, np.flatnonzero(kinds == PRIZE), 0, order, now)
        else:
            curve, now = pulled(p, rider, centre, pull, seed, seconds), pull
        tests.append(both())
        kept.append([[float(centre.m[np.isin(pre, t[s]) & (post == "MBON27")].mean()) for s in SIDES] for t in things])      # thing x side
    OUT.mkdir(parents=True, exist_ok=True)
    assert b.w is p.b.w
    np.savez(OUT / f"{arm}_{seed}.npz", tests=np.array(tests), log=log, curve=curve, kept=kept, pull=pull, steer=p.m)
    return arm, seed, np.array(tests), log, curve, np.array(kept)


def line(arm, tests, log, curve, kept):
    F = np.array([[front(x) for x in t] for t in tests])          # test x brain (no search, searching) x pull (none, pulled) x what
    names = ("born", *(f"after {s}" for s in ARMS[arm]))
    show = lambda j, k: " > ".join(f"{n}: " + " ".join(f"{w} {F[i, j, k, q]:.2f}" for q, w in enumerate(WHAT)) for i, n in enumerate(names))
    a, b = arrived(log, 0), arrived(log, 1)
    return (f"in front, searching brain, no pull | {show(1, 0)} || searching brain, pulled | {show(1, 1)} || no search, no pull | {show(0, 0)} || no search, pulled | {show(0, 1)} || "
            f"pulled stage, within 60 deg: {curve[0]:.2f} to {curve[-1]:.2f} | arrived at A {a[0]}+{a[1]}, at B {b[0]}+{b[1]} | left on MBON27 left/right after each stage: A {' > '.join(f'{k[0][0]:.2f}/{k[0][1]:.2f}' for k in kept)} "
            f"B {' > '.join(f'{k[1][0]:.2f}/{k[1][1]:.2f}' for k in kept)}")


def where(arm, tests):
    """where the robot holds what it sees, deg: the median of the last 6 s of each look, from the left/right (+ = to the left)"""
    m = np.median(tests[..., round(2. / .02):], -1)               # stage x brain x pull x what x side
    names = ("born", *(f"after {s}" for s in ARMS[arm]))
    return "\n".join(f"    {bn}, {pn} | " + " > ".join(f"{n}: " + " ".join(f"{w} {m[i, j, k, q, 0]:+.0f}/{m[i, j, k, q, 1]:+.0f}" for q, w in enumerate(WHAT)) for i, n in enumerate(names))
                     for j, bn in ((1, "searching brain"), (0, "no search")) for k, pn in enumerate(("no pull", "pulled")))


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    arms, seeds = (sys.argv[2] if len(sys.argv) > 2 else ",".join(ARMS)).split(","), [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else "21,22,23").split(",")]
    if sys.argv[1] == "table":
        for arm in arms:
            for s in seeds:
                if (OUT / f"{arm}_{s}.npz").exists():
                    q = np.load(OUT / f"{arm}_{s}.npz")
                    print(f"{arm:<12} cord {s} | {line(arm, q['tests'], q['log'], q['curve'], q['kept'])}")
                    print(where(arm, q["tests"]))
        sys.exit()
    seconds, episodes = float(sys.argv[4]) if len(sys.argv) > 4 else LONG, int(sys.argv[5]) if len(sys.argv) > 5 else EPISODES
    if (seconds, episodes) != (LONG, EPISODES):
        OUT = Path(f"out/tmp/l148_{seconds:.0f}_{episodes}")
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for arm, seed, tests, log, curve, kept in pool.imap_unordered(life, [(a, s, seconds, episodes) for s in seeds for a in arms], chunksize=1):
            print(f"{arm:<12} cord {seed} | {line(arm, tests, log, curve, kept)} | {round(time.time() - t0)} s", flush=True)
    print(round(time.time() - t0), "s")
