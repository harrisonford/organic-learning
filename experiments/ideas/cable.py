"""H30, second count: is a second body written on the wire of the first? The plasticity line's saved steering synapses (L151: pull, none, opposite, none;
L153 `change`: the same with things and prizes; L153 `same`: the same pull four times). No brain is run: only the saved multipliers are read.

    python cable.py LAZO_OUT [sizes]      python cable.py L156_FOLDER again      python cable.py fake
"""
import sys
from pathlib import Path

import numpy as np

LEAST = .05                                                       # a synapse "moved" when its multiplier changed this much in a stage (the plasticity line's own mark)


def wire(a, b):
    """a, b: two changes of the same synapses. Of those `a` moved: the share of b's change that falls on them, how many times their share of all synapses that is,
    and the slope of b on a there (-1: b puts them back; 0: leaves them; +1: moves them as far again)"""
    A = np.abs(a) >= LEAST
    if not A.any() or not np.abs(b).sum():
        return np.nan, np.nan, np.nan, int(A.sum())
    on = np.abs(b)[A].sum() / np.abs(b).sum()
    return on, on / A.mean(), float(a[A] @ b[A] / (a[A] @ a[A])), int(A.sum())


def stages(states):
    """states: (stages + 1, synapses), the first row is birth -> the change of each stage"""
    return np.diff(states, axis=0)


def report(l151, change, same):
    """each: {cord: states}"""
    out = {}
    for name, lives, pairs in (("L151", l151, ((0, 2, "opposite pull on the first pull's"), (0, 1, "rest with no pull on the first pull's"))),
                               ("L153 change", change, ((0, 2, "opposite pull on the first pull's"), (0, 1, "rest with no pull on the first pull's"))),
                               ("L153 same", same, ((0, 1, "stage 2 on stage 1's"), (1, 2, "stage 3 on stage 2's"), (2, 3, "stage 4 on stage 3's")))):
        for i, j, what in pairs:
            got = {c: wire(stages(s)[i], stages(s)[j]) for c, s in lives.items()}
            out[name, i, j] = got
            print(f"{name:12s} | {what:38s} | " + " · ".join(f"cord {c}: {g[3]} moved, share {g[0]:.2f} (x{g[1]:.0f}), slope {g[2]:+.2f}" for c, g in got.items()))
    both = [out[n, 0, 2] for n in ("L151", "L153 change")]
    for n, got in zip(("L151", "L153 change"), both):
        a = sum(g[1] >= 5 for g in got.values())
        b = sum(g[2] <= -.3 for g in got.values())
        c = sum(g[2] <= -.3 for g in out[n, 0, 1].values())
        k = sum(g[1] < 2 for g in got.values())
        print(f"{n}: 1. the opposite pull lands on the first pull's synapses (5 times their share or more), in 3 of 3: {a} -> {'met' if a == 3 else 'failed'}")
        print(f"{n}: 2. and puts them back (slope -0.3 or below), in 2 of 3: {b} -> {'met' if b >= 2 else 'failed'}")
        print(f"{n}: 3. the rest with no pull puts them back (slope -0.3 or below), in 2 of 3: {c} -> {'met' if c >= 2 else 'failed'}")
        print(f"{n}: what kills 'one wire for the body': under twice their share in 2 of 3: {k} -> {'met' if k >= 2 else 'not met'}")
    churn = [g[2] for (n, i, j), got in out.items() if n == "L153 same" for g in got.values()]
    d = sum(x <= -.3 for x in churn)
    print(f"L153 same: 4. each stage puts back what the stage before moved (slope -0.3 or below), in 6 of 9: {d} -> {'met' if d >= 6 else 'failed'}")
    return out


def sizes(out):
    """after the fact: how much each stage writes (sum of |change| over the steering synapses), and in L153 the path inside the stage (sum over its four blocks)"""
    f = lambda v: " · ".join(f"{x:.1f}" for x in v)
    for c in (21, 22, 23):
        d = stages(np.load(out / "l151" / f"{c}.npz")["steer"])
        print(f"L151 cord {c} (pull, none, opposite, none): {f(np.abs(d).sum(1))} | moved {LEAST} or more: {(np.abs(d) >= LEAST).sum(1)}")
    for arm in ("change", "same"):
        for c in (21, 22, 23):
            s = np.load(out / "l153" / f"{arm}_{c}.npz")["steer"]                                 # stage x block x synapse
            birth = np.ones((1, s.shape[2]))
            d = stages(np.vstack([birth, s[:, -1]]))
            path = np.abs(stages(np.vstack([birth, s.reshape(-1, s.shape[2])]))).sum(1).reshape(len(s), -1).sum(1)
            print(f"L153 {arm} cord {c}: net per stage {f(np.abs(d).sum(1))} | moved: {(np.abs(d) >= LEAST).sum(1)} | path inside the stage {f(path)} | from birth at the end {np.abs(s[-1, -1] - 1).sum():.1f}")


def again(lives):
    """L156 (the plasticity line's savings test). lives: {cord: (states of `back`: pull, opposite, the first pull again; states of `new`: none, opposite, that pull for the first time)}.
    Over the synapses the first pull moved in `back`: does going back re-do what was written the first time, and is the same pull written the same way by a life that never knew it?"""
    got = {}
    for c, (back, new) in lives.items():
        b, n = stages(back), stages(new)
        got[c] = wire(b[0], b[2]), wire(b[0], n[2]), wire(b[0], b[1])
        print(f"cord {c}: the first pull moved {got[c][0][3]} | going back: share {got[c][0][0]:.2f} (x{got[c][0][1]:.0f}), slope {got[c][0][2]:+.2f}"
              f" | the same pull, never lived: share {got[c][1][0]:.2f} (x{got[c][1][1]:.0f}), slope {got[c][1][2]:+.2f} | the opposite pull in between: slope {got[c][2][2]:+.2f}")
    x, y = sum(g[0][2] >= .3 for g in got.values()), sum(g[1][2] >= .3 for g in got.values())
    print(f"4. going back re-does what the first time wrote (slope +0.3 or more), in 2 of 3: {x} -> {'met' if x >= 2 else 'failed'}")
    print(f"5. a life that never knew the pull writes it the same way (slope +0.3 or more), in 2 of 3: {y} -> {'met' if y >= 2 else 'failed'}")
    return got


if __name__ == "__main__":
    if sys.argv[1] == "fake":
        r = np.random.default_rng(0)
        a, other = np.zeros(1000), np.zeros(1000)
        a[:50], other[500:550] = .2, .2
        put_back = {1: np.cumsum([np.ones(1000), a, 0 * a, -a, 0 * a], 0)}                # the opposite pull undoes the first on the same synapses
        elsewhere = {1: np.cumsum([np.ones(1000), a, 0 * a, other, 0 * a], 0)}            # it is written on other synapses
        got = report(put_back, elsewhere, {1: np.cumsum([np.ones(1000), a, -a, a, -a], 0)})
        assert np.allclose(got["L151", 0, 2][1][:3], (1, 20, -1)), got["L151", 0, 2]
        assert np.allclose(got["L153 change", 0, 2][1][:3], (0, 0, 0)), got["L153 change", 0, 2]
        assert np.allclose(got["L153 same", 1, 2][1][:3], (1, 20, -1))
        one = np.ones(1000)
        got = again({1: (np.cumsum([one, a, -a, a], 0), np.cumsum([one, 0 * a, other, other], 0))})
        assert np.allclose(got[1][0][:3], (1, 20, 1)) and np.allclose(got[1][1][:3], (0, 0, 0)) and np.isclose(got[1][2][2], -1), got
        sys.exit(print("fake: as expected"))
    out = Path(sys.argv[1])
    if "again" in sys.argv:                                       # python cable.py FOLDER_WITH_back_AND_new again
        ends = lambda arm, c: np.vstack([np.ones((1, 21136)), np.load(out / f"{arm}_{c}.npz")["steer"][:, -1]])
        sys.exit(again({c: (ends("back", c), ends("new", c)) for c in (21, 22, 23)}) and None)
    if "sizes" in sys.argv:
        sys.exit(sizes(out))
    l151 = {c: np.load(out / "l151" / f"{c}.npz")["steer"] for c in (21, 22, 23)}
    ends = lambda arm: {c: np.vstack([np.ones((1, 21136)), np.load(out / "l153" / f"{arm}_{c}.npz")["steer"][:, -1]]) for c in (21, 22, 23)}
    report(l151, ends("change"), ends("same"))
