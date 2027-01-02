"""H20, a sizing: what does the fly's own stabilizing reflex ask through the robot's cords, and how much of hunger's hand could it take off as it is born?
Bench with spikes, nothing learns, no robot. The horizontal-system cells (HSN, HSE, HSS) of one side fire as they do when the body turns to the other side.
Arms: nothing; hunger (CL210 at 100 Hz); sated with the left or the right HS at 100 Hz; hungry with the left or the right HS at 25, 50 and 100 Hz.
Read through the Fable line's cords (+ = turn left). The small arrays are kept in `save=` so the report can be printed again (`load=`).
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.   endereza.py CORD.npz [CORD.npz ...] [draws] [save=FILE.npz | load=FILE.npz]"""
import sys

import numpy as np

arg = lambda key, default: next((a[len(key) + 1:] for a in sys.argv[1:] if a.startswith(key + "=")), default)
CORDS = [a for a in sys.argv[1:] if a.endswith(".npz") and "=" not in a]
N, RATES = next((int(a) for a in sys.argv[1:] if a.isdigit()), 3), (25., 50., 100.)
NAMED = ("DNa02", "DNp15", "DNge007", "DNg13")


def measure():
    from recorte import WAY, fire

    from experiments.lazo.brain import Fly, Spikes
    fly = Fly()
    m, dn, sign = fly.graph(), np.load(CORDS[0])["dn"], fly.sign()
    m.data = m.data.astype("f4")
    cord = lambda s: s.sum(0) if s.ndim == 3 else s
    pull = np.stack([WAY @ cord(np.maximum(np.load(p)["s"], 0)) * sign[dn] / 100 for p in CORDS])
    hs = [np.concatenate([fly.pick(t, s) for t in ("HSN", "HSE", "HSS")]).astype(int) for s in ("left", "right")]
    hunger, side, out = fly.pick("CL210"), fly.side.astype(str), fly.kind == "descending"
    oL, oR = np.flatnonzero(out & (side == "left")), np.flatnonzero(out & (side == "right"))
    print(f"HS cells: {len(hs[0])} left, {len(hs[1])} right; contacts they make onto output cells of their side and of the other: "
          + ", ".join(f"{n} {abs(m[h][:, a]).sum():.0f} and {abs(m[h][:, b]).sum():.0f}" for n, h, a, b in (("left", hs[0], oL, oR), ("right", hs[1], oR, oL))), flush=True)

    def drive(h, hz, hungry):
        cells = np.r_[h if h is not None else [], hunger if hungry else []].astype(int)
        return cells, np.r_[np.full(len(h) if h is not None else 0, hz), np.full(len(hunger) if hungry else 0, 100.)]

    arms = [drive(None, 0., 0), drive(None, 0., 1), drive(hs[0], 100., 0), drive(hs[1], 100., 0)] + [drive(h, r, 1) for h in hs for r in RATES]
    t, side_hz, named = np.zeros((N, len(arms), len(pull))), np.zeros((N, len(arms), 2)), np.zeros((N, len(arms), len(NAMED), 2))
    whole = Spikes(m)
    for s in range(N):
        r = fire(whole, arms, first=3001 + 1000 * s).T                                                    # arm x cell
        t[s], side_hz[s] = r[:, dn] @ pull.T, np.stack([r[:, oL].sum(-1), r[:, oR].sum(-1)], -1)
        for j, name in enumerate(NAMED):
            for k, sd in enumerate(("left", "right")):
                c = fly.pick(name, sd)
                named[s, :, j, k] = r[:, c].mean(-1) if len(c) else np.nan
    return t, side_hz, named


def report(t, side_hz, named):
    """t: draw x arm x cord. side_hz: draw x arm x (left, right). named: draw x arm x name x (left, right)"""
    med = lambda x: np.median(x, -1)                                                                      # over the cords
    row = lambda v, f="+.3f": " ".join(format(float(x), f) for x in v)
    both = lambda x: f"{float(med(x.mean(0))):+.3f} [{row(med(x))}]"
    print(f"{len(t)} draws, {t.shape[-1]} cords (one firing read by all of them: the repeats are the draws). + = turn left. Median of the cords; in brackets each draw")
    hand = t[:, 1]
    print(f"at rest the cords ask {both(t[:, 0])}; hunger's hand {both(hand)}")
    print(f"sated, HS at 100 Hz: the left ones ask {both(t[:, 2])}, the right ones ask {both(t[:, 3])}")
    for k, name in enumerate(("left", "right")):
        for j, hz in enumerate(RATES):
            add = t[:, 4 + 3 * k + j] - hand
            share = -med(add) / med(hand)
            print(f"hungry, the {name} HS at {hz:.0f} Hz add {both(add)}; share of the hand taken off {float(-med(add.mean(0)) / med(hand.mean(0))):+.2f} [{row(share, '+.2f')}]")
    for i, name in ((0, "at rest"), (1, "hunger"), (2, "sated, left HS 100"), (3, "sated, right HS 100"), (6, "hungry, left HS 100"), (9, "hungry, right HS 100")):
        nm = named[:, i].mean(0)
        print(f"   {name:21} output cells in all, Hz: left {side_hz[:, i, 0].mean():.0f} right {side_hz[:, i, 1].mean():.0f} | left·right: " + ", ".join(f"{n} {nm[j, 0]:.0f}·{nm[j, 1]:.0f}" for j, n in enumerate(NAMED)))


if __name__ == "__main__":
    if arg("load", ""):
        z = np.load(arg("load", ""))
        got = z["t"], z["side_hz"], z["named"]
    else:
        got = measure()
        if arg("save", ""):
            np.savez(arg("save", ""), t=got[0], side_hz=got[1], named=got[2])
    report(*got)
