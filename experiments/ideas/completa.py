"""H43: the number ends where it makes up for what the wiring lacks. Between the two cells of a left-right pair, the one whose road to the steering cells is weaker should end
with the larger number. This fly's map is lopsided (H38: the left AOTU019 gives the steering cells 0.360 and the right 0.226), and in the plasticity line's lives the right one
ended higher every time (seen before writing this: it is what suggested the idea, not a test of it).
    completa.py born FOLDER_OF_L161 FOLDER_OF_L162     what the saved lives say, read only: with no pull, how far from the front the dot rests from each start, at birth and at the end
    completa.py                                        from the frozen ranking of H38 (salidas/halla_pred.json): the pairs and which twin is weaker; writes salidas/completa_pred.json
    completa.py score FOLDER_OF_L165                   the bets on L165 free (a number in 295 cells)          completa.py fake
"""
import json
import sys
from pathlib import Path

import numpy as np

FLOOR, GAP, SHARE, CORR, SKIP, CORDS = .005, .5, .6, -.3, 100, (21, 22, 23)
KEPT = Path(__file__).resolve().parents[2] / "docs/loops/ideas/salidas"


def rank_corr(a, b):
    from scipy.stats import rankdata
    ra, rb = rankdata(a), rankdata(b)
    return float(np.corrcoef(ra, rb)[0, 1]) if np.ptp(ra) > 0 and np.ptp(rb) > 0 else 0.


def pairs(pred):
    """types with one ranked cell on each side, both with a road of FLOOR or more and of the same sign: (type, left cell, right cell, log of the right road over the left)"""
    t, s, u, c = (np.array(pred[k]) for k in ("type", "side", "u1", "cell"))
    out = []
    for x in np.unique(t):
        l, r = np.flatnonzero((t == x) & (s == "left")), np.flatnonzero((t == x) & (s == "right"))
        if x and len(l) == 1 and len(r) == 1 and min(abs(u[l[0]]), abs(u[r[0]])) >= FLOOR and u[l[0]] * u[r[0]] > 0:
            out.append((str(x), int(c[l[0]]), int(c[r[0]]), float(np.log(abs(u[r[0]]) / abs(u[l[0]])))))
    return out


def rests(tests):
    """tests (times, pulls tried, starts, steps) -> how far from the front the dot rests with no pull, (times, start left / right)"""
    return np.abs(np.median(tests[:, 0, :, SKIP:], -1))


def judge(ps, lives):
    """lives {cord: (who, numbers at the end)} -> the bets on L165"""
    share, strong, corr, first = [], [], [], []
    for who, lift in lives.values():
        at = {int(w): i for i, w in enumerate(who)}
        d = np.array([lift[at[r]] - lift[at[l]] for _, l, r, _ in ps])                 # right minus left
        ratio = np.array([q for *_, q in ps])
        big = np.abs(d) >= GAP
        weak = np.sign(d[big]) == -np.sign(ratio[big])                                 # the twin with the weaker road ended higher
        share.append(weak.mean() if big.any() else .5)
        strong.append(1 - weak.mean() if big.any() else .5)
        corr.append(rank_corr(ratio, d))
        first.append(bool(d[[x for x, *_ in ps].index("AOTU019")] > 0))
    return {1: sum(first) >= 2, 2: float(np.mean(share)) >= SHARE, 3: float(np.mean(corr)) <= CORR, "kill": float(np.mean(strong)) >= SHARE}, dict(share=share, corr=corr, first=first)


WORDS = {1: "the right AOTU019 ends above the left, 2 cords of 3", 2: f"the weaker twin ends higher in {SHARE:.0%} or more of the pairs that differ by {GAP} mV or more (mean of the cords)",
         3: f"over the pairs, right minus left number against the log of right over left road: rank correlation of {CORR} or under (mean)",
         "kill": f"the stronger twin ends higher in {SHARE:.0%} or more of those pairs"}

if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["fake"]:
        pred = dict(type=["A", "A", "B", "B", "C", "C", "C", "D", "D", "", ""], side=["left", "right"] * 2 + ["left", "left", "right"] + ["left", "right"] * 2,
                    u1=[.3, .2, .01, .02, .1, .1, .1, .001, .5, .2, .2], cell=list(range(11)))
        ps = pairs(pred)
        assert [p[:3] for p in ps] == [("A", 0, 1), ("B", 2, 3)] and np.isclose(ps[0][3], np.log(2 / 3)), ps          # C has three cells, D a road under the floor, no type no pair
        ps = [("AOTU019", 0, 1, -.5), ("X", 2, 3, .4), ("Y", 4, 5, -.1), ("Z", 6, 7, .2)]
        up = {c: (np.arange(8), np.array([3, 5, 4, 2, 1, 2, 3, 1.])) for c in CORDS}                                    # the weaker twin higher in the four pairs
        assert judge(ps, up)[0] == {1: True, 2: True, 3: True, "kill": False}, judge(ps, up)
        down = {c: (np.arange(8), np.array([5, 3, 2, 4, 2, 1, 1, 3.])) for c in CORDS}
        assert judge(ps, down)[0] == {1: False, 2: False, 3: False, "kill": True}, judge(ps, down)
        same = {c: (np.arange(8), np.ones(8)) for c in CORDS}
        assert judge(ps, same)[0] == {1: False, 2: False, 3: False, "kill": False}, judge(ps, same)
        t = np.zeros((2, 3, 2, 400))
        t[0, 0, 0], t[0, 0, 1], t[1, 0, 0], t[1, 0, 1] = 10, -30, 8, -12
        assert np.allclose(rests(t), [[10, 30], [8, 12]])
        sys.exit(print("fake: as expected"))
    if a[:1] == ["born"]:
        for folder, arm in zip(a[1:], ("free", "play")):
            for c in CORDS:
                with np.load(Path(folder) / f"{arm}_{c}.npz") as z:
                    r, lift = rests(z["tests"]), z["lifts"]
                    end = lift[-1] if lift.ndim == 2 else lift[-1, -1]
                print(f"{arm} cord {c}: with no pull the dot rests (deg from the front; from the left start / from the right start) at birth {r[0, 0]:.0f} / {r[0, 1]:.0f}"
                      + "".join(f" | then {x[0]:.0f} / {x[1]:.0f}" for x in r[1:]) + f" | right minus left at birth {r[0, 1] - r[0, 0]:+.0f}, at the end {r[-1, 1] - r[-1, 0]:+.0f}"
                      f" | AOTU019 ends {end[0]:+.1f} / {end[1]:+.1f} mV")
        sys.exit()
    pred = json.loads((KEPT / "halla_pred.json").read_text())
    ps = pairs(pred)
    if a[:1] == ["score"]:
        lives = {}
        for c in CORDS:
            with np.load(Path(a[1]) / f"free_{c}.npz") as z:
                lives[c] = z["who"], z["lifts"][-1]
        got, n = judge(ps, lives)
        print(f"{len(ps)} pairs | weaker twin higher, cord by cord: {' · '.join(f'{x:.2f}' for x in n['share'])} | rank correlation {' · '.join(f'{x:+.2f}' for x in n['corr'])} | right AOTU019 above: {n['first']}")
        for k, ok in got.items():
            print(f"  {k}. {WORDS[k]}: {('reached' if ok else 'not reached') if k == 'kill' else ('met' if ok else 'fails')}")
        sys.exit()
    (KEPT / "completa_pred.json").write_text(json.dumps([dict(type=x, left=l, right=r, log_right_over_left=round(q, 4), weaker="right" if q < 0 else "left") for x, l, r, q in ps], indent=1) + "\n")
    print(f"{len(ps)} pairs of one cell a side with a road of {FLOOR} or more on both | the right twin is the weaker in {sum(q < 0 for *_, q in ps)}")
    for x, l, r, q in sorted(ps, key=lambda p: -abs(p[3])):
        print(f"  {x:<16} right over left road x{np.exp(q):.2f} -> the {'right' if q < 0 else 'left'} one should end higher")
