"""L79: how long does one side of the see-saw keep its turn, and how hard does it push, by how long the tiredness of its cells lasts? The six cells of L68, brain as born,
no body, nothing seen, nothing learns. 14 mV on the lit cells, 9 on the steering cells. A turn ends when the other side leads for more than half a second.
Each TAU may carry its own current and strength of tiredness, TAU:LIT:TIRE, to ask if this wiring has a state where one side silences the other.
look.sh -m experiments.lazo.look_turns TAU[:LIT:TIRE][,...] [runs] [seconds]"""
import multiprocessing as mp
import os
import sys
import time

import numpy as np

from . import l02, l55

STEP = .02


def go(job):
    (tau, lit, tire), seed, seconds = job
    G = l02.G
    f, R = G["fly"], G["read"]
    b, C = G["net"][0].twin(170 + seed), np.flatnonzero(np.isin(f.type, ("CB0757", "LAL124")))
    b.w = b.w.copy()
    for c in np.flatnonzero(f.type == "LAL125,LAL108"):
        b.w[b.ptr[c]:b.ptr[c + 1]] = 0
    ten = np.unique(np.concatenate([ix for k in R for ix, _ in R[k]]))
    left, rng, z, tired, X, Y = f.side[C] == "left", np.random.default_rng(seed), np.zeros(len(C)), np.zeros(len(C)), [], []
    for _ in range(int((seconds + 2 * tau) / STEP)):
        z += -z * STEP / .1 + np.sqrt(2 * STEP / .1) * rng.normal(size=len(C)) * l55.NOISE
        n = b.run(STEP * 1e3, np.zeros(0, int), np.zeros(0), np.r_[C, ten], np.r_[np.maximum(0, lit + z) - tire * tired, np.full(len(ten), l55.REST)])
        r = n[C] / STEP
        tired += (r / 100 - tired) * STEP / tau
        X.append([r[left].mean(), r[~left].mean()])
        Y.append([sum(s * n[ix].mean() for ix, s in R[k]) / STEP for k in ("left", "right")])
    X, Y, k = np.array(X)[int(2 * tau / STEP):], np.array(Y)[int(2 * tau / STEP):], np.ones(25) / 25
    l, r, t = (np.convolve(x, k, "valid") for x in (X[:, 0], X[:, 1], (Y[:, 0] - Y[:, 1]) * 3))
    lead = np.where(l > r, 1, -1)
    who, runs, n = lead[0], [0], 0                              # turns, with flickers under half a second given to whoever had it
    for x in lead:
        n = n + 1 if x != who else 0
        runs[-1] += 1
        if n > .5 / STEP:
            who, n = x, 0
            runs.append(0)
    return job[0], np.array(runs) * STEP, float((np.minimum(l, r) / np.maximum(np.maximum(l, r), 1e-9)).mean()), float(np.maximum(l, r).mean()), float(np.abs(t - t.mean()).mean())


if __name__ == "__main__":
    t, A = time.time(), {}
    N, seconds = int(sys.argv[2]) if len(sys.argv) > 2 else 3, float(sys.argv[3]) if len(sys.argv) > 3 else 60
    l02.ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 5)), maxtasksperchild=2) as q:
        for tau, *v in q.imap(go, [((*map(float, x.split(":")), l55.LIT, l55.TIRE)[:3] if ":" not in x else tuple(map(float, x.split(":"))), s, seconds) for x in sys.argv[1].split(",") for s in range(N)], chunksize=1):
            A.setdefault(tau, []).append(v)
            if len(A[tau]) == N:
                d = np.concatenate([x[0] for x in A[tau]])
                print(f"tiredness {tau[0]:g} s, lit {tau[1]:g} mV, strength {tau[2]:g}: {len(d)} turns in {N} runs, mean {d.mean():.1f} s, middle {np.median(d):.1f}, longest {d.max():.1f} | the losing side fires "
                      f"{np.mean([x[1] for x in A[tau]]):.2f} of the winning one, which fires {np.mean([x[2] for x in A[tau]]):.0f} Hz | the turn moves {np.mean([x[3] for x in A[tau]]):.0f} deg/s", flush=True)
    print(round(time.time() - t), "s")
