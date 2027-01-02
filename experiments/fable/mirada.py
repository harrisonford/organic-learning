"""A look, not an experiment: in the quiet nest of F03, which cells of the WHOLE brain does a twitch change, and do they tell the side?
Asked by the ideas line (H1, step 0). The robot sleeps on its pivot before a still dot and its four units twitch; nothing drives the motors
but the twitches, so the cord plays no part. For every cell of the brain: its spikes in the 40 to 300 ms after a twitch starts less those
of the 260 ms before, for the twitches that turn left, for those that turn right, and for sham starts at random moments.
A cell "tells the side" when the two kinds of twitch change it differently, by more than 4.5 standard errors (about one cell in the whole
brain by chance). The same count on shams split in two at random says how many come by chance.

python -m experiments.fable.mirada SEED [minutes=10]        writes out/fable/mirada/SEED.npz and prints the counts"""
import os
import sys
import time
from pathlib import Path

import numpy as np

from experiments.lazo.world import STEP, Motion

from .cordon import ROOM
from .f01 import G, body, ready
from .f03 import Shared, still
from .f06 import own

OUT, WAY, Z = Path("out/fable/mirada"), np.array([-1, 1, 1, -1]), 4.5          # the way each unit of the two-wheel body turns


def look(seed, minutes):
    f, lc, dn = G["fly"], G["lc"], G["dn"]
    brain, bd, rng = own(G["net"][0], 3000 + seed), body("eje"), np.random.default_rng(seed)
    cord = Shared(len(dn), bd.units, G["sign"][dn], 3000 + seed, .5, ROOM)
    eye, path = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), np.radians(still(5000 + seed, minutes * 60))
    ring, total = np.zeros((32, f.n), "i4"), np.zeros(f.n, "i4")
    kinds = 4                                                                    # twitch left, twitch right, sham A, sham B
    s1, s2, count, due, was = np.zeros((kinds, f.n)), np.zeros((kinds, f.n)), np.zeros(kinds), [], np.zeros(bd.units, bool)
    for i, a in enumerate(path):
        bd.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        n = brain.run(STEP * 1e3, lc, eye(bd.look()) * 100.)
        total += n
        ring[i % 32] = total
        bd.act(cord.step(n[dn], True, True, None, False))
        now = cord.twitch > 0
        for u in np.flatnonzero(now & ~was):
            due.append((i, 0 if WAY[u] > 0 else 1))
        was = now
        if rng.random() < .08:
            due.append((i, 2 + int(rng.integers(2))))
        while due and due[0][0] + 14 <= i:
            t, k = due.pop(0)
            if t >= 14:
                d = (ring[(t + 14) % 32] - ring[(t + 1) % 32]) - (ring[(t - 1) % 32] - ring[(t - 14) % 32])
                s1[k] += d
                s2[k] += d.astype(float) ** 2
                count[k] += 1
    mean = s1 / count[:, None]
    var = np.maximum(s2 / count[:, None] - mean ** 2, 0)
    z = lambda a, b: (mean[a] - mean[b]) / np.sqrt(np.maximum(var[a] / count[a] + var[b] / count[b], 1e-12))
    return dict(mean=mean, var=var, count=count, side=z(0, 1), chance=z(2, 3), rate=total / (len(path) * STEP))


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, seed = time.time(), int(sys.argv[1])
    minutes = float(dict(x.split("=") for x in sys.argv[2:]).get("minutes", 10))
    OUT.mkdir(parents=True, exist_ok=True)
    ready([0])
    f, r = G["fly"], look(seed, minutes)
    np.savez_compressed(OUT / str(seed), ids=f.ids, **r)
    any_ = (r["mean"][0] + r["mean"][1]) / 2 - (r["mean"][2] + r["mean"][3]) / 2
    print(f"seed {seed}, {minutes:g} min of nest: {r['count'][0]:.0f} twitches that turn left, {r['count'][1]:.0f} right, {r['count'][2] + r['count'][3]:.0f} shams; "
          f"cells that fired at all {int((r['rate'] > 0).sum())} of {f.n}")
    print(f"by chance (shams split in two): {int((np.abs(r['chance']) > Z).sum())} cells beyond {Z} standard errors")
    print("\nclass           | cells | tell the side | of the left side: more after a twitch to the left, to the right | of the right side: left, right | changed by a twitch of either way (over 0.5 spikes)")
    for k in sorted(set(f.kind), key=lambda k: -int(((f.kind == k) & (np.abs(r["side"]) > Z)).sum())):
        m, tells = f.kind == k, np.abs(r["side"]) > Z
        part = lambda s, sign: int((m & tells & (f.side == s) & (np.sign(r["side"]) == sign)).sum())
        print(f"{k or '?':15s} | {int(m.sum()):6d} | {int((m & tells).sum()):5d} | {part('left', 1):5d} {part('left', -1):5d} | {part('right', 1):5d} {part('right', -1):5d} | {int((m & (np.abs(any_) > .5)).sum()):5d}")
    tells = np.abs(r["side"]) > Z
    top = np.argsort(-np.abs(r["side"]) * (f.kind == "central"))[:12]
    print("\nthe central cells that tell the side best:", ", ".join(f"{f.type[i] or '?'} {f.side[i][:1]} ({r['side'][i]:+.0f})" for i in top))
    print(round(time.time() - t), "s")
