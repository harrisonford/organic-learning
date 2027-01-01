"""VES041 holds back both CB0757 (-184 mV). In the fly its activity goes with fewer search turns in flight (Ros 2024). Could it be what stops the see-saw once the target is ahead?
1. place: brain at birth, body held, the target swings 10 deg around a place. Rate of VES041, and the mean mV that all its firing inputs give to VES041 and to the six.
2. brake: the six lit with 14 mV as in L68, VES041 made to fire at HZ. Do they fall silent, and does the turn?
look.sh -m experiments.lazo.look_brake place|brake"""
import multiprocessing as mp
import sys
import time

import numpy as np

from . import l02, l55, l68
from .world import STEP, Motion, Rover

G, TAU = l02.G, .005                                            # s, decay of the synaptic current: a steady input of R Hz and w mV gives R w TAU mV


def place(az):
    f, lc = G["fly"], G["lc"]
    b, body, eye, N = G["net"][0].twin(78), Rover(), Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), np.zeros(f.n if hasattr(f, "n") else len(f.ids))
    S = 300
    for i in range(S):
        body.place(az + 10 * np.sin(2 * np.pi * i * STEP / .8), .55)   # up to 78 deg/s
        body.mj.mj_forward(body.model, body.d)
        n = b.run(STEP * 1e3, lc, eye(body.look()) * 100.)
        if i >= 50:
            N += n
    return az, N / ((S - 50) * STEP)


def brake(job):
    hz, seed = job
    f, b = G["fly"], G["net"][0].twin(780 + seed)
    C, v = np.flatnonzero(np.isin(f.type, l68.SIX if hasattr(l68, "SIX") else ("CB0757", "LAL124"))), np.flatnonzero(f.type == "VES041")
    rng, z, tired, X = np.random.default_rng(seed), np.zeros(len(C)), np.zeros(len(C)), []
    for _ in range(500):
        z += -z * STEP / .1 + np.sqrt(2 * STEP / .1) * rng.normal(size=len(C)) * l55.NOISE
        n = b.run(STEP * 1e3, v, np.full(len(v), hz, "f4"), C, 14 + z - l55.TIRE * tired)
        tired += (n[C] / STEP / 100 - tired) * STEP / l55.TAU
        X.append([*(n[C] / STEP), n[v].mean() / STEP])
    return hz, seed, f.type[C], np.mean(X[50:], 0)


if __name__ == "__main__":
    t = time.time()
    l02.ready([0])
    f, m = G["fly"], G["net"][0]
    with mp.get_context("fork").Pool(5) as q:
        if sys.argv[1] == "place":
            v, groups = np.flatnonzero(f.type == "VES041"), {"CB0757": None, "LAL124": None}
            src = np.repeat(np.arange(m.n), np.diff(m.ptr))
            at = {x: np.flatnonzero(f.type == x) for x in ("VES041", "CB0757", "LAL124")}
            for az, r in q.imap(place, (0, 20, 45, 90, 135, 180, -20, -45, -90, -135), chunksize=1):
                line = [f"{az:>5}  VES041 {r[v].round(1).tolist()} Hz  AOTU025 {r[f.type == 'AOTU025'].round(1).tolist()}"]
                for x, c in at.items():
                    k = np.isin(m.dst, c)
                    g = r[src[k]] * m.w[k] * TAU
                    s = np.array([f.side[i] == "left" for i in m.dst[k]])
                    line.append(f"{x} gets L {g[s & (g > 0)].sum() / max(1, (f.side[c] == 'left').sum()):.1f} {g[s & (g < 0)].sum() / max(1, (f.side[c] == 'left').sum()):.1f}, R {g[~s & (g > 0)].sum() / max(1, (f.side[c] != 'left').sum()):.1f} {g[~s & (g < 0)].sum() / max(1, (f.side[c] != 'left').sum()):.1f} mV")
                print(" | ".join(line), flush=True)
        else:
            R = {}
            for hz, s, ty, x in q.imap(brake, [(h, s) for h in (0., 20., 50., 100.) for s in range(3)], chunksize=1):
                R.setdefault(hz, []).append(x)
                if s == 2:
                    y = np.mean(R[hz], 0)
                    print(f"VES041 asked {hz:g} Hz, fires {y[-1]:.1f}:", {a: round(float(y[:-1][ty == a].mean()), 1) for a in ("CB0757", "LAL124")}, "Hz", flush=True)
    print(round(time.time() - t), "s")
