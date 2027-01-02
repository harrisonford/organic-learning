"""H19: does a background of spontaneous firing make hunger's hand weigh less? Bench with spikes, nothing learns, no robot.
Every cell fires by itself at LEVEL Hz (the engine's `own`: the same rate for all cells, independent), so each cell receives a barrage through its real contacts.
A patch of the eye (8 LC10a cells of one side, drawn by lot, 60 Hz), with and without hunger (CL210 at 100 Hz). Read through the Fable line's cords (+ = turn left):
what serves = half the change in the turn asked when the patch goes from the left to the right; the hand = what is asked wherever the patch is (their mean).
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.   ruido.py CORD.npz [CORD.npz ...] [draws] [levels=0,0.5,2]"""
import sys

import numpy as np

from recorte import WAY, fire

from experiments.lazo.brain import Fly, Spikes

CORDS = [a for a in sys.argv[1:] if a.endswith(".npz")]
N = next((int(a) for a in sys.argv[1:] if a.isdigit()), 3)
LEVELS = [float(x) for x in next((a[7:] for a in sys.argv[1:] if a.startswith("levels=")), "0,0.5,2").split(",")]
fly = Fly()
m, dn, sign = fly.graph(), np.load(CORDS[0])["dn"], fly.sign()
m.data = m.data.astype("f4")
cord = lambda s: s.sum(0) if s.ndim == 3 else s
pull = np.stack([WAY @ cord(np.maximum(np.load(p)["s"], 0)) * sign[dn] / 100 for p in CORDS])            # cord x output cell
eye, hunger, side = [fly.pick("LC10a", s) for s in ("left", "right")], fly.pick("CL210"), fly.side.astype(str)
out = fly.kind == "descending"
oL, oR = np.flatnonzero(out & (side == "left")), np.flatnonzero(out & (side == "right"))
NAMED = ("DNge007", "DNge006", "DNge026", "DNg75", "DNg13", "DNa02")
whole = Spikes(m)


def drive(c, hz, hungry, own):
    cells = np.r_[np.asarray(c, int), hunger if hungry else []].astype(int)
    rate = np.r_[np.full(len(c), hz), np.full(len(hunger) if hungry else 0, 100.)]
    return cells, rate, (), (), None, own


ARMS = 6                                                                                                 # nothing, hunger, patch L, patch R, patch L + hunger, patch R + hunger
t, side_hz, named = np.zeros((N, len(LEVELS), ARMS, len(pull))), np.zeros((N, len(LEVELS), ARMS, 2)), np.zeros((N, len(LEVELS), 2, len(NAMED), 2))
for s in range(N):
    rng = np.random.default_rng(100 + s)
    part = [rng.permutation(e)[:8] for e in eye]
    r = fire(whole, [d for own in LEVELS for d in (drive((), 0., 0, own), drive((), 0., 1, own), drive(part[0], 60., 0, own), drive(part[1], 60., 0, own),
                                                    drive(part[0], 60., 1, own), drive(part[1], 60., 1, own))], first=3001 + 1000 * s)
    r = r.T.reshape(len(LEVELS), ARMS, -1)
    t[s], side_hz[s] = r[:, :, dn] @ pull.T, np.stack([r[:, :, oL].sum(-1), r[:, :, oR].sum(-1)], -1)
    for j, name in enumerate(NAMED):
        for k, sd in enumerate(("left", "right")):
            named[s, :, :, j, k] = r[:, :2, fly.pick(name, sd)].mean(-1)
serves = lambda a, b: (t[:, :, a] - t[:, :, b]) / 2                                                       # draw x level x cord
hand = lambda a, b: (t[:, :, a] + t[:, :, b]) / 2
med = lambda x: np.median(x, -1)                                                                          # over the cords
row = lambda v, f="+.3f": " ".join(format(x, f) for x in v)
print(f"{N} draws, {len(pull)} cords (one firing read by all of them: the repeats are the draws). + = turn left. Median of the cords; in brackets each draw")
ratio0 = None
for i, lv in enumerate(LEVELS):
    gs, gh, ls, lh = med(serves(2, 3)), med(serves(4, 5)), med(hand(2, 3)), med(hand(4, 5))              # draw
    ratio = np.abs(med(hand(4, 5).mean(0)) / med(serves(4, 5).mean(0)))
    per = np.abs(lh / gh)
    ratio0 = ratio if i == 0 else ratio0
    print(f"background {lv:g} Hz")
    print(f"   at rest the cords ask {med(t[:, i, 0]).mean():+.3f} [{row(med(t[:, i, 0]))}]; with hunger alone {med(t[:, i, 1]).mean():+.3f} [{row(med(t[:, i, 1]))}]")
    print(f"   sated:  what serves {gs.mean():+.3f} [{row(gs)}], the hand {ls.mean():+.3f} [{row(ls)}]")
    print(f"   hungry: what serves {gh.mean():+.3f} [{row(gh)}], the hand {lh.mean():+.3f} [{row(lh)}]; the hand over what serves {ratio:.2f} [{row(per, '.2f')}]"
          + (f", {ratio / ratio0:.2f} of its value with no background; what serves, {med(serves(4, 5).mean(0)) / g0:.2f} of its value" if i else ""))
    if i == 0:
        g0 = med(serves(4, 5).mean(0))
    L, R = side_hz[:, i, :, 0].mean(0), side_hz[:, i, :, 1].mean(0)                                       # arm
    dL, dR = L[1] - L[0], R[1] - R[0]
    print(f"   output cells in all, Hz: at rest left {L[0]:.0f} right {R[0]:.0f}; with hunger alone left {L[1]:.0f} right {R[1]:.0f}; what hunger adds: left {dL:.0f} right {dR:.0f}, "
          f"difference over sum {(dL - dR) / (abs(dL) + abs(dR)):+.3f} [{row([(a - b) / (abs(a) + abs(b)) for a, b in zip(side_hz[:, i, 1, 0] - side_hz[:, i, 0, 0], side_hz[:, i, 1, 1] - side_hz[:, i, 0, 1])])}]")
    nm = named[:, i].mean(0)                                                                              # arm (rest, hunger) x name x side
    print("   with hunger alone (at rest), Hz left·right: " + ", ".join(f"{n} {nm[1, j, 0]:.0f}·{nm[1, j, 1]:.0f} ({nm[0, j, 0]:.0f}·{nm[0, j, 1]:.0f})" for j, n in enumerate(NAMED)))
