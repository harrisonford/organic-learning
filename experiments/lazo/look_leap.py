"""When does a brain settle into a pull? The lives of L80, minute by minute: the first minute from which the target stays within 60 deg at least .90 of the time in three minutes running.
With folders, one line per stage and folder: how many settle, when, and what the exam of the body just lived gives.
python -m experiments.lazo.look_leap [folder,folder... [seeds]]"""
import sys
from pathlib import Path

import numpy as np

MIN = 3000                                                      # steps of .02 s


def minutes(err):
    e = err[:len(err) // MIN * MIN].reshape(-1, MIN)
    return (np.abs(e) < 60).mean(1), np.median(e, 1)


def leap(near, high=.9, run=3):
    """minute, from 1; 0 if never"""
    if len(near) < run:
        return 0
    ok = np.convolve(near >= high, np.ones(run), "valid") == run
    return int(np.argmax(ok)) + 1 if ok.any() else 0


def life(folder, seed):
    """for each stage: pull, minute it settles, share near the front in the last 4 minutes, and in the exam of that body"""
    at = Path("out/lazo", folder)
    with np.load(at / f"six_own_{seed}.npz") as z:
        pulls, err = [int(p) for p in z["pulls"]], z["err"]
    know = np.load(at / f"six_own_{seed}_know.npz")["know"] if (at / f"six_own_{seed}_know.npz").exists() else None
    body = (0, 1, 2, 0)                                         # the exam has a column for no pull, for the first and for the second
    return [(p, leap(minutes(e)[0]), float((np.abs(e[-12000:]) < 60).mean()), np.nan if know is None else float(know[k + 1][body[k]])) for k, (p, e) in enumerate(zip(pulls, err))]


def compare(folders, seeds):
    for name, of in (("inverted", lambda k, p: k == 0), ("pull -180", lambda k, p: p == -180), ("pull +180", lambda k, p: p == 180), ("healed", lambda k, p: k == 3)):
        print(name)
        for f in folders:
            r = np.array([x[1:] for s in seeds for k, x in enumerate(life(f, s)) if of(k, x[0])])
            when = np.where(r[:, 0] == 0, np.inf, r[:, 0])
            print(f"  {f:<8} settle {int((r[:, 0] > 0).sum())} of {len(r)}, minutes {[int(m) for m in r[:, 0]]}, median {np.median(when):g}; living {r[:, 1].mean():.2f}, {int((r[:, 1] >= .8).sum())} at .80; exam {r[:, 2].mean():.2f}")


if __name__ == "__main__" and len(sys.argv) > 1:
    compare(sys.argv[1].split(","), [int(s) for s in (sys.argv[2] if len(sys.argv) > 2 else "41,42,43,44,45,46,47").split(",")])
elif __name__ == "__main__":
    for side in (-180, 180):
        print(f"\npull {side:+d}: share of each minute within 60 deg (and median bearing)")
        for s in range(41, 55):
            z = np.load(f"out/lazo/l80/six_own_{s}.npz")
            k = list(z["pulls"]).index(side)
            near, at = minutes(z["err"][k])
            print(f"life {s} stage {k + 1}  leap at minute {leap(near) or '--':>2}  ", " ".join(f"{a:.1f}({b:+3.0f})" for a, b in zip(near, at)))
