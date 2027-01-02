"""H42: does the complaint grow with how fast the thing slides? In a body that advances at v, a still thing at angle a from the front and distance d slides towards the back at
(v / d) sin(a): nothing at the front, more and more to the side. A sense that only speaks of what leaves the front would then complain with a slope over the whole front half of the
field, in any body that advances. That needs the complaint to grow with the speed of the slide; if it only has a sign, the advance gives it no slope.
This reads the plasticity line's look (L169, look_says: the programme moves a dot across the eye at 30 deg/s and at 90 deg/s; firing by type, side, place and way), read only:
    for each of the 14 places (7 tramos of 15 deg on each side, from 15 to 120 deg) and each cord, the firing while the thing leaves the front, at the two speeds, of
    the eye cells of that eye (LC10a) and of the cell that pools them (TuTuAa, the side that fires most there).
    avance.py FOLDER_OF_THE_LOOK          avance.py fake
"""
import sys
from pathlib import Path

import numpy as np

STEP, MORE, SAME, EYE, POOL = .02, 1.2, .1, "LC10a", "TuTuAa"
RIGHT, LEFT = list(range(7)), list(range(9, 16))                    # the look's bins: 0 is 120 to 105 deg to the right, 6 is 30 to 15; 9 is 15 to 30 to the left, 15 is 105 to 120


def rates(z):
    """firing per second and per cell [arm, way, place, kind]; way 0 = it leaves the front"""
    return z["fired"] / np.maximum(z["count"][..., None], 1) / STEP / np.maximum(z["size"], 1)


def read(z):
    """per place (right far to near, then left near to far): the eye and the pooling cell while the thing leaves, slow and fast"""
    r, name = rates(z), z["name"].astype(str)
    at = lambda kind, side: int(np.flatnonzero(name == f"{kind}|{side}")[0])
    rows = []
    for side, places in (("right", RIGHT), ("left", LEFT)):
        for q in places:
            pool = max(("left", "right"), key=lambda s: r[0, 0, q, at(POOL, s)])
            rows.append((side, q, pool, r[0, 0, q, at(EYE, side)], r[1, 0, q, at(EYE, side)], r[0, 0, q, at(POOL, pool)], r[1, 0, q, at(POOL, pool)]))
    return rows


def score(looks):
    """looks: {cord: rows} -> the bets (2 cords of 3)"""
    two = lambda oks: sum(oks) >= 2
    n = lambda f: [sum(bool(f(*row[3:])) for row in rows) for rows in looks.values()]
    eye, pool = n(lambda es, ef, ps, pf: ef >= MORE * es), n(lambda es, ef, ps, pf: pf >= MORE * ps)
    squeeze, flat = n(lambda es, ef, ps, pf: pf / max(ps, 1e-9) < ef / max(es, 1e-9)), n(lambda es, ef, ps, pf: abs(pf / max(ps, 1e-9) - 1) <= SAME)
    return {1: two([x >= 12 for x in eye]), 2: two([x >= 10 for x in pool]), 3: two([x >= 10 for x in squeeze]), "kill": two([x >= 10 for x in flat])}, dict(eye=eye, pool=pool, squeeze=squeeze, flat=flat)


WORDS = {1: "the eye grows with speed: 20 % more or over at 90 deg/s in 12 or more of the 14 places", 2: "the pooling cell grows too: 20 % more or over in 10 or more of 14",
         3: "the pooling cell squeezes: its fast/slow ratio is under the eye's in 10 or more of 14", "kill": "the pooling cell stays within 10 % between the two speeds in 10 or more of 14"}

if __name__ == "__main__":
    if sys.argv[1:] == ["fake"]:
        name = np.array([f"{k}|{s}" for k in (EYE, POOL, "other") for s in ("left", "right")])
        def made(eye_gain, pool_gain):
            fired, count = np.zeros((3, 2, 16, 6)), np.full((3, 2, 16), 50.)
            for q in RIGHT + LEFT:
                side = 1 if q in RIGHT else 0                                           # the column of that side's cell
                fired[0, 0, q, side], fired[1, 0, q, side] = 5 * 50 * STEP * 3, 5 * eye_gain * 50 * STEP * 3          # the eye: 3 cells at 5 per second, slow
                fired[0, 0, q, 2 + side], fired[1, 0, q, 2 + side] = 100 * 50 * STEP, 100 * pool_gain * 50 * STEP
            return dict(fired=fired, count=count, size=np.array([3, 3, 1, 1, 1, 1]), name=name)
        rows = read(made(2., 1.05))
        assert len(rows) == 14 and all(np.allclose(row[3:], [5, 10, 100, 105]) and row[0] == row[2] for row in rows), rows[:2]
        assert score({c: read(made(2., 1.05)) for c in range(3)})[0] == {1: True, 2: False, 3: True, "kill": True}
        assert score({c: read(made(2., 2.5)) for c in range(3)})[0] == {1: True, 2: True, 3: False, "kill": False}
        assert score({c: read(made(1., 1.)) for c in range(3)})[0] == {1: False, 2: False, 3: False, "kill": True}
        sys.exit(print("fake: as expected"))
    looks = {}
    for f in sorted(Path(sys.argv[1]).glob("*.npz")):
        with np.load(f) as z:
            looks[f.stem] = read(z)
    for cord, rows in looks.items():
        print(f"cord {cord}: place (deg from the front), eye slow -> fast, pooling cell slow -> fast (per second and cell), ratios")
        for side, q, pool, es, ef, ps, pf in rows:
            lo = 120 - 15 * q if side == "right" else 15 * (q - 8)
            print(f"  {side:<5} {lo - 15 if side == 'right' else lo:>3} to {lo if side == 'right' else lo + 15:>3} | {es:5.1f} -> {ef:5.1f} | {ps:5.0f} -> {pf:5.0f} ({pool}) | x{ef / max(es, 1e-9):.2f} and x{pf / max(ps, 1e-9):.2f}")
    got, n = score(looks)
    print("places of 14, cord by cord: " + " | ".join(f"{k} {' · '.join(map(str, v))}" for k, v in n.items()))
    for k, ok in got.items():
        print(f"  {k}. {WORDS[k]}, in 2 cords of 3: {('reached' if ok else 'not reached') if k == 'kill' else ('met' if ok else 'fails')}")
