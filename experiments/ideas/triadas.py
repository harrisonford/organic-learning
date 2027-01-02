"""H46: what a brain can re-fit to a new body is written in its map as triads. A census of the fly's whole map, nothing simulated.
In the plasticity line's robot a cell learns from the brake it receives (its L170): the cells that turn the body after a thing (AOTU019, AOTU025) hear the eye (LC10a) directly, and a
pooling cell that hears the same eye (AOTU041) brakes them. This count asks where else the map has that shape. For a sense S (all the cells of one sensory type):
    pooling brake   a braking cell (GABA or glutamate) that gets POOL or more of its input from S
    triad cell      a cell outside S that gets SHARE or more of its input from S, and BRAKE or more of all its brake from pooling brakes of S
    on a road       a triad cell that is a descending neuron or gives ROAD or more of the input of one
The control: the pooling brakes keep whom they brake and swap among themselves which senses they hear (rows shuffled among the braking cells).
    triadas.py [LIST.tsv] the census (needs the plasticity line's brain.py: run from that checkout with PYTHONPATH=. under a memory cap); with a file name, writes the whole list there
    triadas.py cells LIST.json OUT.json   for the cells of a kept list (halla_pred.json): what each hears of the known sense, how much of its brake pools it, whether it is on a road
    triadas.py score FOLDER_OF_L173   the bets on the plasticity line's L173 `many` (needs only numpy)
    triadas.py fake       the census on a map of twelve cells made by hand
"""
import sys

import numpy as np
from scipy import sparse

SHARE, POOL, BRAKE, ROAD, MANY, SHUFFLES, TOP, TWICE, LOW, MOST = .05, .1, .05, .01, 10, 10, 15, 2., 1.2, .6
SENSES = ("sensory", "visual_projection", "ascending")
KNOWN = ("LC10a", ("AOTU019", "AOTU025"))


def groups(kind, kinds, side, many=MANY):
    """-> [(type, its kind, cells)] for every sensory type with MANY cells or more"""
    out = []
    for t in np.unique(kinds[np.isin(kind, SENSES) & (kinds != "")]):
        c = np.flatnonzero((kinds == t) & np.isin(kind, SENSES))
        if len(c) >= many:
            out.append((str(t), str(kind[c[0]]), c))
    return out


def shares(a, got, senses):
    """a (source, receiver) contacts -> (receiver x sense) share of each cell's input that comes from each sense, and how many cells of the sense it hears"""
    n = a.shape[0]
    m = sparse.csc_matrix((np.ones(sum(len(c) for *_, c in senses), "f4"), (np.concatenate([c for *_, c in senses]), np.repeat(np.arange(len(senses)), [len(c) for *_, c in senses]))), shape=(n, len(senses)))
    at = a.T.tocsr()
    d = (sparse.diags(1 / np.maximum(got, 1e-12)) @ (at @ m)).tocsr()
    heard = ((at > 0).astype("f4") @ m).tocsr()
    return m, d, heard


def triads(a, brakes, m, d, order=None):
    """-> (cell x sense) true where the cell is a triad cell of the sense, and (cell x sense) true where a braking cell pools the sense. order: the braking cells' senses, swapped among them"""
    n = a.shape[0]
    pool = d.multiply(sparse.csr_matrix(brakes[:, None].astype("f4"))).tocsr()
    pool.data = (pool.data >= POOL).astype("f4")
    pool.eliminate_zeros()
    if order is not None:
        who = np.flatnonzero(brakes)
        rows = np.arange(n)
        rows[who] = who[order]
        pool = pool[rows]
    ab = (sparse.diags(brakes.astype("f4")) @ a).tocsr()                       # only what the braking cells give
    gotb = np.asarray(ab.sum(0)).ravel()
    k = (sparse.diags(1 / np.maximum(gotb, 1e-12)) @ (ab.T.tocsr() @ pool)).tocsr()
    k.data = (k.data >= BRAKE).astype("f4")
    k.eliminate_zeros()
    h = d.copy()
    h.data = (h.data >= SHARE).astype("f4")
    h.eliminate_zeros()
    t = h.multiply(k).tocsr()
    t = (t - t.multiply(m)).tocsr()                                            # a cell of the sense is not its own triad cell
    t.eliminate_zeros()
    return t, pool, ab


def heard_brake(a, brakes, d):
    """-> (cell x sense) share of each cell's brake that comes from the pooling brakes of each sense (not cut at BRAKE)"""
    pool = d.multiply(sparse.csr_matrix(brakes[:, None].astype("f4"))).tocsr()
    pool.data = (pool.data >= POOL).astype("f4")
    pool.eliminate_zeros()
    ab = (sparse.diags(brakes.astype("f4")) @ a).tocsr()
    return (sparse.diags(1 / np.maximum(np.asarray(ab.sum(0)).ravel(), 1e-12)) @ (ab.T.tocsr() @ pool)).tocsr()


def echo(a, brakes, cells):
    """for each cell of the list: the share of its own brake that is its echo, in one step. Over the braking cells it talks to: the share it is of that cell's input, times the share
    that cell is of its brake"""
    got = np.asarray(a.sum(0)).ravel()
    ab = (sparse.diags(brakes.astype("f4")) @ a).tocsc()
    gotb = np.asarray(ab.sum(0)).ravel()
    x = (a[cells] @ sparse.diags(1 / np.maximum(got, 1e-12))).tocsr()              # (list, all): what each gives, as a share of the receiver's input
    y = (ab[:, cells] @ sparse.diags(1 / np.maximum(gotb[cells], 1e-12))).T.tocsr()  # (list, all): what each braking cell gives back, as a share of the cell's brake
    return np.asarray(x.multiply(y).sum(1)).ravel()


def roads(a, got, down):
    """-> for every cell: it is a descending neuron or gives ROAD or more of the input of one"""
    r = np.zeros(a.shape[0], bool)
    r[down] = True
    part = (a[:, down] @ sparse.diags(1 / np.maximum(got[down], 1e-12))).tocsr()
    part.data = (part.data >= ROAD).astype("f4")
    part.eliminate_zeros()
    r[np.flatnonzero(np.asarray(part.sum(1)).ravel() > 0)] = True
    return r


def wider(t, pool, ab, heard):
    """per sense with triad cells: (median cells of the sense its triad cells hear, median cells of the sense heard by the pooling brakes that brake them)"""
    out = {}
    t, pool = t.tocsc(), pool.tocsc()
    for j in np.flatnonzero(np.diff(t.indptr) > 0):
        c, b = t.indices[t.indptr[j]:t.indptr[j + 1]], pool.indices[pool.indptr[j]:pool.indptr[j + 1]]
        used = b[np.asarray((ab[b][:, c] > 0).sum(1)).ravel() > 0]
        if len(used):
            out[int(j)] = (float(np.median(heard[c, j].toarray())), float(np.median(heard[used, j].toarray())))
    return out


def census(a, brakes, senses, down, rng, shuffles=SHUFFLES):
    got = np.asarray(a.sum(0)).ravel()
    m, d, heard = shares(a, got, senses)
    t, pool, ab = triads(a, brakes, m, d)
    road = roads(a, got, down)
    lot = [int(triads(a, brakes, m, d, rng.permutation(int(brakes.sum())))[0].nnz) for _ in range(shuffles)]
    return dict(t=t, pool=pool, ab=ab, road=road, lot=lot, wide=wider(t, pool, ab, heard), d=d)


def bets(got, senses, kinds, side):
    t, road = got["t"].tocsc(), got["road"]
    per = [t.indices[t.indptr[j]:t.indptr[j + 1]] for j in range(len(senses))]
    names = [s for s, *_ in senses]
    known = per[names.index(KNOWN[0])] if KNOWN[0] in names else np.array([], int)
    want = np.flatnonzero(np.isin(kinds, KNOWN[1]) & np.isin(side, ("left", "right")))
    onroad = [int(road[c].sum()) for c in per]
    first = np.argsort(-np.array(onroad))[:TOP]
    wide = got["wide"]
    more = [b > c for c, b in wide.values()]
    return {1: len(want) > 0 and bool(np.isin(want, known).all()),
            2: t.nnz >= TWICE * np.mean(got["lot"]) and t.nnz > max(got["lot"]),
            3: np.mean([x > 0 for x in onroad]) > .5,
            4: len(more) > 0 and np.mean(more) >= MOST,
            5: sum(senses[j][1] != "visual_projection" and onroad[j] > 0 for j in first) >= 5,
            "kill": t.nnz < LOW * np.mean(got["lot"]) or not (len(want) > 0 and bool(np.isin(want, known).all()))}, per, onroad, first


def many(kept, who, lives):
    """the bets on the plasticity line's L173 `many`. kept: the per-cell list; who: the cells of the life, in its order; lives: {cord: (pull, numbers after the first stage, numbers at the end)}"""
    at = {int(c): i for i, c in enumerate(kept["cell"])}
    ix = np.array([at.get(int(w), -1) for w in who])
    ok = ix >= 0
    road, brake, kinds, side = (np.where(ok, np.array(kept[k])[ix], v) for k, v in (("road", 0), ("brake", 0.), ("type", ""), ("side", "")))
    on = (road == 1) & (np.where(ok, np.array(kept["triad"])[ix], 0) == 1)
    deep = on & (brake >= np.median(brake[on]))
    n, more, both, helps, tops = [], [], [], [], []
    for pull, first, end in lives.values():
        top = np.argsort(-end)[:HIGH]
        tops.append(set(top.tolist()))
        n.append(int(on[top].sum()))
        more.append(bool(end[deep].mean() > end[on & ~deep].mean()))
        both.append(bool(np.isin(np.flatnonzero(kinds == "AOTU019"), top).all()))
        mine = side == ("right" if pull > 0 else "left")
        helps.append(bool(first[on & mine].mean() > first[on & ~mine & (side != "")].mean()))
    same = len(set.intersection(*tops))
    return {1: np.mean(n) >= 12, 2: sum(more) >= 2, 3: sum(both) >= 2, 4: sum(helps) >= 2, 5: same >= 5, "kill": np.mean(n) <= 6}, dict(on_a_road=n, chance=HIGH * on.sum() / len(who), more=more, both=both, helps=helps, same=same)


HIGH = 30
MANY_WORDS = {1: "the road says which: of the 30 cells with the highest number after the three stages, 12 or more are among the 44 on a road (mean of the cords)",
              2: "the brake adds: among those on a road, the half with more of its brake pooling the eye ends higher than the other half, in 2 cords of 3",
              3: "both AOTU019 among the 30 highest after the three stages, in 2 cords of 3",
              4: "the first pull writes a side: after the first stage, of those on a road the ones on the helping side are higher on average than the others, in 2 cords of 3",
              5: "they repeat: 5 cells or more are among the 30 highest in all three cords",
              "kill": "6 or fewer of the 30 highest are on a road (mean of the cords)"}
WORDS = {1: f"the known one comes out: with {KNOWN[0]} as the sense, every {' and '.join(KNOWN[1])} is a triad cell",
         2: f"the shape is not chance: {TWICE:.0f} times or more the triads of the shuffled control, and more than its largest",
         3: "it is in most senses: more than half of the senses have a triad cell on a road to a descending neuron",
         4: f"the brake pools wider than the cell it brakes: in {MOST:.0%} or more of the senses with triads, the pooling brakes hear more cells of the sense than the triad cells do (medians)",
         5: f"not only the eye: of the {TOP} senses with most triad cells on a road, 5 or more are not visual",
         "kill": f"under {LOW} times the shuffled control, or the known triad does not come out"}


def tell(got, senses, kinds, side, brakes, table=None):
    ok, per, onroad, first = bets(got, senses, kinds, side)
    t, lot, wide = got["t"], got["lot"], got["wide"]
    cells = np.unique(t.nonzero()[0])
    print(f"{len(senses)} senses (sensory types with {MANY} cells or more) | braking cells {int(brakes.sum())} | triads (cell, sense) {t.nnz}, in {len(cells)} cells, {int(got['road'][cells].sum())} of them on a road to a"
          f" descending neuron | shuffled control: mean {np.mean(lot):.0f}, largest {max(lot)} ({t.nnz / max(np.mean(lot), 1e-9):.1f} times)")
    print(f"senses with a triad cell: {sum(len(c) > 0 for c in per)} | with one on a road: {sum(x > 0 for x in onroad)} ({np.mean([x > 0 for x in onroad]):.2f})"
          f" | by kind, with one on a road: " + ", ".join(f"{k} {sum(onroad[j] > 0 for j in range(len(senses)) if senses[j][1] == k)} of {sum(s[1] == k for s in senses)}" for k in SENSES))
    if wide:
        r = np.array([b / max(c, 1e-9) for c, b in wide.values()])
        print(f"the pooling brakes hear more cells of the sense than the triad cells in {np.mean(r > 1):.2f} of {len(r)} senses; median ratio {np.median(r):.1f}")
    names = [s for s, *_ in senses]
    if KNOWN[0] in names:
        j = names.index(KNOWN[0])
        pool = got["pool"].tocsc()
        b = pool.indices[pool.indptr[j]:pool.indptr[j + 1]]
        print(f"{KNOWN[0]}: {len(per[j])} triad cells, {onroad[j]} on a road | " + ", ".join(f"{k} {side[c]} {'yes' if c in per[j] else 'no'} (hears the sense {got['d'][c, j]:.2f})" for k in KNOWN[1]
              for c in np.flatnonzero((kinds == k) & np.isin(side, ("left", "right")))) + f" | its pooling brakes: {len(b)} cells, types " + ", ".join(f"{x} x{n}" for x, n in zip(*np.unique(kinds[b], return_counts=True)) if x)[:400])
    print(f"the {TOP} senses with most triad cells on a road (sense, kind, its cells, triad cells, on a road, some of their types):")
    for j in first:
        c = per[j][got["road"][per[j]]]
        kind, count = np.unique(kinds[c][kinds[c] != ""], return_counts=True)
        print(f"  {senses[j][0]:<14} {senses[j][1]:<18} {len(senses[j][2]):>5} {len(per[j]):>5} {onroad[j]:>5}   " + ", ".join(kind[np.argsort(-count)][:6]))
    for k, v in ok.items():
        print(f"  {k}. {WORDS[k]}: {('reached' if v else 'not reached') if k == 'kill' else ('met' if v else 'fails')}")
    if table:                                                                  # the whole list, one sense a row
        pool = got["pool"].tocsc()
        rows = ["sense\tkind\tcells\ttriad_cells\ton_a_road\tpooling_brakes\ttypes_on_a_road"]
        for j in np.argsort(-np.array(onroad), kind="stable"):
            c = per[j][got["road"][per[j]]]
            kind, count = np.unique(kinds[c][kinds[c] != ""], return_counts=True)
            rows.append(f"{senses[j][0]}\t{senses[j][1]}\t{len(senses[j][2])}\t{len(per[j])}\t{onroad[j]}\t{pool.indptr[j + 1] - pool.indptr[j]}\t" + ", ".join(kind[np.argsort(-count)][:8]))
        open(table, "w").write("\n".join(rows) + "\n")


if __name__ == "__main__":
    rng = np.random.default_rng(46)
    if sys.argv[1:] == ["fake"]:
        # 0-2 the sense S; 3 C hears S and is braked by 4, which hears S; 5 hears S and is braked by 6, which hears only 7; 8 is braked by 4 and hears only 7; 9 a descending neuron C talks to
        kinds = np.array(["S", "S", "S", "C", "I", "C2", "I2", "X", "C3", "D", "T", "T"])
        kind = np.array(["sensory"] * 3 + ["central"] * 6 + ["descending"] + ["sensory"] * 2)
        side = np.array(["left"] * 12)
        a = np.zeros((12, 12), "f4")
        a[[0, 1, 2], 3], a[[0, 1, 2], 4], a[4, 3] = 5, 5, 5
        a[[0, 1], 5], a[7, 6], a[6, 5] = 5, 5, 5
        a[7, 8], a[4, 8], a[3, 9], a[10, 9] = 5, 5, 5, 5
        a = sparse.csr_matrix(a)
        brakes = np.isin(kinds, ["I", "I2"])
        senses = groups(kind, kinds, side, 2)
        assert [s for s, *_ in senses] == ["S", "T"], senses
        got = census(a, brakes, senses, np.flatnonzero(kind == "descending"), rng, 3)
        t = got["t"].toarray()
        assert t[:, 0].nonzero()[0].tolist() == [3] and t[:, 1].sum() == 0, t                 # only C is a triad cell: C2's brake hears another thing, C3 does not hear the sense
        assert got["road"][[3, 9]].all() and not got["road"][[5, 8]].any(), got["road"]
        assert got["wide"] == {0: (3., 3.)}, got["wide"]                                       # C hears three cells of S and so does its brake
        k = heard_brake(a, brakes, shares(a, np.asarray(a.sum(0)).ravel(), senses)[1]).toarray()
        assert np.allclose(k[[3, 5, 8], 0], [1, 0, 1]) and k[:, 1].sum() == 0, k                 # C and C3 are braked only by the brake that pools S; C2 by one that does not
        b = a.toarray()
        b[3, 4] = 15                                                                            # now C talks to its own brake: half of that brake's input, and that brake is all of C's brake
        assert np.allclose(echo(sparse.csr_matrix(b), brakes, np.array([3, 5, 8])), [.5, 0, 0]), echo(sparse.csr_matrix(b), brakes, np.array([3, 5, 8]))
        kept = dict(cell=list(range(100, 160)), road=[1] * 20 + [0] * 40, triad=[1] * 60, brake=[.3] * 10 + [.1] * 10 + [.2] * 40, type=["AOTU019", "AOTU019"] + ["X"] * 58, side=["right", "left"] * 30)
        who = np.arange(100, 160)[::-1]
        up = np.where(np.isin(who, np.arange(100, 110)), 5., np.where(np.isin(who, np.arange(110, 120)), 2., 0.))      # the ten on a road with more brake highest, then the other ten
        first = np.where(np.isin(who, np.arange(100, 120, 2)), 3., 0.)                                                 # after the first stage the right ones on a road are up
        lives = {c: (120., first, up + .01 * np.arange(60)[::-1] * (c - 20)) for c in (21, 22, 23)}
        ok, n = many(kept, who, lives)
        assert ok == {1: True, 2: True, 3: True, 4: True, 5: True, "kill": False} and n["on_a_road"] == [20, 20, 20] and n["chance"] == 10., (ok, n)
        ok, n = many(kept, who, {c: (-120., first, -up) for c in (21, 22, 23)})
        assert ok == {1: False, 2: False, 3: False, 4: False, 5: True, "kill": True}, (ok, n)
        sys.exit(print("fake: as expected"))
    if sys.argv[1:2] == ["score"]:                                             # needs only numpy: the kept per-cell list and the folder of the plasticity line's L173
        import json
        from pathlib import Path
        kept = json.load(open(Path(__file__).resolve().parents[2] / "docs/loops/ideas/salidas/triadas_cells.json"))
        with np.load(Path(sys.argv[2]) / "who.npz") as z:
            who = z["who"]
        lives = {}
        for c in (21, 22, 23):
            with np.load(Path(sys.argv[2]) / f"many_{c}.npz") as z:
                lives[c] = (float(z["pull"]), z["nums"][2], z["nums"][-1])
        ok, n = many(kept, who, lives)
        print(f"{len(who)} cells | of the {HIGH} highest at the end, on a road: {n['on_a_road']} (by chance {n['chance']:.1f}) | the half with more brake higher: {n['more']} | both AOTU019 among them: {n['both']}"
              f" | the helping side higher after the first stage: {n['helps']} | among the {HIGH} highest in all three cords: {n['same']}")
        for k, v in ok.items():
            print(f"  {k}. {MANY_WORDS[k]}: {('reached' if v else 'not reached') if k == 'kill' else ('met' if v else 'fails')}")
        sys.exit()
    from experiments.lazo.brain import Fly
    f = Fly()
    a = abs(f.graph()).tocsr().astype("f4")
    kinds, side = f.type.astype(str), f.side.astype(str)
    down = np.flatnonzero(f.kind.astype(str) == "descending")
    if sys.argv[1:2] == ["cells"]:                                             # for the cells of a kept list: what each hears of the known sense and how much of its brake pools it
        import json
        one = [s for s in groups(f.kind.astype(str), kinds, side) if s[0] == KNOWN[0]]
        got = np.asarray(a.sum(0)).ravel()
        m, d, _ = shares(a, got, one)
        k, road = heard_brake(a, f.sign() < 0, d), roads(a, got, down)
        d, k = np.asarray(d.todense()).ravel(), np.asarray(k.todense()).ravel()
        triad = (d >= SHARE) & (k >= BRAKE)
        triad[one[0][2]] = False
        cells = np.array(json.load(open(sys.argv[2]))["cell"])
        json.dump(dict(sense=KNOWN[0], cell=cells.tolist(), type=kinds[cells].tolist(), side=side[cells].tolist(), hears=np.round(d[cells], 4).tolist(), brake=np.round(k[cells], 4).tolist(),
                       triad=triad[cells].astype(int).tolist(), road=road[cells].astype(int).tolist(), all_on_a_road=np.flatnonzero(triad & road).tolist(),
                       echo=np.round(echo(a, f.sign() < 0, cells), 5).tolist(), brakes=(f.sign()[cells] < 0).astype(int).tolist()), open(sys.argv[3], "w"), indent=0)
        sys.exit(print(f"{len(cells)} cells of the list | triad cells of {KNOWN[0]} among them {int(triad[cells].sum())}, on a road {int((triad & road)[cells].sum())} | in the whole map {int(triad.sum())} and {int((triad & road).sum())}"
                       f" | share of their brake that pools the sense, quartiles over the list: {np.round(np.quantile(k[cells], [.25, .5, .75]), 3).tolist()}"))
    tell(census(a, f.sign() < 0, groups(f.kind.astype(str), kinds, side), down, rng), groups(f.kind.astype(str), kinds, side), kinds, side, f.sign() < 0, sys.argv[1] if sys.argv[1:] else None)
