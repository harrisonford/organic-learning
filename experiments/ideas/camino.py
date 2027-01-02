"""H6: 52 inside cells keep nine of the ten turns. Which of them carries each alarm? Same bench as recorte.py.
"small": in the brain left with those 52 cells (plus the eye cells and the output cells), silence one type at a time and read what is left of each turn.
"second SHARE CUT": the same with that share of the inside cells and the types in CUT already silent, for LPLC2 and LC6 only: the road that is left.
"only TYPES ...": the inside of the brain is those types and nothing else.   "whole TYPES ...": silence those types, together, in the whole brain. Names joined by + .
Run like recorte.py:   camino.py WHOLE.npz CORD.npz CORD.npz small | second .01 PVLP141 | only PVLP141 | whole PVLP141+B"""
import sys

import numpy as np

from recorte import AWAY, TOWARDS, WAY, asks, fire

from experiments.lazo.brain import Fly, Spikes

store, job = np.load(sys.argv[1]), sys.argv[4:]
fly = Fly()
m, dn, sign = fly.graph(), np.load(sys.argv[2])["dn"], fly.sign()
m.data = m.data.astype("f4")
pull = [WAY @ np.maximum(np.load(p)["s"], 0) * sign[dn] / 100 for p in sys.argv[2:4]]
types, n, unit = AWAY + TOWARDS, fly.n, store["unit"]
drives = [(fly.pick(t, s), 100.) for t in types for s in ("left", "right")]
row = lambda v: " ".join(f"{t} {x:+5.2f}" for t, x in zip(types, v))
cable = np.isin(fly.kind, ("visual_projection", "descending"))
if job[0] == "second":
    types = ("LPLC2", "LC6")
    drives = [(fly.pick(t, s), 100.) for t in types for s in ("left", "right")]
if job[0] in ("small", "second"):
    born, want = np.asarray(abs(m).sum(0)).ravel(), np.zeros(n, "f4")
    want[dn] = np.abs(pull[0]) + np.abs(pull[1])
    want /= np.maximum(1, born)
    size = abs(m)
    one = size @ want
    use = store["top"] * (one + size @ (one / np.maximum(1, born)))
    del size
    np.save(sys.argv[1].replace(".npz", "_use.npy"), np.where(np.isin(fly.kind, ("visual_projection", "descending", "optic")), 0, use).astype("f4"))
    inner = np.flatnonzero(~cable & (fly.kind != "optic"))
    kept = inner[np.argsort(-use[inner])[:round((float(job[1]) if job[0] == 'second' else .001) * len(inner))]]
    keep = cable.copy()
    keep[kept] = True
    if job[0] == "second":
        keep[np.isin(fly.type, job[2].split("+"))] = False
    m.data *= np.repeat(keep, np.diff(m.indptr))
    m.eliminate_zeros()
    brain = Spikes(m)
    base = (asks(fire(brain, drives, ms=1000)[dn], pull) / unit).mean(1)
    print(f"{len(kept)} cells, mean of the two cords: {row(base)}\nwhat is left of each turn (1 all) with one type silenced, only the types that take away over .3 of some turn")
    for t in sorted(set(fly.type[kept])):
        cells = kept[fly.type[kept] == t]
        was = [(c, brain.w[brain.ptr[c]:brain.ptr[c + 1]].copy()) for c in cells]
        for c in cells:
            brain.w[brain.ptr[c]:brain.ptr[c + 1]] = 0
        left = (asks(fire(brain, drives, ms=1000)[dn], pull) / unit).mean(1) / np.where(np.abs(base) > .1, base, np.nan)
        for c, w in was:
            brain.w[brain.ptr[c]:brain.ptr[c + 1]] = w
        if np.nanmin(left) < .7:
            print(f"  {t or '(no type)':15} {''.join(fly.side[c][:1] for c in cells):4} {fly.tx[cells[0]][:4]} | {row(left)}", flush=True)
elif job[0] == "only":
    full, trials = m, job[1:]
    if job[1] == "lot":                                                             # control: pairs (one cell a side) dealt by lot among the 1571 cells that carry the turns the most
        use = store["top"] * 0 + np.load(sys.argv[1].replace(".npz", "_use.npy"))
        best = np.argsort(-use)[:1571]
        pairs = [t for t in np.unique(fly.type[best]) if t and sorted(fly.side[fly.type == t]) == ["left", "right"]]
        trials = list(np.random.default_rng(0).choice([t for t in pairs if t not in ("PVLP141", "AOTU025")], int(job[2]), replace=False))
        print(f"{len(pairs)} such pairs")
    for names in trials:
        keep = cable | np.isin(fly.type, names.split("+"))
        m = full.copy()
        m.data *= np.repeat(keep, np.diff(m.indptr))
        m.eliminate_zeros()
        t = asks(fire(Spikes(m), drives)[dn], pull) / unit
        ok = (np.array([-1] * 8 + [1] * 2)[:, None] * t > .1).all(1)
        print(f"inside only {names} ({(keep & ~cable).sum()} cells): kept away {ok[:8].sum()} of 8, towards {ok[8:].sum()} of 2 | {row(t.mean(1))}", flush=True)
else:
    brain = Spikes(m)
    whole = store["turn"].mean(1)
    for names in job[1:]:
        cells = np.flatnonzero(np.isin(fly.type, names.split("+")))
        was = [(c, brain.w[brain.ptr[c]:brain.ptr[c + 1]].copy()) for c in cells]
        for c in cells:
            brain.w[brain.ptr[c]:brain.ptr[c + 1]] = 0
        print(f"whole brain without {names} ({len(cells)} cells), what is left: {row((asks(fire(brain, drives)[dn], pull) / unit).mean(1) / whole)}", flush=True)
        for c, w in was:
            brain.w[brain.ptr[c]:brain.ptr[c + 1]] = w
