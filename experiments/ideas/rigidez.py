"""H25 after the plasticity line's L151 (a body that changes): was the pull learned as a fixed push or as a stiffer loop? Reads that line's saved looks; runs nothing.
Its out/lazo/l151/SEED.npz: tests[battery, pull tried, side, step] = where the dot is, deg, in looks of 8 s at 50 steps a second that start with the dot 40 deg to a side;
batteries: at birth and after each of four stages; pulls tried: none, the first pull, the opposite one (120 deg/s).
For a loop that turns k deg/s per degree the dot is off, a pull of 120 deg/s leaves the dot 120/k off: the two pulls leave it 240/k apart. So
stiffness = 240 / (distance between where the two pulls leave the dot), and a fixed push shows as where the dot rests with no pull.
Second measure of the same stiffness, with no pull at all: the time the robot takes to cover half the way from where the dot starts to where it ends (ln 2 / k for such a loop).
python rigidez.py FOLDER [time]      python rigidez.py fake"""
import sys
from pathlib import Path

import numpy as np

RATE, PULL = 50, 120.
WHEN = ("at birth", "after the pull", "after none", "after the opposite", "after none again")


def read(tests):
    """per battery: rest with no pull, midpoint between the two pulls, stiffness, half-time with no pull (s), wobble with no pull (sd of the last 6 s)"""
    last = tests[..., 2 * RATE:]
    mid = np.median(last, -1).mean(-1)                                   # battery x pull tried
    stiff = 2 * PULL / np.maximum(abs(mid[:, 1] - mid[:, 2]), 1e-9)
    half = []
    for b in tests[:, 0]:                                                # the looks with no pull: side x step
        t = []
        for trace in b:
            end, start = np.median(trace[2 * RATE:]), trace[0]
            done = np.flatnonzero(abs(trace - end) <= abs(start - end) / 2)
            t.append(done[0] / RATE if len(done) else np.nan)
        half.append(np.nanmean(t))
    return mid[:, 0], (mid[:, 1] + mid[:, 2]) / 2, stiff, np.array(half), last[:, 0].std(-1).mean(-1)


def report(cords, time):
    rows = {}
    for seed, tests in cords.items():
        rest, centre, stiff, half, wob = rows[seed] = read(tests)
        print(f"cord {seed} | when | rests with no pull | midpoint of the two pulls | stiffness, deg/s per deg" + (" | half-time with no pull, s" if time else "") + " | wobble with no pull")
        for i, w in enumerate(WHEN[:len(rest)]):
            print(f"   {w:18s} | {rest[i]:+5.0f} | {centre[i]:+5.0f} | {stiff[i]:5.1f}" + (f" | {half[i]:.2f}" if time else "") + f" | {wob[i]:.0f}")
    if time:
        ok = [s for s, r in rows.items() if r[3][-1] < r[3][0]]
        a, b = np.concatenate([r[2] for r in rows.values()]), np.concatenate([1 / r[3] for r in rows.values()])
        keep = np.isfinite(a) & np.isfinite(b)
        rank = lambda v: np.argsort(np.argsort(v))
        rho = np.corrcoef(rank(a[keep]), rank(b[keep]))[0, 1]
        print(f"1. the half-time with no pull is shorter in the last battery than at birth: cords {ok} ({len(ok)} of {len(rows)}) -> {'met' if len(ok) == len(rows) else 'failed'}")
        print(f"2. over the {int(keep.sum())} batteries, rank correlation of stiffness with one over the half-time: {rho:+.2f} -> {'met' if rho >= .5 else 'failed'}")
        print(f"what kills 'the rule stiffens the loop': the half-time does not shorten in two cords or more -> {'met' if len(rows) - len(ok) >= 2 else 'not met'}")
    return rows


if __name__ == "__main__":
    if "fake" in sys.argv:                                               # a loop of known stiffness: 2 at birth, 4 after; rest moved from 0 to +10
        t = np.arange(8 * RATE) / RATE
        look = lambda k, rest, pull, side: rest - pull / k + (side * 40 - (rest - pull / k)) * np.exp(-k * t)
        bat = lambda k, rest: [[look(k, rest, p, s) for s in (1, -1)] for p in (0, PULL, -PULL)]
        rows = report({1: np.array([bat(2., 0.), bat(4., 10.)])}, True)
        rest, centre, stiff, half, wob = rows[1]
        assert np.allclose(stiff, [2, 4], rtol=.02) and np.allclose(rest, [0, 10], atol=.5) and np.allclose(half, np.log(2) / np.array([2, 4]), atol=.03), rows
        sys.exit(print("fake: as expected"))
    report({int(p.stem): np.load(p)["tests"] for p in sorted(Path(sys.argv[1]).glob("*.npz"))}, "time" in sys.argv)
