"""Where the left-right difference of the fly's map sits, from contact counts alone (nothing is simulated).
For each named pair of cells: the excitation and the inhibition each side receives, and the contacts that reach it from the LC10a of its own
eye through one excitatory cell. Then how common such a difference is among the descending types.
python -m experiments.fable.lados [TYPE ...]"""
import sys
from collections import defaultdict

import numpy as np

from experiments.lazo.brain import Fly

PAIRS = ("AOTU025", "DNa02", "DNae002", "DNa15", "DNa04", "DNa01", "DNp31")


def top(f, vec, n=4):
    d = defaultdict(float)
    for i in np.flatnonzero(vec):
        d[f"{f.type[i] or '?'} {f.side[i][:1]}"] += vec[i]
    return ", ".join(f"{k} {v:.0f}" for k, v in sorted(d.items(), key=lambda kv: -kv[1])[:n])


if __name__ == "__main__":
    f = Fly()
    m = f.graph(0)
    pos, neg = m.copy(), m.copy()
    pos.data, neg.data = np.maximum(pos.data, 0), np.maximum(-neg.data, 0)
    posc, negc = pos.tocsc(), neg.tocsc()
    exc, inh = np.asarray(posc.sum(0)).ravel(), np.asarray(negc.sum(0)).ravel()
    left, right = f.side == "left", f.side == "right"
    print(f"contacts received by all the cells of each side: left {exc[left].sum() + inh[left].sum():.0f}, right {exc[right].sum() + inh[right].sum():.0f}")
    eye = {s: np.isin(np.arange(f.n), f.pick("LC10a", s)).astype(float) @ pos for s in ("left", "right")}
    print("\npair     | excitation received, left / right | inhibition received | from its own eye through one cell")
    for t in sys.argv[1:] or PAIRS:
        a, b = f.pick(t, "left"), f.pick(t, "right")
        via = [sum(float(eye[s] @ np.asarray(posc[:, k].todense()).ravel()) for k in c) for s, c in (("left", a), ("right", b))]
        print(f"{t:8s} | {exc[a].sum():.0f} / {exc[b].sum():.0f} = {exc[a].sum() / exc[b].sum():.2f} | {inh[a].sum():.0f} / {inh[b].sum():.0f} = {inh[a].sum() / inh[b].sum():.2f}"
              f" | {via[0]:.0f} / {via[1]:.0f} = {via[0] / via[1]:.2f}")
        for s, c in (("left", a), ("right", b)):
            print(f"     {s:5s} inhibited by: {top(f, np.asarray(negc[:, c].sum(1)).ravel())} | reached from the eye through: {top(f, eye[s] * np.asarray(posc[:, c].sum(1)).ravel())}")
    ratio = []
    for t in np.unique(f.type[f.kind == "descending"]):
        a, b = np.flatnonzero((f.type == t) & left), np.flatnonzero((f.type == t) & right)
        if t and len(a) and len(a) == len(b) and min(exc[a].sum(), exc[b].sum()) > 200:
            ratio.append(exc[a].sum() / exc[b].sum())
    ratio = np.array(ratio)
    print(f"\n{len(ratio)} descending types with as many cells on each side: excitation received, left / right, median {np.median(ratio):.2f}, "
          f"quartiles {np.quantile(ratio, .25):.2f} and {np.quantile(ratio, .75):.2f}; beyond 1.4 times either way {np.mean(np.maximum(ratio, 1 / ratio) > 1.4):.2f}")
