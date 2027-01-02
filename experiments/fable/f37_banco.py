"""F37 · Bench: does the fly's brain, in this model, compare a heading with a goal by itself? No robot, nothing learns; programmed firing is a
bench control.

The places on the ring come from the wiring alone (brujula.py, brujula.json, committed before this ran). The heading H is a bump of firing on
the EPG cells, the goal G a bump on the FC2 cells (Mussells Pires et al. 2024, doi 10.1038/s41586-023-07006-3, set the goal so with light):
rate = PEAK * exp(K * (cos(place - centre) - 1)), half height 45 degrees from the centre. Twelve headings for each of four goals, 3 s each; the
compass with no goal; the goal with no compass; and the compass with the places dealt at random among the EPG cells.

Read: the firing of the PFL3 that project to each side, DNa02 of each side, and the turn asked through each cord in units of what the LC10a of
one side ask at 20 Hz (+ = left). For each goal the turn over the twelve headings is fitted with one wave, turn = lean + size * cos(H - top).

python -m experiments.fable.f37_banco CORD.npz,...
"""
import json
import sys

import numpy as np

from .brujula import FILE
from .cordon import FULL
from .dulce import fire
from .f01 import G, ready
from .f06 import own
from .sentidos import WAY

PEAK, K = 100., np.log(2) / (1 - np.cos(np.pi / 4))
HEADINGS, GOALS = np.arange(-180, 180, 30), (0, 90, 180, -90)


def bump(places, centre):
    return PEAK * np.exp(K * (np.cos(np.radians(places - centre)) - 1))


def wave(turn):
    """lean, size, top (deg) of one wave over the headings, and the share of the spread it holds"""
    h = np.radians(HEADINGS)
    a, b = 2 * np.mean(turn * np.cos(h)), 2 * np.mean(turn * np.sin(h))
    fit = turn.mean() + a * np.cos(h) + b * np.sin(h)
    return turn.mean(), np.hypot(a, b), np.degrees(np.arctan2(b, a)), 1 - ((turn - fit) ** 2).sum() / max(((turn - turn.mean()) ** 2).sum(), 1e-12)


if __name__ == "__main__":
    ready([0])
    f, dn, net = G["fly"], G["dn"], G["net"][0]
    sign, brain = G["sign"][dn], own(net, 3001)
    place = {k: {int(i): a for i, a in v.items()} for k, v in json.loads(FILE.read_text()).items()}
    index = {int(i): n for n, i in enumerate(f.ids)}
    epg, at = np.array([index[i] for i in place["EPG"]]), np.array(list(place["EPG"].values()))
    fc2, goal = np.array([index[i] for i in place["FC2"]]), np.array(list(place["FC2"].values()))
    out = np.zeros(f.n, bool)
    out[dn] = True
    pfl3 = np.flatnonzero(f.type == "PFL3")
    to = np.array([[np.abs(net.w[net.ptr[i]:net.ptr[i + 1]])[out[net.dst[net.ptr[i]:net.ptr[i + 1]]] & (f.side[net.dst[net.ptr[i]:net.ptr[i + 1]]] == s)].sum() for s in ("left", "right")] for i in pfl3])
    left, right = pfl3[to[:, 0] > to[:, 1]], pfl3[to[:, 1] > to[:, 0]]
    d7 = np.flatnonzero(f.type == "Delta7")
    print(f"EPG {len(epg)}, FC2 {len(fc2)}, PFL3 to the left {len(left)}, to the right {len(right)}; Delta7 exciting {int((G['sign'][d7] > 0).sum())}, inhibiting {int((G['sign'][d7] < 0).sum())}")
    eye = [np.flatnonzero((f.type == "LC10a") & (f.side == s)) for s in ("left", "right")]
    unit_l, unit_r = (fire(brain, c, np.full(len(c), 20.), 3.)[dn] for c in eye)
    ws = [(lambda w: w.sum(0) if w.ndim == 3 else w)(np.maximum(0, np.load(p)["s"])) for p in sys.argv[1].split(",")]
    turn = lambda w, hz: float(WAY @ (w @ (hz * sign / FULL)))
    units = [(turn(w, unit_l) - turn(w, unit_r)) / 2 for w in ws]
    typ, side = f.type[dn], f.side[dn]
    a02 = [np.flatnonzero((typ == "DNa02") & (side == s)) for s in ("left", "right")]
    shuffled = np.random.default_rng(37).permutation(at)
    arms = [(f"goal {g:+4d}", at, g) for g in GOALS] + [("no goal", at, None), ("ring at random, goal +0", shuffled, 0)]
    keep = {}
    for name, places, g in arms:
        rows = []
        for h in HEADINGS:
            cells, hz = (np.r_[epg, fc2], np.r_[bump(places, h), bump(goal, g)]) if g is not None else (epg, bump(places, h))
            r = fire(brain, cells, hz, 3.)
            rows.append([r[left].mean(), r[right].mean(), r[dn][a02[0]].sum(), r[dn][a02[1]].sum()] + [turn(w, r[dn]) / u for w, u in zip(ws, units)])
        rows = np.array(rows)
        keep[name] = rows
        t = rows[:, 4:]
        fits = np.array([wave(t[:, k]) for k in range(t.shape[1])])
        mid = wave(np.median(t, 1))
        print(f"\n{name}: headings {HEADINGS[0]} to {HEADINGS[-1]}")
        print("  PFL3 to the left, Hz : " + " ".join(f"{x:5.1f}" for x in rows[:, 0]))
        print("  PFL3 to the right, Hz: " + " ".join(f"{x:5.1f}" for x in rows[:, 1]))
        print("  DNa02 left - right   : " + " ".join(f"{x:+5.0f}" for x in rows[:, 2] - rows[:, 3]))
        print("  turn, median cord    : " + " ".join(f"{x:+5.2f}" for x in np.median(t, 1)))
        print(f"  one wave, median cord: lean {mid[0]:+.2f}, size {mid[1]:.2f}, top at {mid[2]:+.0f} deg, holds {mid[3]:.2f} of the spread; each cord: size {fits[:, 1].min():.2f} to {fits[:, 1].max():.2f}, "
              f"top {fits[:, 2].min():+.0f} to {fits[:, 2].max():+.0f}, holds {fits[:, 3].min():.2f} to {fits[:, 3].max():.2f}", flush=True)
    rows = np.array([[turn(w, fire(brain, fc2, bump(goal, g), 3.)[dn]) / u for w, u in zip(ws, units)] for g in GOALS])
    print("\ngoal with no compass, turn, median cord, goals " + " ".join(f"{g:+d}" for g in GOALS) + ": " + " ".join(f"{x:+.2f}" for x in np.median(rows, 1)))
    np.savez_compressed("out/fable/sentidos/f37.npz", headings=HEADINGS, goals=np.array(GOALS), only=rows, **{k.replace(" ", "_").replace(",", "").replace("+", "p").replace("-", "m"): v for k, v in keep.items()})
