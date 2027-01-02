"""H41: is there a teacher in the map? The plasticity line's rule keeps what is followed by "seeing more", and the number it hears (how much dark object the LC10a cover) does not
change steadily from the front to the back of the eye: in the right eye it is flat from 27 to 45 deg, lowest near 78 deg and rises again behind (its L163, measured with no brain).
A consequence teaches in the whole field only if it changes the same way at every place when the thing comes to the front. This count asks the wiring: of what hangs from the eye
cells, is anything steadier than the cover?
    Each LC10a cell looks some way from the front (|azimuth| of the plasticity line's views); bins of WIDTH deg, each eye apart.
    cover(bin)         LC10a cells that look there: a stand-in for the number the rule hears now
    answer(type, bin)  contacts from the LC10a of that bin onto the cells of a type: what the type gets when a thing is there (the MANY types that get most from the eye)
    pull(bin)          what the LC10a of that bin ask of the steering cells, through one to three steps, each step as the share it is of the receiver's input, signed (H38's road)
    steady             rank correlation with distance from the front over the bins from FROM deg back: -1 a steady fall, +1 a steady rise. Steady is STEADY or more, either way.
    by chance          the same after dealing the cells' places again within each eye, SHUFFLES times
    maestro.py FOLDER_OF_F03_LIVES     the count (needs the plasticity line's code; the folder gives the output cells, as in halla.py)          maestro.py fake
"""
import sys
from pathlib import Path

import numpy as np

WIDTH, MANY, STEADY, FROM, SHUFFLES, STEPS = 15., 40, .9, 22.5, 200, 3


def rank_corr(a, b):
    from scipy.stats import rankdata
    ra, rb = rankdata(a), rankdata(b)
    return float(np.corrcoef(ra, rb)[0, 1]) if np.ptp(ra) > 0 and np.ptp(rb) > 0 else 0.


def bins(far):
    which = (far // WIDTH).astype(int)
    used = np.unique(which)
    return which, used, used * WIDTH + WIDTH / 2


def profile(which, used, weight):
    """what a thing at each bin gives: the sum of the weights of the eye cells that look there ([bin] or [bin, type])"""
    return np.array([weight[which == b].sum(0) for b in used])


def steady(answer, mid):
    k = mid >= FROM
    return rank_corr(answer[k], mid[k]) if k.sum() >= 4 else 0.


def reach(step, t, steps=STEPS):
    """what each cell does to the goal t through one to `steps` steps"""
    v, total = t, 0
    for _ in range(steps):
        v = step @ v
        total = total + v
    return total


def chance(far, weight, rng):
    """how many of the columns of weight come out steady when the cells' places are dealt again"""
    n = []
    for _ in range(SHUFFLES):
        which, used, mid = bins(rng.permutation(far))
        p = profile(which, used, weight)
        n.append(sum(abs(steady(p[:, j], mid)) >= STEADY for j in range(p.shape[1])))
    return float(np.mean(n))


if __name__ == "__main__":
    if sys.argv[1:] == ["fake"]:
        from scipy import sparse
        far = np.arange(2.5, 150, 5)                                                                       # 30 cells, one every 5 deg
        w = np.stack([np.exp(-far / 40), np.exp(-((far - 70) / 20) ** 2), far / 150, np.where((far < 30) | (far > 100), 1., .2)], 1)   # front, bump, rise, front and back
        which, used, mid = bins(far)
        p = profile(which, used, w)
        got = [steady(p[:, j], mid) for j in range(4)]
        assert got[0] <= -STEADY and got[2] >= STEADY and abs(got[1]) < STEADY and abs(got[3]) < STEADY, got
        assert np.allclose(profile(which, used, np.ones(30)), 3) and len(mid) == 10 and mid[0] == 7.5
        assert chance(far, w, np.random.default_rng(0)) < 1, "dealt again, almost nothing is steady"
        g = sparse.csr_matrix(np.array([[0, 2, 0, 0, 0], [0, 0, -1, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 1], [0, 0, 0, 0, 0.]]))     # a chain 0 -> 1 -| 2 -> 3 -> 4
        step = (g @ sparse.diags(1 / np.maximum(np.asarray(abs(g).sum(0)).ravel(), 1e-12))).tocsr()
        v = reach(step, np.array([0, 0, 0, 1., 0]))
        assert np.allclose(v, [-1, -1, 1, 0, 0]), v                                                        # cell 2 in one step, cell 1 in two (through an inhibitory contact), cell 0 in three
        sys.exit(print("fake: as expected"))
    from scipy import sparse

    import halla
    from experiments.lazo.brain import Fly
    from experiments.lazo.retina import views
    f = Fly()
    g = f.graph()
    az, _, _ = views(f, g)
    kinds, side = f.type.astype(str), f.side.astype(str)
    lc = f.pick("LC10a")
    lc = lc[~np.isnan(az[lc])]
    far, left = np.abs(az[lc]), side[lc] == "left"
    with np.load(next(Path(sys.argv[1]).glob("repartida_quieto_eje_invertido_*.npz"))) as z:
        dn = z["dn"]
    goal = halla.steers(kinds, side, g, dn)
    a = abs(g).tocsr()
    got = np.asarray(a.sum(0)).ravel()
    step = (g @ sparse.diags(1 / np.maximum(got, 1e-12))).tocsr()
    t = np.zeros(g.shape[0])
    t[goal["left"]], t[goal["right"]] = 1, -1
    raw = np.where(left, 1., -1.) * reach(step, t)[lc]
    pull = raw * (1 if raw.sum() > 0 else -1)                                                              # + = the way most of the eye asks
    al = a[lc].tocsc()
    heard = np.asarray(al.sum(0)).ravel()
    heard[lc] = 0
    total = {x: heard[kinds == x].sum() for x in np.unique(kinds[heard > 0]) if x}
    names = sorted(total, key=total.get, reverse=True)[:MANY]
    onto = np.stack([np.asarray(al[:, np.flatnonzero(kinds == x)].sum(1)).ravel() for x in names], 1)
    print(f"{len(lc)} eye cells ({int(left.sum())} left), {int((az[lc] < 0).sum())} of them look across the midline | steering cells {len(goal['left'])} left, {len(goal['right'])} right | "
          f"eye cells that ask the other way: {int((pull < 0).sum())} | bins of {WIDTH:.0f} deg; steady = rank correlation with distance over the bins from {FROM} deg back")
    rng, found, best = np.random.default_rng(0), {}, {}
    for eye, k in (("left", left), ("right", ~left)):
        which, used, mid = bins(far[k])
        cover, p, ans = profile(which, used, np.ones(k.sum())), profile(which, used, pull[k]), profile(which, used, onto[k])
        s = {x: steady(ans[:, j], mid) for j, x in enumerate(names)}
        found[eye] = {x for x in names if abs(s[x]) >= STEADY}
        best[eye] = (mid[np.argmax(cover)], mid[np.argmax(p)])
        row = lambda v: " ".join(f"{x:6.2f}" for x in v / np.abs(v).max())
        print(f"\n{eye} eye, bins' middles   {' '.join(f'{m:6.1f}' for m in mid)}")
        print(f"  cover (cells)          {' '.join(f'{c:6.0f}' for c in cover)} | steady {steady(cover, mid):+.2f} | best bin {best[eye][0]:.1f}")
        print(f"  pull, share of its best {row(p)} | steady {steady(p, mid):+.2f} | best bin {best[eye][1]:.1f}")
        print(f"  pull per cell           {row(p / cover)} | steady {steady(p / cover, mid):+.2f}")
        print(f"  steady types: {len(found[eye])} of {MANY} ({' '.join(f'{x} {s[x]:+.2f}' for x in names if x in found[eye])}) | by chance {chance(far[k], onto[k], rng):.1f} | "
              f"the pull steady by chance in {chance(far[k], pull[k][:, None], rng):.2f} of the deals")
        for i, x in enumerate(names):
            if i < 10 or x in ("AOTU019", "AOTU025"):
                print(f"    {i + 1:>2} {x:<14} {row(ans[:, i])} | steady {s[x]:+.2f} | best bin {mid[np.argmax(ans[:, i])]:.1f}")
    both = [x for x in names if x in found["left"] and x in found["right"]]
    print(f"\nsteady in both eyes: {len(both)} of {MANY}: {' '.join(both)}")
    print(f"the pull's best bin against the cover's: left {best['left'][1]:.1f} against {best['left'][0]:.1f}, right {best['right'][1]:.1f} against {best['right'][0]:.1f}")
