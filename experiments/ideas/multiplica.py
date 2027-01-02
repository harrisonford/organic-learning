"""H11: can the map say whether a state multiplies or covers what the eye asks for? Bench with spikes, nothing learns, no robot.
50 types of central brain cell drawn by lot (2 to 20 cells, on both sides), each fired on both sides at 100 Hz. Measure of H9 and H10: how many times more turn
the eye (LC10a of one side, 30 Hz) asks for with the state on, read through two cords of the Fable line.
The map's number, with no firing of the state: the signed contacts the state puts on each output (descending) cell, one and two steps away, each as a share of
all the contacts the cell receives, weighted by what that cell adds to the turn the eye asks for alone.
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.   multiplica.py CORD.npz CORD.npz [draws]"""
import sys

import numpy as np
from scipy.stats import spearmanr

from recorte import WAY, asks, fire

from experiments.lazo.brain import Fly, Spikes

EYE, LOT = 30., 50

fly = Fly()
m, dn, sign = fly.graph(), np.load(sys.argv[1])["dn"], fly.sign()
dn = np.flatnonzero(np.isin(fly.ids, dn)) if dn.max() > fly.n else dn
m.data = m.data.astype("f4")
pull = [WAY @ np.maximum(np.load(p)["s"], 0) * sign[dn] / 100 for p in sys.argv[1:3]]
eye = [fly.pick("LC10a", s) for s in ("left", "right")]
out = fly.kind == "descending"
ok = (fly.kind == "central") & (fly.type != "") & ~np.char.startswith(fly.type, "MBON") & (fly.type != "CL210")
kinds = [k for k in sorted(set(fly.type[ok])) if 2 <= (n := (ok & (fly.type == k)).sum()) <= 20 and all(len(fly.pick(k, s)) for s in ("left", "right"))]
names = list(np.random.default_rng(11).choice(kinds, LOT, replace=False))
states = [fly.pick(k) for k in names]
SEEDS = [3001 + 1000 * s for s in range(int(sys.argv[3]) if len(sys.argv) > 3 else 3)]
whole = Spikes(m)
drives = [(e, EYE) for e in eye] + [(np.r_[e, c], np.r_[np.full(len(e), EYE), np.full(len(c), 100.)]) for c in states for e in eye]
v, adds = [], 0
for s in SEEDS:
    r = fire(whole, drives, first=s)[dn]
    t = asks(r, pull)
    v.append(t[1:] / t[0])
    adds = adds + np.stack([p * (r[:, 0] - r[:, 1]) / 2 for p in pull]) / len(SEEDS)        # cord x output cell: what each cell adds to the turn the eye asks for alone
    print(f"draw {s}: the eye alone asks {t[0].round(3)}", flush=True)
v = np.array(v).mean(0)                                                                     # state x cord
alone = fire(whole, [(c, 100.) for c in states])[out].sum(0)
got = abs(m).sum(0).A1.clip(1)                                                              # contacts each cell receives
score = []
for c in states:
    one = np.asarray(m[c].sum(0)).ravel() / got                                             # one step: share of each cell's input that comes from the state, signed
    two = (m.T @ np.maximum(one, 0)) / got                                                  # two steps, through the cells the state excites
    reach = (one + two)[dn]
    score.append([(a * reach).sum() / abs(a).sum() for a in adds])
score = np.array(score)
up, down = (v >= 1.2).all(1), (v <= .8).all(1)
print(f"\n{len(kinds)} central types of 2 to 20 cells on both sides; {LOT} by lot. Raise what the eye asks by a fifth, both cords: {int(up.sum())}; lower it by a fifth: {int(down.sum())}; "
      f"within a tenth of 1 in both cords: {int((abs(v - 1) < .1).all(1).sum())}; fire no output cell alone: {int((alone == 0).sum())}")
print("type | cells | x cord 1, cord 2 | output cells with the state alone, Hz | the map's number, cord 1, cord 2")
for i in np.argsort(-v.mean(1)):
    print(f"{names[i]:18} {len(states[i]):3} | x{v[i, 0]:.2f} x{v[i, 1]:.2f} | {alone[i]:6.0f} | {score[i, 0]:+.5f} {score[i, 1]:+.5f}")
for k in range(2):
    rho, p = spearmanr(score[:, k], v[:, k])
    print(f"cord {k + 1}: rank correlation between the map's number and the measure {rho:+.2f} (p {p:.3f}); among the states that fire output cells alone "
          f"{spearmanr(score[alone > 0, k], v[alone > 0, k])[0]:+.2f} ({int((alone > 0).sum())} states)")
rho, p = spearmanr(score.mean(1), np.log(v).mean(1))
print(f"both cords together: {rho:+.2f} (p {p:.3f})")
