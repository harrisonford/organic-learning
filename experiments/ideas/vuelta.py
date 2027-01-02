"""H28: does the map give what comes up from the body a ready sign for turning? Reads what the Fable line kept; fires nothing, loads no map.
Its suben_lado.npz: each of the 649 lines by which a body reports to the fly's brain (types of ascending cell and of touch cell of the head), fired from the left
side alone and from the right alone at 100 Hz, and the rate of the 1,303 output cells. Read through that line's cords: the turn each line asks from each side.
A line comes sorted by side when the part of its turn that flips with the side fired is larger than the part that does not, is a tenth or more of the flipping part
of the whole eye of one side (LC10a at 100 Hz, visual.npz, same bench), and has one sign in five cords of seven.
Controls: the cords dealt at random among the output cells (the same deal for every cord), among all of them and within each side.
python vuelta.py SUBEN_LADO.npz VISUAL.npz CORD.npz...      python vuelta.py fake"""
import sys

import numpy as np

WAY = np.array([-1, 1, 1, -1.])
LEAST, AGREE, DRAWS = .1, 5, 200


def read(lado, visual, cords):
    z, v = np.load(lado), np.load(visual)
    assert (z["dn"] == v["dn"]).all()
    cord, pull = (lambda s: s.sum(0) if s.ndim == 3 else s), []
    for p in cords:
        c = np.load(p)
        assert (c["dn"] == z["dn"]).all()
        pull.append(WAY @ cord(np.maximum(c["s"], 0)) * v["sign"] / 100)
    eye = v["rate"][[str(t) for t in v["types"]].index("LC10a")]
    return dict(names=z["names"].astype(str), kind=z["kind"].astype(str), cells=z["cells"], rate=z["rate"].astype(float), side=z["side"].astype(str), pull=np.array(pull), eye=eye.astype(float))


def parts(pull, rate, unit):
    """cord x line: the part of the turn that flips with the side fired (+ = towards the side that fires) and the part that does not, over the eye's flipping part"""
    turn = np.einsum("cd,lsd->cls", pull, rate)                                       # + = left
    return (turn[..., 0] - turn[..., 1]) / 2 / unit[:, None], (turn[..., 0] + turn[..., 1]) / 2 / unit[:, None]


def tally(flip, same):
    """per line: +1 sorted towards its side, -1 sorted away, 0 not sorted"""
    ok = (abs(flip) >= LEAST) & (abs(flip) > abs(same))
    return np.where((ok & (flip > 0)).sum(0) >= AGREE, 1, np.where((ok & (flip < 0)).sum(0) >= AGREE, -1, 0))


def report(d):
    pull, rate, side = d["pull"], d["rate"], d["side"]
    raw = (pull @ d["eye"][0] - pull @ d["eye"][1]) / 2
    unit = abs(raw)
    print(f"{len(d['names'])} lines, {len(pull)} cords. The eye of one side, flipping part in each cord (+ = towards the side that fires): " + " ".join(f"{x:+.2f}" for x in raw))
    flip, same = parts(pull, rate, unit)
    t = tally(flip, same)
    moves = ((abs(flip) + abs(same) >= LEAST).sum(0) >= AGREE)
    n, to, away = int((t != 0).sum()), int((t > 0).sum()), int((t < 0).sum())
    print(f"lines that ask a tenth of the eye or more in {AGREE} cords: {int(moves.sum())}. Sorted by side: {n} (towards their side {to}, away {away}); "
          + ", ".join(f"{k} {int(((t != 0) & (d['kind'] == k)).sum())} of {int((d['kind'] == k).sum())}" for k in np.unique(d["kind"])))
    rng, null = np.random.default_rng(0), {"all": [], "side": []}
    groups = [np.flatnonzero(side == s) for s in np.unique(side)]
    for _ in range(DRAWS):
        null["all"].append(int((tally(*parts(pull[:, rng.permutation(pull.shape[1])], rate, unit)) != 0).sum()))
        deal = np.arange(pull.shape[1])
        for g in groups:
            deal[g] = rng.permutation(g)
        null["side"].append(int((tally(*parts(pull[:, deal], rate, unit)) != 0).sum()))
    for k, label in (("all", "among all output cells"), ("side", "within each side")):
        print(f"   cords dealt at random {label}: median {np.median(null[k]):.0f}, 95th percentile {np.percentile(null[k], 95):.0f}, most {max(null[k])}")
    size = np.median(abs(flip), 0) * (t != 0)
    order = np.argsort(-size)[:12]
    print("the strongest sorted lines | kind | cells left, right | flipping part over the eye's, median and range over cords | fixed part, median | output cells over 5 Hz: left side fires, right side fires")
    for i in order[size[order] > 0]:
        print(f"   {d['names'][i]:18s} {d['kind'][i][:9]:9s} {d['cells'][i][0]:3d} {d['cells'][i][1]:3d} | {np.median(flip[:, i]):+.2f} ({flip[:, i].min():+.2f} to {flip[:, i].max():+.2f}) | {np.median(same[:, i]):+.2f} | "
              f"{int((rate[i, 0] > 5).sum())}, {int((rate[i, 1] > 5).sum())}")
    best = size.max() if n else 0.
    top = np.percentile(null["all"], 95)
    print(f"4. thirty sorted lines or more: {n} -> {'met' if n >= 30 else 'failed'}")
    print(f"5. one way holds two thirds or more: {max(to, away)} of {n} ({max(to, away) / max(n, 1):.2f}) -> {'met' if n and max(to, away) >= 2 * n / 3 else 'failed'}")
    print(f"6. the strongest asks half the eye or more: {best:.2f} -> {'met' if best >= .5 else 'failed'}")
    print(f"what kills it: fewer than ten, or no more than the random deal among all cells gives ({top:.0f}) -> {'met' if n < 10 or n <= top else 'not met'}")
    return t


if __name__ == "__main__":
    if "fake" in sys.argv:                                                            # six output cells; the cords turn left with the left three and right with the right three
        pull = np.tile([1., 1, 1, -1, -1, -1], (7, 1))
        L, R, none = [10., 10, 10, 0, 0, 0], [0., 0, 0, 10, 10, 10], [0.] * 6
        rate = np.array([[L, R], [R, L], [L, L], [[.5, 0, 0, 0, 0, 0], none]])         # towards, away, a hand, too weak
        d = dict(names=np.array(["towards", "away", "hand", "weak"]), kind=np.array(["ascending"] * 4), cells=np.ones((4, 2), int), rate=rate, side=np.array(["left"] * 3 + ["right"] * 3), pull=pull, eye=np.array([L, R]))
        DRAWS = 20
        got = report(d)
        assert list(got) == [1, -1, 0, 0], got
        sys.exit(print("fake: as expected"))
    report(read(sys.argv[1], sys.argv[2], sys.argv[3:]))
