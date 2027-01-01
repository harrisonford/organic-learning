"""L80: with the pull of +180 deg/s all seven lives settle, with -180 three do not. Do the two AOTU025, which tell the rule that the target is to one side, complain at the same angle?
Brain as born, body held, the target swings 10 deg around each place. And, in the lives of L80, where the target was left and how much they complained there, by pull.
Angles are positive to the left. look.sh -m experiments.lazo.look_tell"""
import multiprocessing as mp
import time

import numpy as np

from . import l02
from .look_brake import place

G = l02.G

if __name__ == "__main__":
    t = time.time()
    l02.ready([0])
    c = np.flatnonzero(G["fly"].type == "AOTU025")
    with mp.get_context("fork").Pool(4) as q:
        R = {a: r[c] for a, r in q.imap(place, [s * a for a in (15, 30, 40, 50, 60, 75, 90, 110, 130) for s in (-1, 1)], chunksize=1)}
    for a in sorted(x for x in R if x > 0):
        print(f"target at {a:>3} deg: on the left (+) the left cell fires {R[a][G['fly'].side[c] == 'left'][0]:5.1f} Hz   on the right (-) the right cell {R[-a][G['fly'].side[c] == 'right'][0]:5.1f} Hz", flush=True)
    for pull in (180, -180):
        e, u = [], []
        for s in range(41, 48):
            with np.load(f"out/lazo/l80/six_own_{s}.npz") as z:
                k = int(np.flatnonzero(z["pulls"] == pull)[0])
                e.append(z["err"][k][-12000:]), u.append(z["used"][k][-12000:])
        e, u = np.array(e), np.array(u)
        print(f"pull {pull:+d}: middle angle of each life {np.median(e, 1).round().tolist()}  signal by angle " +
              "  ".join(f"{a}..{a + 20}: {u[(e >= a) & (e < a + 20)].mean():+.2f} ({((e >= a) & (e < a + 20)).mean():.2f} of the time)" for a in range(-80, 80, 20)))
    print(round(time.time() - t), "s")
