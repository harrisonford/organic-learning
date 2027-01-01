"""H6: how much of the fly's brain can be cut away before the turns it never practised are lost? Averages on the fly's map, no spikes, nothing lived.
Each cell has a mean rate. Its mean voltage is the sum of its inputs (.275 mV a contact, 5 ms synapses) and its spread comes from the same inputs; the rate is that of a
leaky cell of 20 ms, threshold 7 mV, 2.2 ms of rest: the numbers of the fly the other lines run. Nothing is fitted. It is checked first against the spikes the Fable line
saved for 50 visual types (VISUAL.npz). The turn is read through two cords that line finished with LC10a alone. The eye cells and the output cells are never cut.
Ways to cut (share kept): lost contacts, lost cells, a lump (cells nearest to a random one, as a block of tissue), and only the cells that carry the turns.
"fed": every cell scales what it still gets back up to the contacts it was born with, ten times at most (synaptic scaling, one local rule).
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.
  recorte.py VISUAL.npz CORD.npz CORD.npz check | contacts .5 [fed] [seed] | cells .5 [fed] [seed] | lump .5 [fed] [seed] | path .01 [fed]"""
import sys

import numpy as np

from experiments.lazo.brain import Fly

AWAY, TOWARDS = ("LPLC2", "LPLC1", "LC4", "LC6", "LC16", "LC15", "LC22", "LC12"), ("LC10a", "LC10d")
WAY, Z, P = np.array([-1, 1, 1, -1]), *np.polynomial.hermite_e.hermegauss(7)
P = P / P.sum()


def rate(mu, sd):
    out = 0
    for z, p in zip(Z, P):
        x = np.maximum(mu + sd * z, 0)
        with np.errstate(divide="ignore", invalid="ignore"):
            out = out + p * np.where(x > 7, 1e3 / (2.2 + 20 * np.log(x / np.maximum(x - 7, 1e-6))), 0)
    return out


def settle(m, drives, keep, feed, steps=36, last=12, few=24):
    if len(drives) > few:                                                       # a few at a time, to stay small in memory
        return np.concatenate([settle(m, drives[i:i + few], keep, feed, steps, last) for i in range(0, len(drives), few)], 1)
    """mean rate of every cell for each drive (a set of cells made to fire at a rate)"""
    r, total = np.zeros((m.shape[0], len(drives)), "f4"), 0
    for s in range(steps):
        for k, (cells, hz) in enumerate(drives):
            r[cells, k] = np.maximum(r[cells, k], hz)
        on = np.flatnonzero(r.max(1) > .1)
        sub = m[on]
        mu = .275 * .005 * (sub.T @ r[on]) * feed[:, None]
        sub.data = sub.data ** 2
        sd = np.sqrt(.275 ** 2 * .0005 * (sub.T @ r[on])) * feed[:, None]
        r = np.where(keep[:, None], r + .5 * (rate(mu, sd) - r), 0).astype("f4")
        if s >= steps - last:
            total = total + r / last
    return total


def turns(r, types, sign, cords, full=1.):
    """r: output cell x (type, side). Turn towards the side that fires in units of LC10a at 20 Hz (the last two columns), mean of both sides, for each cord"""
    t = np.stack([WAY @ (w @ (r * sign[:, None])) for w in cords], 1)
    unit = (t[-2] - t[-1]) / 2
    return np.stack([(t[2 * k] - t[2 * k + 1]) / 2 / np.where(np.abs(unit) > 1e-9, unit, np.nan) for k in range(len(types))]), unit


if __name__ == "__main__":
    vis, cords, job = np.load(sys.argv[1], allow_pickle=True), [np.maximum(np.load(p)["s"], 0) for p in sys.argv[2:4]], sys.argv[4:]
    fly = Fly()
    m, dn, sign = fly.graph(), vis["dn"], vis["sign"]
    m.data = m.data.astype("f4")
    what, seed = job[0], next((int(a) for a in job[2:] if a.isdigit()), 0)
    share, fed = float(job[1]) if what != "check" else 1., "fed" in job
    types = list(vis["types"]) if what == "check" else list(AWAY + TOWARDS)
    drives = [(fly.pick(t, s), 100.) for t in types for s in ("left", "right")] + [(fly.pick("LC10a", s), 20.) for s in ("left", "right")]
    rng, n = np.random.default_rng(seed), fly.n
    born = np.asarray(abs(m).sum(0)).ravel()
    keep, cable = np.ones(n, bool), np.isin(fly.kind, ("visual_projection", "descending"))
    inner = np.flatnonzero(~cable & (fly.kind != "optic"))
    if what in ("cells", "lump", "path"):
        keep[~cable] = False
    if what == "cells":
        keep[rng.choice(inner, round(share * len(inner)), replace=False)] = True
    elif what == "lump":
        at = fly.cells[["pos_x", "pos_y", "pos_z"]].to_numpy(float) * [4, 4, 40]
        centre = at[rng.choice(inner[fly.kind[inner] == "central"])]
        keep[inner[np.argsort(np.linalg.norm(at[inner] - centre, axis=1))[:round(share * len(inner))]]] = True
    elif what == "path":
        r = settle(m, drives, np.ones(n, bool), np.ones(n, "f4"))
        pull = np.zeros(n, "f4")
        pull[dn] = np.abs(WAY @ cords[0]) + np.abs(WAY @ cords[1])
        part = abs(m) / 1.
        part.data = part.data / np.maximum(1, born)[part.indices]
        one = part @ pull
        use = r.max(1) * (one + part @ one)
        print(f"cells inside that fire over 5 Hz in some test: {(r[inner].max(1) > 5).sum()} of {len(inner)}")
        keep[inner[np.argsort(-use[inner])[:round(share * len(inner))]]] = True
        del part
    elif what == "contacts":
        m.data = np.sign(m.data) * rng.binomial(np.abs(m.data).astype(int), share).astype("f4")
    feed = np.ones(n, "f4")
    if fed:
        feed = np.clip(born / np.maximum(1, np.asarray(abs(m[keep]).sum(0)).ravel()), 1, 10).astype("f4")
    r = settle(m, drives, keep, feed)[dn]
    t, unit = turns(r, types, sign, cords)
    if what == "check":
        real = np.concatenate([vis["rate"].transpose(0, 1, 2).reshape(-1, len(dn)), vis["unit"]]).T
        u, _ = turns(real, types, sign, cords)
        rank = lambda v: np.argsort(np.argsort(v))
        print(f"output cells over 5 Hz, LC10a at 20 Hz: {(r[:, -2:] > 5).sum(0)} here, {(real[:, -2:] > 5).sum(0)} with spikes")
        print(f"rate of each output cell, all tests: correlation {np.corrcoef(r.ravel(), real.ravel())[0, 1]:.2f} | turn: rank correlation over 50 types {np.corrcoef(rank(t.mean(1)), rank(u.mean(1)))[0, 1]:.2f}")
        for k in np.argsort(u.mean(1)):
            if np.abs(u[k]).max() > .1 or np.abs(t[k]).max() > .1:
                print(f"  {types[k]:8} spikes {u[k][0]:+.2f} {u[k][1]:+.2f} | averages {t[k][0]:+.2f} {t[k][1]:+.2f}")
        sys.exit()
    want = np.array([-1] * len(AWAY) + [1] * len(TOWARDS))
    ok = (want[:, None] * t > .1).all(1)
    print(f"{what} {share} {'fed' if fed else 'not fed'} seed {seed} | inside cells kept {keep[inner].sum()} | turns kept: away {ok[:8].sum()} of 8, towards {ok[8:].sum()} of 2"
          f" | unit {unit[0]:+.1f} {unit[1]:+.1f} | " + " ".join(f"{a} {x[0]:+.2f} {x[1]:+.2f}" for a, x in zip(types, t)))
