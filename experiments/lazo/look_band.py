"""From the steering curve of a brain (look_curve) to the bodies it could drive. A pull of P deg/s holds the target where the brain asks for -P. The curve is the mean over the noises kept,
made never to fall from right to left (isotonic). Prints, for each life and pull, that angle next to what the exams of L82 and L87 gave.
python -m experiments.lazo.look_band STAGE(0 after the first body, 1 after the second)"""
import sys
from pathlib import Path

import numpy as np

AT, PULLS = np.arange(-90., 91, 15), np.arange(-180, 181, 60)
BODY = ("inverted", "pulled")


def rising(y):
    """the closest curve that never falls (pool adjacent violators)"""
    groups = []
    for v in y:
        groups.append([v, 1])
        while len(groups) > 1 and groups[-2][0] > groups[-1][0]:
            (a, m), (b, n) = groups[-2:]
            groups[-2:] = [[(a * m + b * n) / (m + n), m + n]]
    return np.concatenate([[v] * n for v, n in groups])


def curve(seed, stage):
    return rising(np.mean([np.load(p) for p in sorted(Path("out/lazo/curve").glob(f"{stage}_{seed}_*.npy"))], 0))


FRONT = (-30., 68.)                                             # deg: where the target has to be held to be reached. Chosen on the 49 cells after the second body (L93)


def held(y, pull):
    """deg, + = to the left; infinite where the brain never asks for that much"""
    if -pull > y[-1] or -pull < y[0]:
        return np.inf * (1 if -pull > y[-1] else -1)
    return float(np.interp(-pull, y + np.arange(len(y)) * 1e-6, AT))


def exams(seed, stage):
    r = {}
    with np.load(f"out/lazo/l82/own_{seed}_know.npz") as z:
        r[0] = float(z[f"{BODY[stage]} in inverted"].mean())
        r[180 if seed % 2 else -180] = float(z[f"{BODY[stage]} in pulled"].mean())
    if (p := Path(f"out/lazo/l87/after{stage + 1}_{seed}.npz")).exists():
        with np.load(p) as z:
            r.update({int(k): float(z[k].mean()) for k in z})
    return r


if __name__ == "__main__":
    k = int(sys.argv[1])
    print("angle where the target is held / share near in the exam\npull    ", *(f"{p:>12d}" for p in PULLS))
    for s in range(41, 48):
        y, r = curve(s, k), exams(s, k)
        print(f"life {s} ", *(f"{held(y, p):>+6.0f} {'  ?  ' if p not in r else f'{r[p]:5.2f}'}" for p in PULLS))
