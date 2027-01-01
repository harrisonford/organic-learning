"""Does it cancel the pull, or hold the target at arm's length? Asked by the reader of L80. From the stored lives: in the last 4 minutes of each stage, the mean signed bearing of
the target (+ = to the left), its median size, and the share of time within 60 and within 30 degrees. No brain is run.
python -m experiments.lazo.look_signed [pattern]"""
import sys
from pathlib import Path

import numpy as np

FILE = sys.argv[1] if len(sys.argv) > 1 else "out/lazo/l80/six_own_{}.npz"

if __name__ == "__main__":
    rows = []
    for s in range(41, 55):
        if Path(FILE.format(s)).exists():
            with np.load(FILE.format(s)) as z:
                err, pulls = z["err"], z["pulls"] if "pulls" in z.files else [0] * len(z["err"])
            for k, e in enumerate(err):
                e = (e[-12000:] + 180) % 360 - 180
                rows.append((s, k + 1, float(pulls[k]), np.degrees(np.angle(np.exp(1j * np.radians(e)).mean())), np.median(np.abs(e)), (np.abs(e) < 60).mean(), (np.abs(e) < 30).mean()))
                print("life %d stage %d pull %+4.0f  mean bearing %+5.0f  median size %3.0f  within 60: %.2f  within 30: %.2f" % rows[-1])
    R = np.array(rows)
    for k in np.unique(R[:, 1]):
        for p in np.unique(R[R[:, 1] == k, 2]):
            q = R[(R[:, 1] == k) & (R[:, 2] == p)]
            print("stage %d pull %+4.0f, %d lives: mean bearing %+.0f, within 60 %.2f, within 30 %.2f" % (k, p, len(q), *q[:, [3, 5, 6]].mean(0)))
