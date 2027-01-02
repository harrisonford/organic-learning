"""H40, a bench with no fly in it: a mature cell dies when the rule that wrote it would now unwrite it. The cord is a copy of the form of the Fable line's F58 (one branch):
each motor unit has one young cell whose contacts the rule writes (contact from a complaint cell to a unit grows when the unit's twitch is followed by that complaint falling);
a young cell that holds ROOM matures, its contacts stop changing, and a blank one is born. Added here: a mature cell keeps a reserve. What the rule would write today on the
cell's own contacts is its pay; pay fills the reserve up to a ceiling; a cell whose reserve runs out dies and its contacts go with it.
The world is made up: CELLS complaint cells, each quieted by one of UNITS units. A new body: for every cell the unit that quiets it is another one, and the old one now makes it
louder (by half as much, so that a cord that knows the new body still quiets more than it stirs).
    lives   change   the first body half of the life, the new body the other half          same    the first body all along
            fresh    a blank cord in the new body for half a life (what learning it from nothing gives)          blank   no cord, only twitches, in the new body
            idle     no cord, in the first body
    arms    none (nobody dies, as F58)          pay (the reserve)
    muere.py          5 seeds, under a minute          muere.py fake
Everything here is made up to see the logic of the rule; it says nothing of the fly.
"""
import sys
import time

import numpy as np

DT, LONG, SEEDS, CELLS, UNITS = .02, 400., 5, 24, 4
ETA, ROOM, EVERY, LAST, MARK, USUAL, SLOW, MOST = .5, 2., 2., .2, .5, 5., .3, 3.      # the rule's rate; what a cell holds; a twitch every so long, lasting, remembered; "usual"; the body's lag; the most a unit gives
KAPPA = ETA * CELLS / ROOM                                                             # the reserve moves about as fast as a young cell fills


def bodies(rng):
    q = rng.integers(0, UNITS, CELLS)
    first, new = np.zeros((CELLS, UNITS)), np.zeros((CELLS, UNITS))
    first[np.arange(CELLS), q] = 1
    new[np.arange(CELLS), (q + 1) % UNITS], new[np.arange(CELLS), q] = 1, -.5
    return first, new


def live(seed, kind, arm, seconds=LONG, room=ROOM, given=None):
    """one life; returns the complaint in the last fifth of each half, the mature cells alive at each tenth of the life, and for the deaths (when, when born)"""
    rng = np.random.default_rng(seed)
    first, new = bodies(rng)
    rng = np.random.default_rng(1000 + seed)                                           # the same twitches and needs whatever the arm
    n, half = round(seconds / DT), round(seconds / DT) // 2
    if kind in ("fresh", "blank"):
        n, half = half, 0
    young, act, mark, usual, need, left = np.zeros((UNITS, CELLS)), np.zeros(UNITS), np.zeros(UNITS), np.ones(CELLS), np.ones(CELLS), np.zeros(UNITS, int)
    W, unit, reserve, born, alive = np.zeros((4000, CELLS)), np.zeros(4000, int), np.zeros(4000), np.zeros(4000, int), np.zeros(4000, bool)
    count, deaths, heard, sizes, earned = 0, [], [[], []], [], np.zeros(4000)
    for u, w in given or []:                                                           # cells put in by hand, already mature
        W[count], unit[count], reserve[count], alive[count] = w, u, 1, True
        count += 1
    old = np.zeros((UNITS, CELLS))
    np.add.at(old, unit[:count], W[:count])
    for i in range(n):
        body = new if (kind in ("fresh", "blank") or (kind == "change" and i >= half)) else first
        need += ((1 - need) / 5. * DT + .3 * np.sqrt(2 * DT / 5.) * rng.standard_normal(CELLS))
        x = np.maximum(need - body @ act, 0)
        left[(left <= 0) & (rng.random(UNITS) < DT / EVERY)] = round(LAST / DT)
        twitch = (left > 0).astype(float)
        left -= left > 0
        cord = kind not in ("blank", "idle")
        out = np.minimum(np.maximum(((old + young) @ x if cord else 0) + twitch, 0), MOST)
        act += (out - act) * DT / SLOW
        g = -np.outer(mark, x - usual)
        g -= g.mean(0, keepdims=True)                                                  # what the rule would write now on each contact
        if cord:
            young = np.maximum(young + ETA * DT * g, 0)
            for u in np.flatnonzero(young.sum(1) >= room):
                W[count], unit[count], reserve[count], born[count], alive[count] = young[u], u, 1, i, True
                old[u] += young[u]
                young[u] = 0
                count += 1
            if arm == "pay" and count:
                k = np.flatnonzero(alive[:count])
                pay = (W[k] * g[unit[k]]).sum(1) / W[k].sum(1)
                earned[k] += KAPPA * DT * pay
                reserve[k] = np.minimum(reserve[k] + KAPPA * DT * pay, 1)
                for j in k[reserve[k] <= 0]:
                    alive[j] = False
                    old[unit[j]] -= W[j]
                    deaths.append((i, int(born[j])))
        usual += (x - usual) * DT / USUAL
        mark += (twitch - mark) * DT / MARK
        part = 0 if (half and i < half) else 1
        if (half and half * .8 <= i < half) or i >= n - (n - half) * .2:
            heard[part].append(x.mean())
        if (i + 1) % (n // 10) == 0:
            sizes.append(int(alive[:count].sum()))
    return [float(np.mean(h)) if h else np.nan for h in heard], sizes, deaths, half, (reserve[:count], alive[:count], earned[:count] / (n * DT))


def score(got):
    """got[seed][(kind, arm)] = (complaint [first half, second half], sizes, deaths, half) -> the bets"""
    most = lambda oks: sum(oks) >= len(oks) - 1
    end = lambda s, kind, arm: got[s][kind, arm][0][1]
    from_old = []
    for s in got:
        d, half = got[s]["change", "pay"][2], got[s]["change", "pay"][3]
        late = [b for when, b in d if when >= half]
        from_old.append(bool(late) and np.mean([b < half for b in late]) >= .7)
    grow = lambda s, arm: got[s]["same", arm][1][-1] / max(got[s]["same", arm][1][-3], 1)
    return {1: most([end(s, "change", "none") >= 1.1 * end(s, "fresh", "none") for s in got]), 2: most([end(s, "change", "pay") <= 1.05 * end(s, "fresh", "none") for s in got]),
            3: most(from_old), 4: most([grow(s, "pay") < 1.1 <= grow(s, "none") for s in got]), 5: most([end(s, "same", "pay") <= 1.05 * end(s, "same", "none") for s in got]),
            "kill": most([end(s, "change", "pay") > end(s, "change", "none") for s in got]) or most([end(s, "same", "pay") > 1.1 * end(s, "same", "none") for s in got])}


WORDS = {1: "after the new body, the cord where nobody dies ends worse than a fresh cord (complaint 10 % higher or more)", 2: "with death it ends within 5 % of the fresh cord",
         3: "after the change, 70 % or more of the cells that die were born in the first body", 4: "in a body that does not change, with death the cord stops growing (under 10 % in the last fifth) and without it does not",
         5: "in a body that does not change, death costs nothing (complaint within 5 %)", "kill": "with death the cord ends worse than without after the change, or loses over 10 % in a body that does not change"}

if __name__ == "__main__":
    if sys.argv[1:] == ["fake"]:
        a, b = live(1, "same", "none", 40., room=1e9), live(1, "same", "pay", 40., room=1e9)
        assert a[0] == b[0] and a[1][-1] == 0, "with ROOM out of reach no cell matures and the two arms live the same life"
        for kinds in (("same", "idle"), ("fresh", "blank")):                            # the rule learns in this bench, in either body: the cord quiets the complaints
            cord, blank = (live(2, k, "none", 200.)[0][1] for k in kinds)
            print(f"  {kinds[0]} {cord:.2f} against {kinds[1]} {blank:.2f}")
            assert cord < .9 * blank, (kinds, cord, blank)
        first, new = bodies(np.random.default_rng(3))
        right, wrong = [(u, ROOM * first[:, u] / first[:, u].sum()) for u in range(UNITS) if first[:, u].sum()], [(u, ROOM * (new[:, u] < 0) / (new[:, u] < 0).sum()) for u in range(UNITS) if (new[:, u] < 0).sum()]
        keep = live(3, "same", "pay", 100., room=1e9, given=right)[4]
        lose = live(3, "fresh", "pay", 100., room=1e9, given=wrong)[4]
        assert keep[1].sum() >= len(right) - 1 and not lose[1].any(), (keep, lose)     # cells that hold what the body does live (one may go: a cell that quiets all it hears earns nothing); those the new body contradicts die
        made = {s: {("change", "none"): ([1, 1.2], [], [], 10), ("change", "pay"): ([1, 1.0], [], [(12, 3), (15, 4), (16, 11)], 10), ("fresh", "none"): ([np.nan, 1.], [], [], 0),
                    ("same", "none"): ([1, 1.], [1, 2, 3, 4, 5, 6, 7, 8, 10, 12], [], 10), ("same", "pay"): ([1, 1.02], [1, 2, 3, 4, 5, 6, 6, 6, 6, 6], [], 10)} for s in range(5)}
        assert score(made) == {1: True, 2: True, 3: False, 4: True, 5: True, "kill": False}, score(made)
        sys.exit(print("fake: as expected"))
    t0, got = time.time(), {}
    for s in range(1, SEEDS + 1):
        got[s] = {(kind, arm): live(s, kind, arm)[:4] for kind, arm in (("change", "none"), ("change", "pay"), ("same", "none"), ("same", "pay"), ("fresh", "none"), ("blank", "none"))}
    say = lambda f, fmt=".2f": " · ".join(format(f(s), fmt) for s in got)
    print(f"{SEEDS} seeds of {LONG:.0f} s | complaint at the end (mean of the cells, last fifth), seed by seed")
    print(f"  no cord, new body             {say(lambda s: got[s]['blank', 'none'][0][1])}")
    print(f"  fresh cord, new body          {say(lambda s: got[s]['fresh', 'none'][0][1])}")
    for arm in ("none", "pay"):
        print(f"  {arm:<5} change: first body     {say(lambda s: got[s]['change', arm][0][0])} | then the new body {say(lambda s: got[s]['change', arm][0][1])}")
        print(f"  {arm:<5} same body all along    {say(lambda s: got[s]['same', arm][0][1])}")
        print(f"  {arm:<5} mature cells alive by tenths of the life, seed 1: change {got[1]['change', arm][1]} | same {got[1]['same', arm][1]}")
        print(f"  {arm:<5} mature cells alive at the end: change {say(lambda s: got[s]['change', arm][1][-1], 'd')} | same {say(lambda s: got[s]['same', arm][1][-1], 'd')}")
    d = {s: got[s]["change", "pay"] for s in got}
    print("  pay   deaths in the change life: before the change " + say(lambda s: sum(w < d[s][3] for w, _ in d[s][2]), "d") + " | after " + say(lambda s: sum(w >= d[s][3] for w, _ in d[s][2]), "d")
          + " | of those after, born in the first body " + say(lambda s: sum(w >= d[s][3] and b < d[s][3] for w, b in d[s][2]), "d") + " | deaths in the same-body life " + say(lambda s: len(got[s]["same", "pay"][2]), "d"))
    for k, ok in score(got).items():
        print(f"  {k}. {WORDS[k]}: {('reached' if ok else 'not reached') if k == 'kill' else ('met' if ok else 'fails')}")
    print(f"{time.time() - t0:.0f} s")
