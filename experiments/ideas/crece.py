"""H47: does the teacher grow by itself? In the plasticity line's robot each cell learns from the brake that reaches it (L170), and that brake was wired by the map. If a braking cell ties to the
cells it fires together with (the inhibitory Hebbian rule of Vogels and others 2011), a cell born late, a scrap cut from its brakes or a hybrid would grow its own teacher from use.
A count on a saved look of the plasticity line (look_says: the robot with its brain as born, the dot swept across the eye; firing of every group of cells, type and side, by arm, way and place):
for each AOTU019, rank the braking groups that fired by how much they fire together with it (correlation over arm x way x place), and ask whether its real brakes (0.05 or more of its brake in the
map) are the ones the rule would pick. It does not run the rule: it asks whether the map's teachers are where co-activity points.
    crece.py map FOLDER_OF_look_says OUT.json     the wiring part (needs the plasticity line's brain.py: run from that checkout with PYTHONPATH=. under a memory cap)
    crece.py FOLDER_OF_look_says MAP.json [after]   the count (needs only numpy); with after, a look added after the count at whether the cell drives the groups that fire most with it
    crece.py fake                      the count on numbers made by hand"""
import json
import sys
from pathlib import Path

import numpy as np

REAL, QUARTER, HALF, RHO, FIRST, REACH, MOST, CORDS, DRIVEN = .05, .25, .5, .3, 10, 5, 4, (21, 22, 23), .01
CELLS = ("AOTU019|left", "AOTU019|right")
ALSO = ("AOTU025|left", "AOTU025|right")
WORDS = {1: f"the real brakes are what co-activity picks: the median rank of a cell's real brakes is in the first quarter of the braking groups that fired, in {MOST} or more of the 6 cases",
         2: f"more firing together, more brake: over the braking groups that reach the cell, the rank correlation of firing together with the share of its brake is {RHO} or more, in {MOST} of 6",
         3: f"it picks the side: a cell's real brakes fire together with it more than with its twin (means), in {MOST} of 6",
         4: f"few false teachers: of the {FIRST} braking groups that fire most together with the cell, {REACH} or more reach it in the map, in {MOST} of 6",
         "kill": f"the median rank of the real brakes is in the second half, in {MOST} or more of the 6 cases"}


def rank_corr(x, y):
    rx, ry = (np.argsort(np.argsort(v)).astype(float) for v in (x, y))
    return float(np.corrcoef(rx, ry)[0, 1]) if len(x) > 2 and rx.std() > 0 and ry.std() > 0 else np.nan


def together(fired, count, names, cell):
    """correlation of every group's firing with the cell's, over the conditions that were visited"""
    ok = count.ravel() > 0
    x = (fired.reshape(-1, fired.shape[-1])[ok] / count.ravel()[ok, None]).astype(float)
    x = x - x.mean(0)
    sd = np.sqrt((x ** 2).sum(0))
    post = x[:, list(names).index(cell)]
    return (x * post[:, None]).sum(0) / np.maximum(sd * np.sqrt((post ** 2).sum()), 1e-12)


def case(fired, count, names, wiring, cell, twin):
    """one cell in one cord -> the numbers of the four bets"""
    names = np.array(names)
    cand = np.array([wiring["brakes"].get(n, 0) == 1 and n != cell for n in names]) & (fired.reshape(-1, len(names)).sum(0) > 0)
    share = np.array([wiring["share"][cell].get(n, 0.) for n in names])
    r, other = together(fired, count, names, cell), together(fired, count, names, twin)
    ix = np.flatnonzero(cand)
    order = ix[np.argsort(-r[ix], kind="stable")]
    place = {int(j): k / max(1, len(order) - 1) for k, j in enumerate(order)}              # 0 = fires most together with the cell
    real = [int(j) for j in ix if share[j] >= REAL]
    reach = ix[share[ix] > 0]
    return dict(cand=len(ix), real=[(str(names[j]), round(float(share[j]), 3), round(float(r[j]), 2), round(place[j], 2)) for j in sorted(real, key=lambda j: -share[j])],
                median=float(np.median([place[j] for j in real])) if real else np.nan, rho=rank_corr(r[reach], share[reach]), reached=len(reach),
                own=float(np.mean(r[real])) if real else np.nan, twin=float(np.mean(other[real])) if real else np.nan,
                first=int((share[order[:FIRST]] > 0).sum()), top=[(str(names[j]), round(float(r[j]), 2), round(float(share[j]), 3)) for j in order[:FIRST]])


def bets(cases):
    n = lambda f: sum(bool(f(c)) for c in cases)
    return {1: n(lambda c: c["median"] <= QUARTER) >= MOST, 2: n(lambda c: c["rho"] >= RHO) >= MOST, 3: n(lambda c: c["own"] > c["twin"]) >= MOST, 4: n(lambda c: c["first"] >= REACH) >= MOST,
            "kill": n(lambda c: c["median"] > HALF) >= MOST}


def tell(cases, labels):
    for c, label in zip(cases, labels):
        print(f"{label}: {c['cand']} braking groups fired, {c['reached']} of them reach the cell | real brakes (group, share of its brake, fires together, place from 0 = first to 1 = last): "
              + "; ".join(f"{a} {b} {r:+.2f} {p:.2f}" for a, b, r, p in c["real"]))
        print(f"    median place of the real brakes {c['median']:.2f} | rank correlation over those that reach it {c['rho']:+.2f} | real brakes fire together with the cell {c['own']:+.2f}, with its twin {c['twin']:+.2f}"
              f" | of the first {FIRST}, reach it {c['first']}")
        print("    the first by firing together (group, fires together, share of the brake): " + "; ".join(f"{a} {r:+.2f} {s}" for a, r, s in c["top"]))
    for k, v in bets(cases).items():
        print(f"  {k}. {WORDS[k]}: {('reached' if v else 'not reached') if k == 'kill' else ('met' if v else 'fails')}")


if __name__ == "__main__":
    if sys.argv[1:] == ["fake"]:
        rng = np.random.default_rng(0)
        names = ["C|left", "C|right"] + [f"B{i}|{s}" for i in range(20) for s in ("left", "right")] + ["E|left"]
        drive = rng.random((2, 2, 8, 2))                                                       # what each side sees, by condition
        fired = np.zeros((2, 2, 8, len(names)))
        fired[..., 0], fired[..., 1] = drive[..., 0], drive[..., 1]
        for i in range(20):
            for s in (0, 1):
                fired[..., 2 + 2 * i + s] = (drive[..., s] if i < 3 else 1 - drive[..., s] if i == 19 else rng.random((2, 2, 8))) + .05 * rng.random((2, 2, 8))      # three braking groups a side fire with that side's cell, one against it
        fired[..., -1] = drive[..., 0]
        count = np.ones((2, 2, 8))
        brakes = {n: int(n[0] == "B") for n in names}
        good = dict(brakes=brakes, share={"C|left": {"B0|left": .5, "B1|left": .3, "B2|left": .1, "B7|left": .01}, "C|right": {"B0|right": .5, "B1|right": .3, "B2|right": .1, "B9|right": .01}})
        cases = [case(fired, count, names, good, a, b) for a, b in (("C|left", "C|right"), ("C|right", "C|left"))] * 3
        assert all(c["cand"] == 40 and len(c["real"]) == 3 and c["median"] <= 2 / 39 + 1e-9 and c["own"] > .9 > c["twin"] and 3 <= c["first"] <= 4 for c in cases), cases[0]
        assert bets(cases) == {1: True, 2: True, 3: True, 4: False, "kill": False}, bets(cases)
        bad = dict(brakes=brakes, share={"C|left": {"B19|left": .6}, "C|right": {"B19|right": .6}})                       # the real brake is the one that fires against the cell
        cases = [case(fired, count, names, bad, a, b) for a, b in (("C|left", "C|right"), ("C|right", "C|left"))] * 3
        assert bets(cases)[1] is False and bets(cases)["kill"] is True and all(c["median"] == 1 and c["first"] == 0 for c in cases), cases[0]
        tell(cases[:2], ["made by hand, left", "made by hand, right"])
        sys.exit(print("fake: as expected"))
    if sys.argv[1:2] == ["map"]:
        from scipy import sparse
        from experiments.lazo.brain import Fly
        f = Fly()
        names = np.unique(np.concatenate([np.load(q)["name"].astype(str) for q in sorted(Path(sys.argv[2]).glob("*.npz"))]))       # every group that fired in some cord
        group = np.char.add(np.char.add(f.type.astype(str), "|"), f.side.astype(str))
        a, neg = abs(f.graph()).tocsc(), f.sign() < 0
        uniq, ix = np.unique(group, return_inverse=True)
        share = {}
        for cell in CELLS + ALSO:
            col = np.asarray(a[:, np.flatnonzero(group == cell)].sum(1)).ravel() * neg                      # what each braking cell gives to the cells of this group
            by = np.bincount(ix, col, len(uniq))
            share[cell] = {str(n): round(float(v / max(by.sum(), 1e-12)), 5) for n, v in zip(uniq, by) if v > 0}
        frac = np.bincount(ix, neg, len(uniq)) / np.bincount(ix, minlength=len(uniq))
        got = np.bincount(ix, np.asarray(a.sum(0)).ravel(), len(uniq))                                     # all the input of each group
        ar, gives = a.tocsr(), {}
        for cell in CELLS + ALSO:                                                                          # added after the count: what part of each group's input comes from the cell (does the cell drive it?)
            by = np.bincount(ix, np.asarray(ar[np.flatnonzero(group == cell)].sum(0)).ravel(), len(uniq))
            gives[cell] = {str(n): round(float(v / max(g, 1e-12)), 5) for n, v, g in zip(uniq, by, got) if v > 0}
        json.dump(dict(brakes={str(n): int(frac[np.searchsorted(uniq, n)] > .5) for n in names}, share=share, gives=gives), open(sys.argv[3], "w"), indent=0)
        sys.exit(print(f"{len(names)} groups of the look, {sum(frac[np.searchsorted(uniq, names)] > .5)} of them braking | groups that brake each cell: " + ", ".join(f"{c} {len(v)}" for c, v in share.items())))
    wiring = json.load(open(sys.argv[2]))
    cases, labels = [], []
    for cord in CORDS:
        with np.load(Path(sys.argv[1]) / f"{cord}.npz") as z:
            fired, count, names = z["fired"], z["count"], z["name"].astype(str)
        for cell, twin in (CELLS, CELLS[::-1]):
            cases.append(case(fired, count, names, wiring, cell, twin))
            labels.append(f"cord {cord}, {cell}")
    tell(cases, labels)
    if "gives" in wiring and sys.argv[3:] == ["after"]:                       # a look after the count, not in the bets: are the first by firing together cells that the cell itself drives?
        print(f"after the count: of the first {FIRST} by firing together, how many get {DRIVEN} or more of their input from the cell itself, and how many of those reach it back")
        for c, label in zip(cases, labels):
            cell = label.split(", ")[1]
            g = [wiring["gives"][cell].get(n, 0.) for n, _, _ in c["top"]]
            print(f"  {label}: driven by the cell {sum(x >= DRIVEN for x in g)} of {FIRST}, of them reach it back {sum(x >= DRIVEN and s > 0 for x, (_, _, s) in zip(g, c['top']))} | "
                  + "; ".join(f"{n} {x:.3f}" for (n, _, _), x in zip(c["top"], g)))
    print("not in the bets, the other pair:")
    for cord in CORDS:
        with np.load(Path(sys.argv[1]) / f"{cord}.npz") as z:
            fired, count, names = z["fired"], z["count"], z["name"].astype(str)
        for cell, twin in (ALSO, ALSO[::-1]):
            c = case(fired, count, names, wiring, cell, twin)
            print(f"  cord {cord}, {cell}: median place of its {len(c['real'])} real brakes {c['median']:.2f} | rank correlation {c['rho']:+.2f} | of the first {FIRST}, reach it {c['first']}")
