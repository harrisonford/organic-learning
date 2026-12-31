"""Which cells of the brain could tell the rule how it went? For every cell type: does its activity rise more than usual after an attempt that turned the body to the target?
Score: mean of (recent attempt toward the target x rise over usual) over its own spread; the program's signal, what both eyes see, is scored the same way.
The body turns by the attempts alone, so that the target is seen at every place and what the brain already does weighs nothing. Two scores: with the target
ahead (under 90 deg), and anywhere. A cell that only tells that the target is in sight scores well anywhere and not ahead.
Nothing learns. Chosen on half of the lives, checked on the other half. alone: only LC10a sees, as in L01 to L33. spots: also the cells that a small moving dark
spot drives in the fly (Turner et al. 2022, 10.7554/eLife.82587), any direction of motion, positions from FlyWire. Exploration, no prediction.
or only the types given, joined by +. known: dopamine cells by their name, not by the transmitter that the images predict.
python -m experiments.lazo.teach alone|spots|LC11+LC21 [seconds]"""
import multiprocessing as mp
import os
import sys
import time

import numpy as np

from . import l02
from .l05 import STEP, Motion, Rover, wrap
from .learn import TRACE, USUAL, Plastic

SIGHT, SLIP = ("CB0732", "PVLP099"), ("AOTU025",)              # "I see it" and "it is getting away", found with this scan
WEIGHT = 2.                                                      # with 1 the side is worth almost as much as the front, L35
SPOT = ("LC11", "LC21", "LC18", "LC6", "LC26", "LC17", "LC12", "LC15")
TURN = 15.                                                      # deg/s per mV of attempt
G = l02.G


class Spot(Motion):
    """the detector of LC10a without its direction: something small and dark moves here"""
    def __call__(self, lum):
        dark = np.maximum(0, 1 - lum / max(lum.mean(), 1e-3))
        if self.slow is None:
            self.slow = dark.copy()
        m = self.slow[:, :-self.GAP] * dark[:, self.GAP:] - self.slow[:, self.GAP:] * dark[:, :-self.GAP]
        self.slow += (dark - self.slow) * STEP / self.TAU
        r = self.field @ np.abs(m).ravel()
        return r / (r + self.HALF)


def go(job):
    seed, spots, seconds = job
    f, lc = G["fly"], G["lc"]
    name, kind = np.unique(f.type.astype(str), return_inverse=True)
    more = np.flatnonzero(np.isin(f.type, spots)) if spots else np.zeros(0, int)
    cells, b = np.concatenate([lc, more]), G["net"][0].twin(900 + seed)
    p = Plastic(b, G["read"], lc, 0., 900 + seed, learn=False)
    eye, body = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), Rover()
    other = Spot(G["az"][more], G["el"][more], f.side[more] == "left") if spots else None
    at = {k: [(np.searchsorted(p.goal, ix), s) for ix, s in G["read"][k]] for k in G["read"]}
    K = len(name) + 2                                                             # and the two signals together, and the program
    sight, slip = (np.flatnonzero(np.isin(f.type, t)) for t in (SIGHT, SLIP))
    x, usual, M, size = *np.zeros((3, K)), np.append(np.bincount(kind), [1, 1])
    S, Q, count = np.zeros((2, K)), np.zeros((2, K)), np.zeros((2, 1))                    # rows: ahead, anywhere
    trace, ahead = 0., 0
    for i, a in enumerate(np.radians(l02.path(900 + seed, seconds))):
        if i % round(20 / STEP) == 0:
            body.d.qpos[:2] = 0
        body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        lum = body.look()
        n = b.run(STEP * 1e3, cells, np.concatenate([eye(lum), other(lum)]) * 100. if spots else eye(lum) * 100., p.goal, p.own())
        z = np.asarray(p.noise)
        push = sum(s * z[ix].mean() for ix, s in at["left"]) - sum(s * z[ix].mean() for ix, s in at["right"])
        body.drive(0., -TURN * push)
        err = wrap(np.degrees(a) - body.heading())
        trace += (-push * np.sign(err) - trace) * STEP / TRACE                      # inverted body: a push to the left turns it right
        on = np.flatnonzero(n)
        r = np.bincount(kind[on], weights=n[on], minlength=K) / size / STEP
        r[-2] = (n[sight].mean() - WEIGHT * n[slip].mean()) / STEP
        x += (r - x) * STEP / .1
        y = x.copy()
        y[-1] = eye.seen
        if i == 0:
            usual[:] = y
        d = y - usual
        usual += d * STEP / USUAL["attempt"]
        ahead += abs(err) < 60
        if i * STEP > 5:
            w = np.array([[abs(err) < 90], [True]])
            S, Q, M, count = S + w * trace * d, Q + w * (trace * d) ** 2, M + r, count + w
    return S, Q, M, count, ahead / (i + 1)


def score(rows):
    S, Q, M, n = [sum(r[k] for r in rows) for k in range(4)]
    m = S / n
    return m / np.sqrt(np.maximum(Q / n - m * m, 1e-12)), M / n[1]


if __name__ == "__main__":
    import pandas as pd
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, spots, seconds = time.time(), {"alone": (), "spots": SPOT}.get(sys.argv[1], tuple(sys.argv[1].split("+"))), float(sys.argv[2]) if len(sys.argv) > 2 else 110
    l02.ready([0])
    f = G["fly"]
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 4))) as pool:
        R = pool.map(go, [(s, spots, seconds) for s in range(4)], chunksize=1)
    (a, hz), (b, _) = score(R[:2]), score(R[2:])
    name, kind = np.unique(f.type.astype(str), return_inverse=True)
    d = pd.DataFrame(dict(type=np.append(name, ["SIGHT-SLIP", "PROGRAM"]), cells=np.append(np.bincount(kind), [0, 0]), hz=hz, choose=a[0], check=b[0], anywhere=(a[1] + b[1]) / 2))
    print(d.iloc[-2:].round(3).to_string(index=False))
    k = d[(d.hz > .3) & (d.cells > 0) & (d.type != "")]
    print(f"{sys.argv[1]}: program ahead {a[0, -1]:.3f} {b[0, -1]:.3f} anywhere {(a[1, -1] + b[1, -1]) / 2:.3f} | {len(k)} types active, whole brain {np.average(hz[:-2], weights=np.bincount(kind)):.3f} Hz | target ahead {np.mean([r[4] for r in R]):.2f} | halves agree r {np.corrcoef(k.choose, k.check)[0, 1]:.2f}")
    print(k.sort_values("choose", ascending=False).head(16).round(3).to_string(index=False))
    print("the other way round, less after a good attempt:\n", k.sort_values("choose").head(6).round(3).to_string(index=False, header=False))
    tx = np.append([str(f.tx[i]) for i in np.unique(kind, return_index=True)[1]], ["-", "-"])
    for q in ("dopamine", "octopamine", "serotonin"):
        w = d[(tx == q) & (d.type != "") & (d.hz > .1)]
        print(q, len(w), "types over .1 Hz:", w.sort_values("choose", ascending=False).round(3).head(8).to_numpy().tolist())
    known = d[d.type.str.match(r"(PAM|PPL|PPM|PAL)\d") & (d.hz > .1)]
    print("known", len(known), known.sort_values("choose", ascending=False).round(3).to_numpy().tolist())
    np.savez(f"out/lazo/teach_{sys.argv[1]}", type=d.type.to_numpy(str), tx=tx.astype(str), hz=hz, choose=a[0], check=b[0], anywhere=(a[1] + b[1]) / 2)
    print(round(time.time() - t), "s")
