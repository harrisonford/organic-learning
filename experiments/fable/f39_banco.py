"""F39 · Bench: the comparison of F37 with the goal's bump set so that the PFL3 fire what they fire in the fly. No robot, nothing learns;
programmed firing is a bench control.

In F37 the model's PFL3 compared heading with goal at 1 to 5 Hz. In the fly a PFL3 cell fires 15 to 73 Hz at its best heading (median 52;
source data of Mussells Pires et al. 2024, doi 10.1038/s41586-023-07006-3), and that paper and Westeinde et al. 2024
(doi 10.1038/s41586-024-07039-2) take the goal's input as a cosine over the whole fan. The firing of FC2 is not known, so it is a given:
here it is a cosine, rate = A * (1 + cos(place - goal)) / 2, and A is the one that makes the median PFL3 cell fire 52 Hz at its best heading
with the goal at 0 (found by halving between 25 and 200 Hz; the turn is not looked at). The heading's bump is F37's.

Then, at that A and with goals not used to set it (45, 135, -135, -45): twelve headings each, F37's readings. And F37's own bumps with hunger
on (CL210 at 100 Hz): in the fly the goal's signal grows with walking.

python -m experiments.fable.f39_banco CORD.npz,...
"""
import json
import sys

import numpy as np

from .brujula import FILE
from .cordon import FULL
from .dulce import fire
from .f01 import G, ready
from .f06 import own
from .f19 import WALK
from .f37_banco import HEADINGS, bump, wave
from .sentidos import WAY

TARGET, LOW, HIGH = 52., 25., 200.
GOALS = (45, 135, -135, -45)


def cosine(places, centre, peak):
    return peak * (1 + np.cos(np.radians(places - centre))) / 2


def crossing(diff, goal):
    """heading where left minus right goes from + to -, nearest the goal, and how far from it (deg)"""
    best = None
    for k in range(len(HEADINGS)):
        a, b = diff[k], diff[(k + 1) % len(HEADINGS)]
        if a > 0 >= b:
            at = HEADINGS[k] + 30 * a / (a - b)
            off = (at - goal + 180) % 360 - 180
            best = (at, off) if best is None or abs(off) < abs(best[1]) else best
    return best or (float("nan"), float("nan"))


if __name__ == "__main__":
    ready([0])
    f, dn, net = G["fly"], G["dn"], G["net"][0]
    sign, brain = G["sign"][dn], own(net, 3001)
    place = {k: {int(i): a for i, a in v.items()} for k, v in json.loads(FILE.read_text()).items()}
    index = {int(i): n for n, i in enumerate(f.ids)}
    epg, at = np.array([index[i] for i in place["EPG"]]), np.array(list(place["EPG"].values()))
    fc2, goal = np.array([index[i] for i in place["FC2"]]), np.array(list(place["FC2"].values()))
    walk = np.flatnonzero(f.type == WALK)
    out = np.zeros(f.n, bool)
    out[dn] = True
    pfl3 = np.flatnonzero(f.type == "PFL3")
    to = np.array([[np.abs(net.w[net.ptr[i]:net.ptr[i + 1]])[out[net.dst[net.ptr[i]:net.ptr[i + 1]]] & (f.side[net.dst[net.ptr[i]:net.ptr[i + 1]]] == s)].sum() for s in ("left", "right")] for i in pfl3])
    left, right = pfl3[to[:, 0] > to[:, 1]], pfl3[to[:, 1] > to[:, 0]]

    def best(peak):
        r = np.array([fire(brain, np.r_[epg, fc2], np.r_[bump(at, h), cosine(goal, 0, peak)], 2.)[pfl3] for h in HEADINGS])
        return float(np.median(r.max(0))), r.max(0)

    top, each = best(HIGH)
    print(f"the goal's cosine at {HIGH:.0f} Hz: the median PFL3 cell fires {top:.1f} Hz at its best heading (cells {each.min():.0f} to {each.max():.0f})", flush=True)
    if top < TARGET:
        peak = HIGH
    else:
        lo, hi = LOW, HIGH
        for _ in range(6):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if best(mid)[0] < TARGET else (lo, mid)
        peak = (lo + hi) / 2
        top, each = best(peak)
    print(f"goal's cosine used: {peak:.0f} Hz; the median PFL3 cell then fires {top:.1f} Hz at its best heading (cells {each.min():.0f} to {each.max():.0f}); in the fly 52 (15 to 73)", flush=True)
    eye = [np.flatnonzero((f.type == "LC10a") & (f.side == s)) for s in ("left", "right")]
    unit_l, unit_r = (fire(brain, c, np.full(len(c), 20.), 3.)[dn] for c in eye)
    ws = [(lambda w: w.sum(0) if w.ndim == 3 else w)(np.maximum(0, np.load(p)["s"])) for p in sys.argv[1].split(",")]
    turn = lambda w, hz: float(WAY @ (w @ (hz * sign / FULL)))
    fwd = lambda w, hz: float(np.array([1, -1, 1, -1]) @ (w @ (hz * sign / FULL)))
    units = [(turn(w, unit_l) - turn(w, unit_r)) / 2 for w in ws]
    typ, side = f.type[dn], f.side[dn]
    a02 = [np.flatnonzero((typ == "DNa02") & (side == s)) for s in ("left", "right")]
    none = (np.zeros(0, int), np.zeros(0))
    arms = [(f"goal {g:+4d}", g, (fc2, cosine(goal, g, peak)), none) for g in GOALS] + [("no goal", 0, none, none)] + \
           [("F37's bumps, goal +0", 0, (fc2, bump(goal, 0)), none), ("F37's bumps, goal +0, hungry", 0, (fc2, bump(goal, 0)), (walk, np.full(len(walk), 100.)))]
    keep = {}
    for name, g, (gc, gr), (hc, hr) in arms:
        rows = []
        for h in HEADINGS:
            r = fire(brain, np.r_[epg, gc, hc], np.r_[bump(at, h), gr, hr], 3.)
            rows.append([r[left].mean(), r[right].mean(), r[dn][a02[0]].sum(), r[dn][a02[1]].sum(), np.median([fwd(w, r[dn]) for w in ws]), r[pfl3].max()] + [turn(w, r[dn]) / u for w, u in zip(ws, units)])
        rows = np.array(rows)
        keep[name] = rows
        t = rows[:, 6:]
        fits = np.array([wave(t[:, k]) for k in range(t.shape[1])])
        mid = wave(np.median(t, 1))
        x, off = crossing(rows[:, 0] - rows[:, 1], g)
        zero = [(mid[2] + s + 180) % 360 - 180 for s in (90, -90)]
        print(f"\n{name}: headings {HEADINGS[0]} to {HEADINGS[-1]}")
        print("  PFL3 to the left, Hz : " + " ".join(f"{v:5.1f}" for v in rows[:, 0]))
        print("  PFL3 to the right, Hz: " + " ".join(f"{v:5.1f}" for v in rows[:, 1]))
        print(f"  left minus right goes from + to - at {x:+.0f} deg, {off:+.0f} from the goal; the most active PFL3 cell fires up to {rows[:, 5].max():.0f} Hz")
        print("  DNa02 left - right   : " + " ".join(f"{v:+5.0f}" for v in rows[:, 2] - rows[:, 3]))
        print("  turn, median cord    : " + " ".join(f"{v:+5.2f}" for v in np.median(t, 1)))
        print("  push, median cord    : " + " ".join(f"{v:+5.2f}" for v in rows[:, 4]))
        print(f"  one wave, median cord: lean {mid[0]:+.2f}, size {mid[1]:.2f}, top at {mid[2]:+.0f} deg (top minus goal {(mid[2] - g + 180) % 360 - 180:+.0f}; zero at {zero[0]:+.0f} and {zero[1]:+.0f}), holds {mid[3]:.2f} of the spread; "
              f"each cord: size {fits[:, 1].min():.2f} to {fits[:, 1].max():.2f}, top {fits[:, 2].min():+.0f} to {fits[:, 2].max():+.0f}; the turn changes sign over the headings: {'yes' if np.median(t, 1).min() < 0 < np.median(t, 1).max() else 'no'}", flush=True)
    only = np.array([[turn(w, fire(brain, fc2, cosine(goal, g, peak), 3.)[dn]) / u for w, u in zip(ws, units)] for g in GOALS])
    print("\ngoal with no compass, turn, median cord, goals " + " ".join(f"{g:+d}" for g in GOALS) + ": " + " ".join(f"{v:+.2f}" for v in np.median(only, 1)))
    np.savez_compressed("out/fable/sentidos/f39.npz", headings=HEADINGS, goals=np.array(GOALS), peak=peak, only=only, **{"".join(c if c.isalnum() else "_" for c in k): v for k, v in keep.items()})
