"""H33: scores the ideas line's bets on the plasticity line's L161 (the usual rule put on a cell's own current), from what that line saved. Reads only.
Each life file holds lifts (times x 4 cells: AOTU019 left, right, AOTU025 left, right; mV), tests (born, end) x (no pull, its pull, the opposite) x (start left, right) x steps (deg), pull.
    numero.py FOLDER_OF_L161          numero.py fake
"""
import sys
from pathlib import Path

import numpy as np

ARMS, CORDS, SKIP = ("pull", "late", "free", "hold", "holdlate"), (21, 22, 23), 100          # steps of a look left out (2 s)


def read(folder):
    got = {}
    for a in ARMS:
        for c in CORDS:
            f = Path(folder) / f"{a}_{c}.npz"
            if f.exists():
                with np.load(f) as q:
                    mid = np.median(q["tests"][..., SKIP:], -1)                               # (born, end) x pull tried x side
                    got[a, c] = q["lifts"][-1], np.abs(mid[0]) - np.abs(mid[1])               # the four currents at the end; how much closer to the front the dot ends, pull tried x side
    return got


def report(got):
    fine = lambda a: [got[a, c][0][:2] for c in CORDS if (a, c) in got]
    out = {}
    for a in ARMS:
        rows = [(c, *got[a, c]) for c in CORDS if (a, c) in got]
        if rows:
            print(f"{a:8s} | AOTU019 left/right, mV: " + " · ".join(f"{l[0]:+.1f}/{l[1]:+.1f}" for _, l, _ in rows) + " | AOTU025: " + " · ".join(f"{l[2]:+.1f}/{l[3]:+.1f}" for _, l, _ in rows)
                  + " | closer under its pull (start left/right): " + " · ".join(f"{d[1, 0]:+.0f}/{d[1, 1]:+.0f}" for _, _, d in rows) + " | under the opposite: " + " · ".join(f"{d[2, 0]:+.0f}/{d[2, 1]:+.0f}" for _, _, d in rows)
                  + " | with no pull: " + " · ".join(f"{d[0, 0]:+.0f}/{d[0, 1]:+.0f}" for _, _, d in rows) + f" | cords {', '.join(str(c) for c, _, _ in rows)}")
    say = lambda k, text, n, of, ok: (print(f"{k}. {text}: {n} of {of} -> {'met' if ok else 'failed' if of == 3 or ok is False else 'open'}"), out.__setitem__(k, ok))
    for k, a in ((1, "pull"), (5, "hold")):
        n = sum(abs(v.mean()) <= 1 for v in fine(a))
        say(k, f"{a}: the mean of AOTU019 ends between -1 and +1 mV, in 2 cords or more", n, len(fine(a)), True if n >= 2 else False if len(fine(a)) - n >= 2 else None)
    for k, a in ((2, "pull"), (6, "hold")):
        n = sum(abs(v[0] - v[1]) > abs(v.mean()) for v in fine(a))
        say(k, f"{a}: the two AOTU019 end further from each other than their mean is from zero, in 2 of 3", n, len(fine(a)), True if n >= 2 else False if len(fine(a)) - n >= 2 else None)
    both = [c for c in CORDS if ("free", c) in got and ("pull", c) in got]
    n = sum(got["free", c][0][:2].mean() >= got["pull", c][0][:2].mean() for c in both)
    say(3, "free: the mean of AOTU019 ends at or over that of pull, in 2 of 3", n, len(both), True if n >= 2 else False if len(both) - n >= 2 else None)
    served = [bool((got["pull", c][1][1] >= 8).all()) for c in CORDS if ("pull", c) in got]
    say(4, "pull does not serve: the dot under its pull does not end 8 deg closer from both sides in 2 of 3", len(served) - sum(served), len(served), True if len(served) - sum(served) >= 2 else False if sum(served) >= 2 else None)
    n = sum(bool((got["pull", c][0][:2] > 1.5).all() and (got["pull", c][1][1:] >= 8).all()) for c in CORDS if ("pull", c) in got)
    print(f"what kills 'rewarding seeing more writes a side, also in a cell': with the pull both AOTU019 over +1.5 mV and the dot 8 deg closer under the pull and under the opposite, in 2 cords of 3: {n} -> {'met' if n >= 2 else 'not met'}")
    return out


if __name__ == "__main__":
    if sys.argv[1:] == ["fake"]:
        side = {(a, c): (np.array([5., -1., 0., 0.]), np.array([[0., 0.], [12., 3.], [-5., -5.]])) for a in ARMS for c in CORDS}
        assert report(side) == {1: False, 5: False, 2: True, 6: True, 3: True, 4: True}
        knob = {(a, c): (np.array([.4, .5, 0., 0.]) + (4 if a == "free" else 0), np.array([[0., 0.], [12., 9.], [9., 9.]])) for a in ARMS for c in CORDS}
        assert report(knob) == {1: True, 5: True, 2: False, 6: False, 3: True, 4: False}
        half = {k: v for k, v in side.items() if k[1] == 21}
        assert report(half) == {1: None, 5: None, 2: None, 6: None, 3: None, 4: None}
        sys.exit(print("fake: as expected"))
    report(read(sys.argv[1]))
