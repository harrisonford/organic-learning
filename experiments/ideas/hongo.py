"""H35: the universal socket. Can a scrap with no cell in common with the host enter through the learning centre, wired at random, as the fly's own smell does?
The fly's optic lobe of one side in rates (the model of ondas.py, every cell as born: it answers one over the contacts it receives, fires nothing by itself). Map only: no spikes,
none of the lines' engines. Three dark things of the same area are drawn on the lamina (L1, L2, L3), each at six places: a disc, an upright bar and a flat bar.
The socket: N cells, each hearing K sources drawn at random (in the fly a Kenyon cell hears about seven glomeruli drawn at random); in each look only the top share of them fires
(in the fly one cell that holds back, APL, keeps them few). Each source is scaled by its own mean over the looks.
Sources, the arms:
    eye          the lamina cells themselves (no scrap)
    scrap/cells  the cells that leave the optic lobe (visual projection class), one by one
    scrap/types  the same pooled by type, as each type gathers in one glomerulus
    mixed/...    the same cells with every contact given to a receiver drawn at random (each cell keeps how many it sends and how many it receives)
The measure: what was learned about thing A at one place is the cells that fired. At the next place (20 deg away), how many of them fire for A again (carried), and how many
for another thing B (confused)? carried - confused says whether the code is of what, and not only of where.
Needs the plasticity line's code for the map and the lines of sight: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.
    hongo.py          the count          hongo.py why      after the fact: what each pooled type follows, the thing or the place          hongo.py fake
"""
import sys
import time

import numpy as np

from ondas import born, run, wrap

N, K, TOP, DRAWS = 2000, 7, .05, 5
THINGS = ("disc", "upright", "flat")
PLACES = ((25, 0), (45, 0), (65, 0), (85, 0), (45, 20), (65, 20))            # deg to the left, deg up
NEXT = ((0, 1), (1, 2), (2, 3), (4, 5), (1, 4), (2, 5))                      # pairs of places 20 deg apart
ENOUGH, NONE = .15, .05


def shape(name, where, up, at, lift):
    """three dark things of about 380 square deg"""
    x, y = wrap(where - at), up - lift
    return {"disc": np.hypot(x, y) <= 11, "upright": (np.abs(x) <= 5) & (np.abs(y) <= 19), "flat": (np.abs(x) <= 19) & (np.abs(y) <= 5)}[name].astype("f4")


def looks(where, up):
    """lamina cells x looks; the look of thing t at place p is column t * len(PLACES) + p"""
    return np.stack([shape(t, where, up, *p) for t in THINGS for p in PLACES], 1)


def codes(src, rng, scaled=True):
    """src: sources x looks, none below zero. Which of the N socket cells fire in each look"""
    if scaled:
        src = src / np.maximum(src.mean(1, keepdims=True), 1e-12)
    h = src[rng.integers(0, len(src), (N, K))].sum(1)
    return (h >= np.quantile(h, 1 - TOP, axis=0)) & (h > 0)


def overlap(a, b):
    return float((a & b).sum() / max((a | b).sum(), 1))


def measure(code):
    """carried, confused, and how alike two things look at the same place"""
    at = lambda t, p: code[:, t * len(PLACES) + p]
    carried, confused, same = [], [], []
    for a in range(len(THINGS)):
        for p, q in NEXT + tuple((q, p) for p, q in NEXT):
            carried.append(overlap(at(a, p), at(a, q)))
            confused += [overlap(at(a, p), at(b, q)) for b in range(len(THINGS)) if b != a]
        same += [overlap(at(a, p), at(b, p)) for p in range(len(PLACES)) for b in range(a + 1, len(THINGS))]
    return np.mean(carried), np.mean(confused), np.mean(same)


def arm(name, src, scaled=True):
    got = np.mean([measure(codes(src, np.random.default_rng(35 + k), scaled)) for k in range(DRAWS)], 0)
    live = int((src.max(1) > 0).sum())
    print(f"   {name:12s} | {len(src):5d} sources, {live:5d} that answer | carried {got[0]:.2f} | confused {got[1]:.2f} | carried - confused {got[0] - got[1]:+.2f} | two things at the same place {got[2]:.2f}", flush=True)
    return got[0] - got[1], got[2]


def pool(r, types):
    names = np.unique(types)
    return np.stack([r[types == t].sum(0) for t in names])


def mixed(W, rng):
    """every contact to a receiver drawn at random: each cell keeps how many contacts it sends (and their sign) and how many it receives"""
    from scipy.sparse import csr_matrix
    C = W.tocoo()
    return csr_matrix((C.data, (rng.permutation(C.row), C.col)), W.shape).astype("f4")


def score(d):
    """the verdicts written before the count; d: {arm: (carried - confused, same place)}"""
    v = [d["scrap/types"][0] >= ENOUGH, d["scrap/cells"][0] < NONE, d["eye"][0] < NONE, d["mixed/types"][0] < NONE, d["scrap/types"][1] <= .7]
    said = ("scrap/types carries what more than it confuses it, by 0.15 or more", "scrap/cells does not (under 0.05)", "eye does not (under 0.05)", "mixed/types does not (under 0.05)",
            "scrap/types tells two things apart at the same place (0.7 or less in common)")
    for k, (s, ok) in enumerate(zip(said, v)):
        print(f"{k + 1}. {s}: {'met' if ok else 'failed'}")
    print(f"what kills 'a socket wired at random on the scrap's glomeruli gives a code of what': scrap/types under 0.05 -> {'met' if d['scrap/types'][0] < NONE else 'not met'}")
    print(f"what kills 'and that comes from the scrap's wires': mixed/types reaches half of scrap/types or more -> {'met' if d['mixed/types'][0] >= d['scrap/types'][0] / 2 else 'not met'}")
    return v


def count(W, lam, where, up, out, types, rng):
    """where, up: the lamina cells' lines of sight; out: the cells that leave; types: their types"""
    X, d = looks(where, up), {}
    d["eye"] = arm("eye", X)
    for name, M in (("scrap", W), ("mixed", mixed(W, rng))):
        r = run(M, *born(M), lam, X)[out]
        d[f"{name}/cells"] = arm(f"{name}/cells", r)
        d[f"{name}/types"] = arm(f"{name}/types", pool(r, types))
        if name == "scrap":
            arm("  not scaled", pool(r, types), False)
    return d


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    if sys.argv[1:] == ["fake"]:            # a lamina of 61 x 25 cells every 4 deg, and a cell that holds back behind each. Eight types leave it: each cell is pushed by a block of the lamina of its type's own shape
        from scipy.sparse import coo_matrix    # and held back by the ring around the block, so it answers a thing that fills the block and not the ring
        xs, ys = np.meshgrid(np.arange(-20, 224, 4.), np.arange(-48, 52, 4.))
        where, up = xs.ravel(), ys.ravel()
        n, blocks = len(where), ((4, 4), (4, 20), (20, 4), (12, 12), (4, 12), (12, 4), (8, 8), (20, 20))
        rows, cols, vals, types = list(range(n, 2 * n)), list(range(n)), [1.] * n, []
        for t, (w, h) in enumerate(blocks):
            for i in range(0, n, 3):
                x, y = np.abs(where - where[i]), np.abs(up - up[i])
                block, ring = np.flatnonzero((x <= w) & (y <= h)), np.flatnonzero(((x > w) | (y > h)) & (x <= w + 12) & (y <= h + 12))
                rows += [2 * n + len(types)] * (len(block) + len(ring))
                cols += list(block) + list(n + ring)
                vals += [max(1., round(len(ring) / len(block)))] * len(block) + [-1.] * len(ring)
                types.append(f"t{t}")
        m = 2 * n + len(types)
        W = coo_matrix((np.array(vals, "f4"), (rows, cols)), (m, m)).tocsr()
        types = np.array(types)
        d = count(W, np.arange(n), where, up, np.arange(2 * n, m), types, rng)
        assert d["scrap/types"][0] >= ENOUGH and d["eye"][0] < NONE and d["mixed/types"][0] < NONE, d
        assert score({"scrap/types": (.3, .5), "scrap/cells": (0., .5), "eye": (0., .5), "mixed/types": (0., 1.)}) == [True] * 5
        assert score({"scrap/types": (.0, .9), "scrap/cells": (.2, .5), "eye": (.2, .5), "mixed/types": (.2, 1.)}) == [False] * 5
        sys.exit(print("fake: as expected"))
    from experiments.lazo import retina
    from experiments.lazo.brain import Fly
    t0 = time.time()
    fly = Fly()
    g = fly.graph()
    az, el, _ = retina.views(fly, g)
    kind, types, side = fly.kind.astype(str), fly.type.astype(str), fly.side.astype(str)
    sub = np.flatnonzero(np.isin(kind, ("optic", "visual_projection")) & (side == "left"))
    W = g[sub][:, sub].T.tocsr().astype("f4")                                                               # rows receive
    del g
    kind, types, where, up = kind[sub], types[sub], az[sub], el[sub]                                        # the left eye: + = to the left
    lam = np.flatnonzero(np.isin(types, ("L1", "L2", "L3")) & np.isfinite(where) & np.isfinite(up))
    out = np.flatnonzero(kind == "visual_projection")
    print(f"the left optic lobe: {len(sub)} cells, {W.nnz} pairs in contact; {len(lam)} lamina cells with a line of sight; {len(out)} cells of {len(np.unique(types[out]))} types leave it | {time.time() - t0:.0f} s", flush=True)
    X = looks(where[lam], up[lam])
    print("lamina cells inside each thing, by place: " + " | ".join(f"{t} " + " ".join(f"{int(X[:, k * len(PLACES) + p].sum())}" for p in range(len(PLACES))) for k, t in enumerate(THINGS)))
    if sys.argv[1:2] == ["why"]:             # after the fact, no prediction: of what each type says when its cells are pooled, how much goes with the thing and how much with the place?
        r, names = run(W, *born(W), lam, X)[out], np.unique(types[out])
        size = np.array([(types[out] == t).sum() for t in names])
        for least in (1, 20):
            keep = names[size >= least]
            P = pool(r, types[out])[size >= least]
            P = P[P.max(1) > 0]
            Q = (P / P.mean(1, keepdims=True)).reshape(len(P), len(THINGS), len(PLACES))
            total = ((Q - 1) ** 2).sum((1, 2))
            thing, place = len(PLACES) * ((Q.mean(2) - 1) ** 2).sum(1) / total, len(THINGS) * ((Q.mean(1) - 1) ** 2).sum(1) / total
            print(f"types of {least} cells or more: {len(keep)}, {len(P)} that answer | of what a type's pool changes over the 18 looks, the share that goes with the thing: quartiles "
                  f"{' · '.join(f'{x:.2f}' for x in np.percentile(thing, (25, 50, 75)))}; with the place: {' · '.join(f'{x:.2f}' for x in np.percentile(place, (25, 50, 75)))}; "
                  f"how much the pool changes at all (sd over mean), quartiles {' · '.join(f'{x:.2f}' for x in np.percentile(np.sqrt(total / 18), (25, 50, 75)))}")
            arm(f"types >= {least}", P)
            arm("  not scaled", P, False)
        lit = X.sum(0).reshape(len(THINGS), len(PLACES))
        print(f"lamina cells lit: sd over mean across the 18 looks {lit.std() / lit.mean():.2f}; the share of that which goes with the thing {len(PLACES) * ((lit.mean(1) - lit.mean()) ** 2).sum() / ((lit - lit.mean()) ** 2).sum():.2f}, with the place "
              f"{len(THINGS) * ((lit.mean(0) - lit.mean()) ** 2).sum() / ((lit - lit.mean()) ** 2).sum():.2f}")
        sys.exit(print(f"{time.time() - t0:.0f} s"))
    score(count(W, lam, where[lam], up[lam], out, types[out], rng))
    print(f"{time.time() - t0:.0f} s")
