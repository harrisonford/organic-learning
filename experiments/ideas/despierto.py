"""H31, a count first: what does two hours awake with the rule on write on a hunter's cord? The Fable line's F46 kept the free rover's cords after 5, 20, 50 and 110
minutes awake (seeds 1 to 3). Hunger's ask (its bench firing times the cord) is split as in reparto.py: the output cells only hunger fires and those it shares with the eye,
and in each what it asks of the forward units and of the back units. Fires nothing, loads no map.

    python despierto.py FABLE_OUT      python despierto.py fake
"""
import sys
from pathlib import Path

import numpy as np

from reparto import classes, halves

STAGES = (("f21", 5), ("f46_20", 20), ("f46_50", 50), ("f46_110", 110))
ALIKE = (.8, 1.25)


def report(alone, eye, sign, cords):
    """cords: {seed: [cord after each stage]}"""
    cl = classes(alone, eye)
    grew = {}
    for k in ("only hunger", "hunger and the eye"):
        for seed, cs in cords.items():
            part = np.array([halves(s, alone, sign, cl[k]) for s in cs])                              # stage x (forward, back)
            f, b = part[-1] / part[0]
            lean = (part[:, 0] - part[:, 1]) / part.sum(1)
            grew[k, seed] = f, b, lean[0], lean[-1]
            print(f"{k:18s} cord {seed} | forward " + " · ".join(f"{x:.2f}" for x in part[:, 0]) + f" (x{f:.2f}) | back " + " · ".join(f"{x:.2f}" for x in part[:, 1]) + f" (x{b:.2f})"
                  f" | push per contact " + " · ".join(f"{x:+.2f}" for x in lean))
    seeds = list(cords)
    a = sum(grew["hunger and the eye", s][1] > grew["hunger and the eye", s][0] for s in seeds)
    b = sum(ALIKE[0] <= grew["only hunger", s][1] / grew["only hunger", s][0] <= ALIKE[1] for s in seeds)
    c = sum(grew["hunger and the eye", s][3] < grew["hunger and the eye", s][2] for s in seeds)
    print(f"1. in the shared cells the back part grows faster than the forward part, in 2 of 3: {a} -> {'met' if a >= 2 else 'failed'}")
    print(f"2. in the cells only hunger fires the two parts grow alike (one within {ALIKE[0]} to {ALIKE[1]} of the other), in 2 of 3: {b} -> {'met' if b >= 2 else 'failed'}")
    print(f"3. in the shared cells the push per contact falls, in 3 of 3: {c} -> {'met' if c == 3 else 'failed'}")
    print(f"what kills 'awake, the eye keeps teaching': the back part does not grow faster in 2 of 3 -> {'met' if a < 2 else 'not met'}")
    return grew


if __name__ == "__main__":
    if sys.argv[1] == "fake":                                    # four output cells: only hunger, shared, only the eye, neither; units: left forward, left back, right forward, right back
        alone, eye, sign = np.array([50., 50, 0, 0]), np.array([[0., 50, 50, 0], [0., 0, 0, 0]]), np.ones(4)
        cord = lambda f0, b0, f1, b1: np.array([[f0, f1, 0, 0], [b0, b1, 0, 0], [f0, f1, 0, 0], [b0, b1, 0, 0.]])
        got = report(alone, eye, sign, {1: [cord(1, 1, 2, 1), cord(2, 2, 3, 3)], 2: [cord(1, 1, 2, 1), cord(2, 2, 3, 3)], 3: [cord(1, 1, 2, 1), cord(2, 2, 4, 1)]})
        assert np.allclose(got["only hunger", 1][:2], (2, 2)) and np.allclose(got["hunger and the eye", 1][:2], (1.5, 3)) and np.allclose(got["hunger and the eye", 3][:2], (2, 1)), got
        sys.exit(print("fake: as expected"))
    out = Path(sys.argv[1])
    z, v = np.load(out / "sentidos/dulce_CL210.npz"), np.load(out / "sentidos/visual.npz")
    assert (z["dn"] == v["dn"]).all()
    cords = {}
    for seed in (1, 2, 3):
        cords[seed] = []
        for folder, _ in STAGES:
            c = np.load(out / "f19" / folder / f"azucar_libre_{seed}.npz")
            assert (c["dn"] == z["dn"]).all()
            cords[seed].append(c["s"])
    print("minutes awake: " + " · ".join(str(m) for _, m in STAGES))
    report(z["alone"], v["rate"][[str(t) for t in v["types"]].index("LC10a")], v["sign"], cords)
