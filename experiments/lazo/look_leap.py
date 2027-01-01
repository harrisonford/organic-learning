"""When does a brain settle into a pull? The lives of L80, minute by minute: the first minute from which the target stays within 60 deg at least .90 of the time in three minutes running.
python -m experiments.lazo.look_leap"""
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


if __name__ == "__main__":
    for side in (-180, 180):
        print(f"\npull {side:+d}: share of each minute within 60 deg (and median bearing)")
        for s in range(41, 55):
            z = np.load(f"out/lazo/l80/six_own_{s}.npz")
            k = list(z["pulls"]).index(side)
            near, at = minutes(z["err"][k])
            print(f"life {s} stage {k + 1}  leap at minute {leap(near) or '--':>2}  ", " ".join(f"{a:.1f}({b:+3.0f})" for a, b in zip(near, at)))
