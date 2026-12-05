"""Read the step-by-step dumps of experiments/orient_gaze_reflex.py (2026-12-05).

For each dump: over the last 20 minutes of each life, the reflex's prediction against the neck's true turn (slope, and
what is left as a share of the turn, in 5-minute parts: mean, worst; the turn as the picture's middle shifts, i.e. times
the tilt's cosine); the neck's gain (mean, spread, range); the share
of time with the neck at its tilt's stop; and the minutes it took the reflex to first come within 30% of the turn.

    .venv/bin/python experiments/orient_gaze_reflex_read.py out/bench/orient_gaze_reflex_s*_m*.npz
"""
import sys

import numpy as np

for f in sorted(sys.argv[1:]):
    z = np.load(f)
    S, C = z["steps"], list(z["cols"])
    c = lambda n: S[:, C.index(n)]  # noqa: E731
    turn, pred, pit, life, ng, g = c("turn"), c("predicted"), c("neck_pitch"), c("life"), c("neck_gain"), c("steady_gain_after")
    # with the neck tilted, a turn about the upright shifts the picture's middle by the turn times the tilt's cosine
    # (and rolls it): that is the turn the reflex has to answer (the first readings, against the raw turn, read a
    # perfect reflex as 0.9 with 0.1-0.15 left)
    # (2026-12-05 04:08) ... and where the eye itself looks up or down in its orbit the shift across is smaller again:
    # the turn times cos(tilt + eye's elevation) / cos(eye's elevation) (measured in the room: 1.00 level, 0.77 at the
    # tilt's stop, 0.57 with the eye 17 degrees up as well). `turn` is now that; and the reflex is read apart for the
    # gaze near level (within 15 degrees) and well off it (beyond 30)
    ep = c("eye_pitch")
    elev = pit + ep
    turn = turn * np.cos(np.radians(elev)) / np.cos(np.radians(ep))
    out = [f.split("reflex_")[-1][:-4].ljust(16)]
    first = None
    for i in range(0, len(S), 1200):
        k = np.zeros(len(S), bool)
        k[i:i + 1200] = True
        k &= np.abs(turn) > 0.3
        if k.sum() > 50 and np.sqrt(((turn[k] - pred[k]) ** 2).mean() / (turn[k] ** 2).mean()) < 0.3:
            first = i // 1200 + 1
            break
    out.append(f"within 30% at min {first}")
    for nm, lv in (("eyes", 0), ("ears", 1)):
        idx = np.where(life == lv)[0]
        idx = idx[len(idx) // 3:]  # the last 20 minutes of 30
        res, sl = [], []
        for part in np.array_split(idx, 4):
            k = part[np.abs(turn[part]) > 0.3]
            if len(k) > 50:
                res.append(np.sqrt(((turn[k] - pred[k]) ** 2).mean() / (turn[k] ** 2).mean()))
                sl.append(np.polyfit(turn[k], pred[k], 1)[0])
        by = []
        for lab, kk in (("level", np.abs(elev[idx]) < 15), ("off level", np.abs(elev[idx]) > 30)):
            k = idx[kk & (np.abs(turn[idx]) > 0.3)]
            by.append(f"{lab} {np.polyfit(turn[k], pred[k], 1)[0]:.2f} (left {np.sqrt(((turn[k] - pred[k]) ** 2).mean() / (turn[k] ** 2).mean()):.2f}, {len(k)} steps)" if len(k) > 50 else f"{lab} -")
        out.append(f"{nm}: reflex by the gaze's elevation: {', '.join(by)}")
        out.append(f"{nm}: left {np.mean(res):.2f} (worst {np.max(res):.2f}) slope {np.mean(sl):.2f} | neck gain {ng[idx].mean():.2f}+-{ng[idx].std():.2f} [{ng[idx].min():.2f},{ng[idx].max():.2f}]"
                   f" | steady {g[idx].mean():.2f}+-{g[idx].std():.2f} min {g[idx].min():.2f} | at tilt stop {(np.abs(pit[idx]) > 39.9).mean():.2f}")
    print(" ; ".join(out))
