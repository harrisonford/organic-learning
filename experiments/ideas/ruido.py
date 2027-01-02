"""H19: does a background of spontaneous firing make hunger's hand weigh less? Bench with spikes, nothing learns, no robot.
Every cell fires by itself at LEVEL Hz (the engine's `own`: the same rate for all cells, independent), so each cell receives a barrage through its real contacts.
A patch of the eye (8 LC10a cells of one side, drawn by lot, 60 Hz), with and without hunger (CL210 at 100 Hz). Read through the Fable line's cords (+ = turn left):
what serves = half the change in the turn asked when the patch goes from the left to the right; the hand = what is asked wherever the patch is (their mean).
With a background the whole brain is awake and a firing costs 10 to 30 times more: `ms` shortens the reading. The small arrays are kept in `save=` so the report can be printed again (`load=`).
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.   ruido.py CORD.npz [CORD.npz ...] [draws] [levels=0,0.5,2] [ms=1000] [hunger=100] [save=FILE.npz | load=FILE.npz]"""
import sys

import numpy as np

arg = lambda key, default: next((a[len(key) + 1:] for a in sys.argv[1:] if a.startswith(key + "=")), default)
CORDS = [a for a in sys.argv[1:] if a.endswith(".npz") and "=" not in a]
N, MS = next((int(a) for a in sys.argv[1:] if a.isdigit()), 3), float(arg("ms", "1000"))
LEVELS = [float(x) for x in arg("levels", "0,0.5,2").split(",")]
HUNGER = float(arg("hunger", "100"))                                                                     # Hz of the hunger cells
NAMED = ("DNge007", "DNge006", "DNge026", "DNg75", "DNg13", "DNa02")
ARMS = 6                                                                                                 # nothing, hunger, patch L, patch R, patch L + hunger, patch R + hunger


def measure():
    from recorte import WAY, fire

    from experiments.lazo.brain import Fly, Spikes
    fly = Fly()
    m, dn, sign = fly.graph(), np.load(CORDS[0])["dn"], fly.sign()
    m.data = m.data.astype("f4")
    cord = lambda s: s.sum(0) if s.ndim == 3 else s
    pull = np.stack([WAY @ cord(np.maximum(np.load(p)["s"], 0)) * sign[dn] / 100 for p in CORDS])        # cord x output cell
    eye, hunger, side = [fly.pick("LC10a", s) for s in ("left", "right")], fly.pick("CL210"), fly.side.astype(str)
    out = fly.kind == "descending"
    oL, oR = np.flatnonzero(out & (side == "left")), np.flatnonzero(out & (side == "right"))
    whole = Spikes(m)

    def drive(c, hz, hungry, own):
        cells = np.r_[np.asarray(c, int), hunger if hungry else []].astype(int)
        rate = np.r_[np.full(len(c), hz), np.full(len(hunger) if hungry else 0, HUNGER)]
        return cells, rate, (), (), None, own

    t, side_hz, named = np.zeros((N, len(LEVELS), ARMS, len(pull))), np.zeros((N, len(LEVELS), ARMS, 2)), np.zeros((N, len(LEVELS), 2, len(NAMED), 2))
    for s in range(N):
        rng = np.random.default_rng(100 + s)
        part = [rng.permutation(e)[:8] for e in eye]
        r = fire(whole, [d for own in LEVELS for d in (drive((), 0., 0, own), drive((), 0., 1, own), drive(part[0], 60., 0, own), drive(part[1], 60., 0, own),
                                                        drive(part[0], 60., 1, own), drive(part[1], 60., 1, own))], first=3001 + 1000 * s, ms=MS)
        r = r.T.reshape(len(LEVELS), ARMS, -1)
        t[s], side_hz[s] = r[:, :, dn] @ pull.T, np.stack([r[:, :, oL].sum(-1), r[:, :, oR].sum(-1)], -1)
        for j, name in enumerate(NAMED):
            for k, sd in enumerate(("left", "right")):
                named[s, :, :, j, k] = r[:, :2][:, :, fly.pick(name, sd)].mean(-1)
    return t, side_hz, named


def report(t, side_hz, named):
    """t: draw x level x arm x cord. side_hz: draw x level x arm x (left, right). named: draw x level x (rest, hunger) x name x (left, right)"""
    med = lambda x: np.median(x, -1)                                                                      # over the cords
    row = lambda v, f="+.3f": " ".join(format(float(x), f) for x in v)
    index = lambda a, b: (a - b) / max(abs(a) + abs(b), 1e-9)
    print(f"{len(t)} draws, {t.shape[-1]} cords (one firing read by all of them: the repeats are the draws), {MS:.0f} ms read. + = turn left. Median of the cords; in brackets each draw")
    base = {}
    for i, lv in enumerate(LEVELS):
        x = t[:, i]                                                                                       # draw x arm x cord
        gs, ls, gh, lh = (x[:, 2] - x[:, 3]) / 2, (x[:, 2] + x[:, 3]) / 2, (x[:, 4] - x[:, 5]) / 2, (x[:, 4] + x[:, 5]) / 2
        G, Hd = float(med(gh.mean(0))), float(med(lh.mean(0)))
        ratio = abs(Hd / G) if G else float("nan")
        base = base or dict(ratio=ratio, g=G)
        print(f"background {lv:g} Hz")
        print(f"   at rest the cords ask {med(x[:, 0].mean(0)):+.3f} [{row(med(x[:, 0]))}]; with hunger alone {med(x[:, 1].mean(0)):+.3f} [{row(med(x[:, 1]))}]")
        print(f"   sated:  what serves {med(gs.mean(0)):+.3f} [{row(med(gs))}], the hand {med(ls.mean(0)):+.3f} [{row(med(ls))}]")
        print(f"   hungry: what serves {G:+.3f} [{row(med(gh))}], the hand {Hd:+.3f} [{row(med(lh))}]; the hand over what serves {ratio:.2f} [{row(np.abs(med(lh) / med(gh)), '.2f')}]"
              + (f" = {ratio / base['ratio']:.2f} of its value with no background; what serves = {G / base['g']:.2f} of its value" if i else ""))
        L, R = side_hz[:, i, :, 0], side_hz[:, i, :, 1]                                                   # draw x arm
        dL, dR = L[:, 1] - L[:, 0], R[:, 1] - R[:, 0]
        print(f"   output cells in all, Hz: at rest left {L[:, 0].mean():.0f} right {R[:, 0].mean():.0f}; with hunger alone left {L[:, 1].mean():.0f} right {R[:, 1].mean():.0f}; "
              f"what hunger adds: left {dL.mean():.0f} right {dR.mean():.0f}, difference over sum {index(dL.mean(), dR.mean()):+.3f} [{row([index(a, b) for a, b in zip(dL, dR)])}]")
        nm = named[:, i].mean(0)                                                                          # (rest, hunger) x name x side
        print("   with hunger alone (at rest), Hz left·right: " + ", ".join(f"{n} {nm[1, j, 0]:.0f}·{nm[1, j, 1]:.0f} ({nm[0, j, 0]:.0f}·{nm[0, j, 1]:.0f})" for j, n in enumerate(NAMED)))


if __name__ == "__main__":
    if arg("load", ""):
        z = np.load(arg("load", ""))
        LEVELS, MS = list(z["levels"]), float(z["ms"])
        got = z["t"], z["side_hz"], z["named"]
    else:
        got = measure()
        if arg("save", ""):
            np.savez(arg("save", ""), t=got[0], side_hz=got[1], named=got[2], levels=LEVELS, ms=MS)
    report(*got)
