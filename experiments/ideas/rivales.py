"""What breaks the tie between two targets? Two looks at the fly's wiring and one sum. No life.

1. Does an output cell of one eye hold back the other eye's? Contacts from AOTU041 and AOTU019, by side. And who silences the eye: PFL3 and AOTU042.
2. Where does each output cell listen? Contacts from LC10a per LC10a cell, by how far from the front that cell looks.
3. With an eye that sees only motion away from the front, two targets S degrees apart and a pull W(angle): the middle holds if W grows outward and
   gives way if W falls. Turning is the pull of both eyes; the targets move together and the noise is the same for every W.

  python -m experiments.ideas.rivales        needs experiments/lazo of the plasticity line (branch loop/plasticidad/lazo-cerrado, d9c35c4) and its data"""
import numpy as np
from scipy import sparse

from experiments.lazo import l02
from experiments.lazo.brain import DATA, Fly

BINS = np.array([0, 20, 40, 60, 90, 130])


def choose(w, apart, lives=400, seconds=60, dt=.02, gain=3., seed=0, hush=0., push=0., until=1e9, start=None, lean=0.):
    """share of lives that spend half their time at one target and a fifth more than in the middle (the reading of L113), and time in the middle.
    hush: how much the right eye is silenced; push: deg/s towards the left whatever is seen; both until that second. Then: time at the left target.
    start: where it looks at birth, deg; lean: deg by which this brain misses a single target, to the left. With a start, returns where each life ends (last 10 s)."""
    rng, at, near, end = np.random.default_rng(seed), np.full(lives, float(start or 0)), max(10., apart / 6), 0.
    seen, own, phase = np.zeros((3, lives)), np.zeros(lives), rng.uniform(0, 2 * np.pi, lives)
    for k in range(round(seconds / dt)):
        v = 30 * np.cos(k * dt * 2 * np.pi / 6 + phase) - own + 40 * rng.normal(size=lives)        # deg/s: how the image slips towards the left
        pull = 0.
        for s in (1, -1):
            a = s * apart / 2 + lean - at
            pull = pull + w(np.abs(a)) * np.where(a > 0, np.maximum(0, v), -(1 - hush * (k * dt < until)) * np.maximum(0, -v)) * (np.abs(a) < 130)
        own += (gain * pull + push * (k * dt < until) - own) * dt / .1
        at += own * dt - 30 * np.cos(k * dt * 2 * np.pi / 6 + phase) * dt
        end = end + at * dt / 10 * (k * dt >= seconds - 10)
        if k * dt > 5:
            seen += np.abs(at - apart / 2) < near, np.abs(at + apart / 2) < near, np.abs(at) < near
    if start is not None:
        return end
    seen /= (seconds - 5) / dt
    top = seen[:2].max(0)
    return np.mean((top >= .5) & (top >= seen[2] + .2)), seen[2].mean(), seen[0].mean()



def keeps(w, apart, **kw):
    """the measure of L117: the same life begun looking at each target. Distance between the two ends over the distance between the targets: 1, it stays
    with the one it was looking at; 0, where it began is forgotten. Median life."""
    a, b = (choose(w, apart, 150, 40, start=s * apart / 2, **kw) for s in (1, -1))
    return np.median((a - b) / apart), np.mean((a > 0) & (b > 0)), np.mean((a < 0) & (b < 0))


if __name__ == "__main__":
    fly = Fly()
    m = sparse.load_npz(DATA / "r01b/counts.npz").tocsr().astype("f8")
    m.data[m.data < 5] = 0
    (az, _, _), sign = l02.views(fly, fly.graph()), fly.sign()
    outs = ("AOTU019", "AOTU025", "AOTU023", "AOTU027", "AOTU015a", "AOTU015b", "AOTU041")
    print("cell | inputs | LC10a of its eye | AOTU041 of its side, of the other | AOTU019 of the other side")
    for t in outs[:-1]:
        for side, other in (("left", "right"), ("right", "left")):
            to = m[:, fly.pick(t, side)]
            print(f"{t} {side} | {to.sum():.0f} | {to[fly.pick('LC10a', side)].sum():.0f} | {to[fly.pick('AOTU041', side)].sum():.0f}, {to[fly.pick('AOTU041', other)].sum():.0f} | {to[fly.pick('AOTU019', other)].sum():.0f}")
    real = {t: np.zeros(5) for t in outs}
    print("contacts from each LC10a cell, by where it looks (deg from the front):", *(f"{a}-{b}" for a, b in zip(BINS, BINS[1:])))
    for side in ("left", "right"):                                                                # both eyes measure outward from the front
        lc = fly.pick("LC10a", side)
        out = np.where(az[lc] < 0, 9, np.digitize(az[lc], BINS) - 1)
        print(side, "cells per band:", *(np.sum(out == k) for k in range(5)), "| across the midline:", np.sum(az[lc] < 0))
        for t in outs:
            to = np.asarray(m[lc][:, fly.pick(t, side)].sum(1)).ravel()
            real[t] += [to[out == k].mean() / 2 if (out == k).any() else 0 for k in range(5)]
            print(f"  {t} {side} |", *(f"{to[out == k].mean():.1f}" if (out == k).any() else "-" for k in range(5)))
    mid = (BINS[:-1] + BINS[1:]) / 2
    pulls = {"even": lambda a: np.ones_like(a), "falls outward": lambda a: np.exp(-a / 40), "grows outward": lambda a: a / 65}
    pulls.update({f"as {t} listens": (lambda y: lambda a: np.interp(a, mid, y / y.mean()))(real[t]) for t in outs[:3]})
    print("pull | share of lives that choose, and time in the middle, with targets 40, 80, 120 deg apart")
    for name, w in pulls.items():
        print(name, "|", " | ".join("%.2f %.2f" % choose(w, s)[:2] for s in (40, 80, 120)))
    print("keeps (L117): does a life stay with the target it began looking at? 1 yes, 0 forgotten | with a fixed turn of 0, 10, 20 deg/s on top")
    pulls["as AOTU019 and AOTU025 together listen"] = (lambda y: lambda a: np.interp(a, mid, y / y.mean()))(real["AOTU019"] + real["AOTU025"])
    for name, w in pulls.items():
        print(name, "|", " | ".join(" ".join("%.2f" % keeps(w, s, push=p)[0] for p in (0., 10., 20.)) for s in (40, 80, 120)))
    print("the same with a hand on the scale | time at the left target, in the middle")
    for name in list(pulls)[3:5] + list(pulls)[-1:]:
        for how, kw in (("nothing", {}), ("right eye half silenced", dict(hush=.5)), ("push of 20 deg/s", dict(push=20.)), ("right eye silenced, 5 s only", dict(hush=.9, until=5))):
            print(name, "|", how, "|", " | ".join("%.2f %.2f" % choose(pulls[name], s, 150, 40, **kw)[2:0:-1] for s in (40, 80, 120)))
    print("who tells the eye to be quiet: contacts from PFL3 and LC10a onto AOTU042, and from AOTU042 onto LC10a")
    n = lambda a, x, b, y: m[fly.pick(a, x)][:, fly.pick(b, y)].sum()
    for x, y in (("left", "right"), ("right", "left")):
        print(f"  PFL3 {y} -> AOTU042 {x} {n('PFL3', y, 'AOTU042', x):.0f}, DNa02 {x} {n('PFL3', y, 'DNa02', x):.0f}, AOTU019 {x} {n('PFL3', y, 'AOTU019', x):.0f} |",
              f"LC10a {y} -> AOTU042 {x} {n('LC10a', y, 'AOTU042', x):.0f}, LC10a {x} -> it {n('LC10a', x, 'AOTU042', x):.0f} | AOTU042 {x} -> LC10a {y} {n('AOTU042', x, 'LC10a', y):.0f}, LC10a {x} {n('AOTU042', x, 'LC10a', x):.0f}")
    print("where they send: the biggest targets that steer or descend, contacts (sign of the sender)")
    for t in outs[:3]:
        for side in ("left", "right"):
            to = np.asarray(m[fly.pick(t, side)].sum(0)).ravel() * np.isin(fly.kind, ("descending",))
            top = np.argsort(-to)[:5]
            print(f"  {t} {side} {'+' if sign[fly.pick(t, side)][0] > 0 else '-'}:", ", ".join(f"{fly.type[j]} {fly.side[j]} {to[j]:.0f}" for j in top if to[j]))
