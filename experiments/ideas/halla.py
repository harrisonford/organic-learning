"""H38: does the map say beforehand which cells the body will write? The plasticity line's L165 gives a number of its own to every cell for which the robot's eye (LC10a)
is more than 0.05 of the input (295 cells) and lets the body write them. Before that life runs, this count ranks those cells from the wiring alone:
    eye       which eye the cell hears: +1 all from the left eye's LC10a, -1 all from the right, by contacts
    road      how much more it pushes the steering cells of the left than those of the right, in one and two steps; each step counts as the share it is of the
              receiver's input, with the sign of the transmitter
    u1        eye x road, with the one sign of the whole list chosen so that the two AOTU019 come out positive (L161: the body raised them); the primary reading
    u2        u1 x (1 - mean |azimuth| of the eye cells it hears / 90): the same, counting more the cells that hear the front of the eye
The steering cells are the plasticity line's (l129.steers): output cells with 30 contacts or more from CB0757 and LAL124, most of them from one side.
Not copied: its l68.ready sets to zero the contacts of one doubtful type; this count keeps them. The azimuth of the views is not signed by eye, so it only says how far from the front.
    halla.py FOLDER_OF_F03_LIVES                      the count; writes the ranking to docs/loops/ideas/salidas/halla_pred.json (needs the plasticity line's code)
    halla.py score FOLDER_OF_L165                     scores the bets on the lives the plasticity line saved (needs only numpy)
    halla.py fake
"""
import json
import sys
from pathlib import Path

import numpy as np

KEPT = Path(__file__).resolve().parents[2] / "docs" / "loops" / "ideas" / "salidas" / "halla_pred.json"
SHARE, FELT, TURNS, TOP, FIRST, MANY = .05, 30, ("CB0757", "LAL124"), 30, 10, 40
WORDS = {1: f"both AOTU019 among the {TOP} that rose most, in 2 cords of 3", 2: f"in the mean of the three cords, 4 or more of my first {FIRST} by u1 are among the {TOP} that rose most",
         3: f"in the mean of the three cords, over the {MANY} cells with most |u1| the rank correlation of u1 with the rise is 0.3 or more", 4: f"neither AOTU025 among the {TOP} that rose most, in 2 cords of 3",
         5: f"counting the front (u2) reads better than u1: its correlation over its own {MANY} cells is higher",
         "kill": f"at most 1 of my first {FIRST} among the {TOP} that rose most and that correlation under 0.1: the map, read so, does not say which cells the body writes"}


def steers(kinds, side, g, dn):
    """{side: output cells that feel the turn cells, most from one side}, as l129.steers"""
    a = abs(g)
    l, r = (np.asarray(a[np.flatnonzero(np.isin(kinds, TURNS) & (side == s))].sum(0)).ravel()[dn] for s in ("left", "right"))
    mine = dn[(l + r >= FELT) & (np.abs(l - r) > .5 * (l + r))]
    return {s: np.sort(mine[side[mine] == s]) for s in ("left", "right")}


def predict(g, az, lc, left, goal):
    """for every cell: share of its input that is the eye, which eye it hears (+1 left, -1 right), how far from the front, road to the steering cells (left minus right) in two steps and in one"""
    from scipy import sparse
    n, a = g.shape[0], abs(g)
    got, from_eye = np.asarray(a.sum(0)).ravel(), np.asarray(a[lc].sum(0)).ravel()
    share, heard = from_eye / np.maximum(got, 1e-12), np.maximum(from_eye, 1e-12)
    eye, front = a[lc].T @ np.where(left, 1., -1.) / heard, a[lc].T @ np.abs(az[lc]) / heard
    step = (g @ sparse.diags(1 / np.maximum(got, 1e-12))).tocsr()              # each contact as the share it is of the receiver's input, signed
    t = np.zeros(n)
    t[goal["left"]], t[goal["right"]] = 1, -1
    one = step @ t
    road = one + step @ one
    share[lc] = 0
    share[np.concatenate(list(goal.values()))] = 0
    return share, eye, front, road, one


def ranks(v):
    r = np.empty(len(v), int)
    r[np.argsort(-v)] = np.arange(1, len(v) + 1)
    return r


def read(u, rise):
    """(how many of the FIRST of the prediction are among the TOP that rose most, rank correlation over the MANY cells the prediction says most about)"""
    k = np.argsort(-np.abs(u))[:MANY]
    return int((ranks(rise)[np.argsort(-u)[:FIRST]] <= TOP).sum()), float(np.corrcoef(ranks(u[k]), ranks(rise[k]))[0, 1])


def report(lives, pred):
    """lives: {cord: (who, lift at the end)} of the arm free; pred: the kept ranking. Prints the score of the bets and returns them"""
    cells = np.array(pred["cell"])
    where = {c: i for i, c in enumerate(cells)}
    kinds, rises, place = np.array(pred["type"]), [], {}
    for cord, (who, lift) in sorted(lives.items()):
        ix = np.array([where.get(int(c), -1) for c in who])
        rise = np.full(len(cells), np.nan)
        rise[ix[ix >= 0]] = lift[ix >= 0]
        rank = ranks(lift)
        place[cord] = {t: [int(rank[i]) for i, c in enumerate(who) if where.get(int(c), -1) >= 0 and kinds[where[int(c)]] == t] for t in ("AOTU019", "AOTU025")}
        rises.append(rise)
        print(f"cord {cord}: {len(who)} cells, {int((ix >= 0).sum())} of them in my list of {len(cells)} | rank by rise: AOTU019 {place[cord]['AOTU019']}, AOTU025 {place[cord]['AOTU025']} | "
              f"own current at the end: sd {lift.std():.2f} mV, the {TOP}th that rose most {np.sort(lift)[-TOP]:+.2f}")
    if len(rises) < 3:
        return print(f"only {len(rises)} of 3 cords saved: not scored") or {}
    mean = np.nanmean(rises, 0)
    ok = ~np.isnan(mean)
    (h1, c1), (h2, c2) = (read(np.array(pred[k])[ok], mean[ok]) for k in ("u1", "u2"))
    print(f"mean of the three cords: of my first {FIRST}, among the {TOP} that rose most: u1 {h1}, u2 {h2} (by chance {FIRST * TOP / ok.sum():.1f}) | rank correlation over the {MANY} with most to say: u1 {c1:+.2f}, u2 {c2:+.2f}")
    two = lambda f: sum(map(f, place.values())) >= 2
    out = {1: two(lambda p: len(p["AOTU019"]) == 2 and max(p["AOTU019"]) <= TOP), 2: h1 >= 4, 3: c1 >= .3, 4: two(lambda p: len(p["AOTU025"]) == 2 and min(p["AOTU025"]) > TOP), 5: c2 > c1, "kill": h1 <= 1 and c1 < .1}
    for k, v in out.items():
        print(f"  {k}. {WORDS[k]}: {('reached' if v else 'not reached') if k == 'kill' else ('met' if v else 'fails')}")
    return out


if __name__ == "__main__":
    if sys.argv[1:] == ["fake"]:
        from scipy import sparse
        # 12 cells: 0-1 left eye, 2-3 right eye, 4-5 push the steering of their own side, 6-7 that of the other side, 8 hears both eyes and leads nowhere, 9 feeds both, 10-11 steering cells left and right
        w = np.zeros((12, 12))
        w[[0, 1], 4], w[[2, 3], 5], w[[0, 1], 6], w[[2, 3], 7], w[[0, 2], 8] = 10, 10, 10, 10, 10
        w[4, 10], w[5, 11], w[6, 11], w[7, 10], w[9, 10], w[9, 11] = 20, 20, 20, 20, 20, 20
        g, az = sparse.csr_matrix(w), np.array([30, 10, 10, 30.] + [np.nan] * 8)
        share, eye, front, road, one = predict(g, az, np.arange(4), np.array([True, True, False, False]), dict(left=np.array([10]), right=np.array([11])))
        assert np.allclose(share[4:9], 1) and share[:4].sum() == 0 and share[10:].sum() == 0 and np.allclose(eye[4:9], [1, -1, 1, -1, 0]) and np.allclose(front[4:9], 20), (share, eye, front)
        assert np.allclose(road[4:8], np.array([1, -1, -1, 1]) / 3) and road[8] == 0 and np.allclose((eye * road)[4:9], np.array([1, 1, -1, -1, 0]) / 3), road
        FIRST, TOP, MANY = 2, 3, 6
        pred = dict(cell=list(range(8)), type=["AOTU019", "AOTU019", "AOTU025", "AOTU025", "a", "b", "c", "d"], u1=[5, 4, 0, 0, 1, 0, -1, -2.], u2=[1, 2, 0, 0, 5, 0, -1, -2.])
        (h, c), (h2, c2) = (read(np.array(pred[k]), np.array([6, 5, 0, .1, 1, 0, -1, -2.])) for k in ("u1", "u2"))
        assert h == 2 and c > .95 and h2 == 2 and c2 < c, (h, c, h2, c2)
        got = report({c: (np.arange(8)[::-1], (np.array([6, 5, 0, .1, 1, 0, -1, -2.]) + .01 * c)[::-1]) for c in (21, 22, 23)}, pred)
        assert got == {1: True, 2: False, 3: True, 4: True, 5: False, "kill": False}, got            # 2 asks for 4 of the first and this made-up list has a first of 2
        assert report({21: (np.arange(8), np.zeros(8))}, pred) == {}
        sys.exit(print("fake: as expected"))
    if sys.argv[1] == "score":
        lives = {}
        for c in (21, 22, 23):
            p = Path(sys.argv[2]) / f"free_{c}.npz"
            if p.exists():
                with np.load(p) as q:
                    lives[c] = (q["who"], q["lifts"][-1])
        report(lives, json.loads(KEPT.read_text()))
        sys.exit()
    from experiments.lazo.brain import Fly
    from experiments.lazo.retina import views
    f = Fly()
    g = f.graph()
    az, _, _ = views(f, g)
    kinds, side = f.type.astype(str), f.side.astype(str)
    lc = f.pick("LC10a")
    lc = lc[~np.isnan(az[lc])]
    with np.load(next(Path(sys.argv[1]).glob("repartida_quieto_eje_invertido_*.npz"))) as z:
        dn = z["dn"]
    goal = steers(kinds, side, g, dn)
    share, eye, front, road, one = predict(g, az, lc, side[lc] == "left", goal)
    who = np.flatnonzero(share > SHARE)
    k19 = who[kinds[who] == "AOTU019"]
    raw = eye * road
    turn = 1 if raw[k19].mean() > 0 else -1
    u1 = turn * raw[who]
    u2 = u1 * np.clip(1 - front[who] / 90, 0, 1)
    print(f"{len(lc)} eye cells ({int((side[lc] == 'left').sum())} left) | steering cells: {len(goal['left'])} left, {len(goal['right'])} right | cells for which the eye is more than {SHARE} of the input: {len(who)} of {len(np.unique(kinds[who]))} types")
    print(f"AOTU019 before choosing the sign: eye {' '.join(f'{v:+.2f}' for v in eye[k19])}, road {' '.join(f'{v:+.4f}' for v in road[k19])} (one step {' '.join(f'{v:+.4f}' for v in one[k19])}) | sign chosen {turn:+d}")
    print(f"which eye the {len(who)} hear: only one (|eye| over 0.9) {int((np.abs(eye[who]) > .9).sum())}, both about alike (under 0.2) {int((np.abs(eye[who]) < .2).sum())}")
    for tag, u in (("u1", u1), ("u2", u2)):
        order, rank = np.argsort(-u), ranks(u)
        print(f"\nby {tag}: positive {int((u > 1e-4).sum())}, negative {int((u < -1e-4).sum())}, about none {int((np.abs(u) <= 1e-4).sum())} | the first is {u[order[0]] / u[order[2]]:.1f} times the third and {u[order[0]] / u[order[FIRST - 1]]:.0f} times the {FIRST}th")
        for t in ("AOTU019", "AOTU025"):
            print(f"  {t}: " + " | ".join(f"{side[who[i]][:1].upper()} {tag} {u[i]:+.4f}, rank {rank[i]}, eye share {share[who[i]]:.2f}, hears {front[who[i]]:.0f} deg from the front" for i in np.flatnonzero(kinds[who] == t)))
        print(f"  first {TOP}: " + ", ".join(f"{kinds[who[i]] or '(no type)'} {side[who[i]][:1].upper()} {u[i]:+.3f}" for i in order[:TOP]))
        print("  last 10: " + ", ".join(f"{kinds[who[i]] or '(no type)'} {side[who[i]][:1].upper()} {u[i]:+.3f}" for i in order[::-1][:10]))
    KEPT.write_text(json.dumps(dict(cell=[int(c) for c in who], type=[str(kinds[c]) for c in who], side=[str(side[c]) for c in who], u1=[round(float(v), 6) for v in u1], u2=[round(float(v), 6) for v in u2],
                                    share=[round(float(share[c]), 4) for c in who]), separators=(",", ":")) + "\n")
