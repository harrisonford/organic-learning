"""H32: does each eye-to-output loop of the fly's map have a narrow point, a knob? Map only, no spikes.
A loop: one visual projection type of one side, to the output (descending) cells, through one cell in between. The part of the path through a middle cell X is
(the share of X's input that comes from the type) x (the sum over output cells of the share of their input that comes from X). A loop is narrow when its two largest
middle cells carry SHARE of that or more. Also: the effective number of middle cells, whether loops share their largest cell, and the same with the second factor dealt
at random among the middle cells the type reaches.
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.      perilla.py      perilla.py fake
"""
import sys

import numpy as np

LEAST, SHARE, DRAWS = 10, .3, 20


def narrow(p):
    """p: the part of a path through each cell -> share of the two largest, effective number of cells, the two largest"""
    tot = p.sum()
    if tot <= 0:
        return np.nan, np.nan, np.array([], int)
    top = np.argsort(-p)[:2]
    return float(p[top].sum() / tot), float(tot ** 2 / (p ** 2).sum()), top


def loops(A, out, groups, seed=0):
    """A: contacts, rows send (sparse); out: the output cells; groups: {name: (cells of the sense, cells that cannot be a middle)} -> {name: share, cells, top two, direct part, shuffled share}"""
    rng = np.random.default_rng(seed)
    inv = 1 / np.maximum(np.asarray(A.sum(0)).ravel(), 1)
    w = np.zeros(A.shape[0], "f4")
    w[out] = inv[out]
    g = np.asarray(A @ w).ravel()                                                    # each cell's summed share of the output cells' input
    got = {}
    for name, (cells, barred) in groups.items():
        a = np.asarray(A[cells].sum(0)).ravel()
        f = a * inv
        direct = float(f[out].sum())
        p = f * g
        p[barred] = 0
        p[out] = 0
        share, eff, top = narrow(p)
        reach = np.flatnonzero(p > 0) if np.isfinite(share) else np.array([], int)
        dealt = np.nan
        if len(reach) > 2:
            dealt = float(np.median([narrow(f[reach] * rng.permutation(g[reach]))[0] for _ in range(DRAWS)]))
        got[name] = dict(share=share, cells=eff, top=top, direct=direct / (direct + p.sum()) if direct + p.sum() > 0 else np.nan, dealt=dealt, path=float(p.sum()))
    return got


def report(got, label, check=()):
    ok = {k: v for k, v in got.items() if np.isfinite(v["share"])}
    strong = sorted(ok, key=lambda k: -ok[k]["path"])
    print(f"{len(ok)} loops with a path through one cell in between (of {len(got)})")
    for k in strong[:14]:
        v = ok[k]
        print(f"   {k[0]:10s} {k[1]:5s} | the two largest carry {v['share']:.2f} ({' and '.join(label(c) for c in v['top'])}) | effective cells {v['cells']:.1f} | dealt at random {v['dealt']:.2f} | straight onto outputs {v['direct']:.2f}")
    share = np.array([v["share"] for v in ok.values()])
    firsts = [int(v["top"][0]) for v in ok.values()]
    a = (share >= SHARE).mean()
    print(f"the two largest carry: median {np.median(share):.2f}, quartiles {np.percentile(share, 25):.2f} to {np.percentile(share, 75):.2f}; dealt at random, median {np.nanmedian([v['dealt'] for v in ok.values()]):.2f}; "
          f"effective cells, median {np.median([v['cells'] for v in ok.values()]):.1f}")
    for k in check:
        if k in ok:
            names = [label(c) for c in ok[k]["top"]]
            print(f"1. {k[0]} {k[1]}: the two largest are {' and '.join(names)} -> {'met' if all(n.split()[0] in ('AOTU019', 'AOTU025') for n in names) else 'failed'} (predicted AOTU019 or AOTU025)")
    print(f"2. loops whose two largest carry {SHARE} or more: {a:.2f} -> {'met' if a >= .5 else 'failed'} (predicted half or more)")
    b = len(set(firsts)) / len(firsts)
    print(f"3. different largest cells over loops: {len(set(firsts))} of {len(firsts)} ({b:.2f}) -> {'met' if b >= .5 else 'failed'} (predicted half or more)")
    print(f"what kills 'each loop has a knob': under a fifth of the loops are that narrow -> {'met' if a < .2 else 'not met'}")
    return a, b


if __name__ == "__main__":
    if sys.argv[1:] == ["fake"]:                                 # cells: 0, 1 the sense; 2, 3, 4 middles; 5, 6 outputs; 7 a second sense that goes through 4 only
        from scipy.sparse import csr_matrix
        A = np.zeros((8, 8), "f4")
        A[0, 2] = A[1, 2] = 10
        A[0, 3] = 1
        A[2, 5] = A[2, 6] = 10
        A[3, 5] = 10
        A[7, 4] = 5
        A[4, 6] = 5
        got = loops(csr_matrix(A), np.array([5, 6]), {("one", "left"): (np.array([0, 1]), np.array([0, 1])), ("two", "left"): (np.array([7]), np.array([7]))})
        a, b = report(got, lambda c: f"cell{c} x")
        assert list(got["one", "left"]["top"]) == [2, 3] and abs(got["one", "left"]["share"] - 1) < 1e-6 and list(got["two", "left"]["top"][:1]) == [4], got
        assert abs(got["one", "left"]["cells"] - (7 / 6 + 1 / 2) ** 2 / ((7 / 6) ** 2 + (1 / 2) ** 2)) < 1e-4, got["one", "left"]["cells"]      # by hand: cell 2 carries 1 x (10/20 + 10/15), cell 3 carries 1 x 10/20
        sys.exit(print("fake: as expected"))
    from experiments.lazo.brain import Fly
    fly = Fly()
    A = abs(fly.graph().tocsr()).astype("f4")
    types, kind, side, sign = fly.type.astype(str), fly.kind.astype(str), fly.side.astype(str), fly.sign()
    out = np.flatnonzero(kind == "descending")
    sides = [s for s in ("left", "right") if (side == s).any()]
    if sys.argv[1:2] == ["who"]:                                 # after the fact: where named middle cells stand in one type's path.   perilla.py who LC10a AOTU019 AOTU025
        inv = 1 / np.maximum(np.asarray(A.sum(0)).ravel(), 1)
        w = np.zeros(A.shape[0], "f4")
        w[out] = inv[out]
        g = np.asarray(A @ w).ravel()
        for s in sides:
            cells = np.flatnonzero((types == sys.argv[2]) & (side == s))
            p = np.asarray(A[cells].sum(0)).ravel() * inv * g
            p[types == sys.argv[2]] = 0
            p[out] = 0
            rank = np.argsort(-p)
            place = {int(c): k + 1 for k, c in enumerate(rank)}
            print(f"{sys.argv[2]} {s}: {int((p > 0).sum())} middle cells; the ten largest: " + ", ".join(f"{types[c] or '?'} {side[c][0]} {p[c] / p.sum():.3f}" for c in rank[:10]))
            for n in sys.argv[3:]:
                for c in np.flatnonzero(types == n):
                    print(f"      {n} {side[c]}: place {place[int(c)]}, carries {p[c] / p.sum():.3f}; {np.asarray(A[cells][:, c].sum()):.0f} contacts from the type, {A[c][:, out].sum():.0f} onto output cells")
        sys.exit()
    groups = {}
    for t in np.unique(types[kind == "visual_projection"]):
        if t and all(((types == t) & (side == s)).sum() >= LEAST for s in sides):
            for s in sides:
                groups[t, s] = np.flatnonzero((types == t) & (side == s)), np.flatnonzero(types == t)
    print(f"{len(out)} output cells; {len(groups)} loops: visual projection types with {LEAST} cells or more on each side, by side")
    label = lambda c: f"{types[c] or '?'} {side[c]} {'-' if sign[c] < 0 else '+'}"
    report(loops(A, out, groups), label, check=[("LC10a", s) for s in sides])
