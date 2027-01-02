"""H45: a cell should try only while its sense speaks. Bench in a made-up world: no robot, no map, two cells.
A thing sits at an angle from the front (deg, + = right, on a circle). The body's pull makes it drift (deg/s); the right cell turns the body to the right and the left one to the
left. Each cell hears the thing only on its own side of the eye and fires over a threshold GAP mV above rest. The teacher is a complaint that speaks when the thing leaves the front
(what the plasticity line's TuTuAa says), and the rule is that line's rule for a cell's own number (its l161.py): the number fluctuates by itself and keeps the fluctuation that less
complaint follows. Four arms, by what is multiplied by how much the cell hears (0 to 1):
    current   nothing: the number and its fluctuation are a current of the cell's own, as in the robot
    gain      both: the number and its fluctuation scale what the cell hears
    trial     only the fluctuation (the number stays a current)
    kept      only the number (the fluctuation stays a current)
A life is three stages of STAGE s: the pull, the opposite pull, the first again; the thing is put 40 deg to a side every 8 s, sides in turn. After each stage, nothing learning
and nothing fluctuating: 8 s from each side with no pull, with the first pull and with its opposite.
    oye.py         the bench          oye.py rate    only the arm `current`, only stage 1: the number it writes for a few rates (to set ETA before anything else is looked at)
    oye.py fake    the world and the report, on numbers put by hand
    oye.py short   only `gain`, only stage 1: the number it has written after a few lengths of the stage (to choose a length that leaves it mid-way)
    oye.py short T   `gain` and `current` with a first stage of T s and then the whole opposite stage: is a number that is not at the top kept?
"""
import sys

import numpy as np

DT, STAGE, SEEDS, EVERY, START, LOOK = .02, 400., 5, 8., 40., 8.
PULL, FIELD, FULL, NEAR = 120., 120., 15., 20.        # deg/s; deg the eye sees to each side; deg at which a cell hears the thing in full; deg that count as the front
GAP, DRIVE, TURN, LAG = 7., 10., 20., .05             # mV from rest to threshold; mV the sense gives in full; deg/s of turn per mV over the threshold; s the wheels take
SIZE, HOLD, TRACE, USUAL, TOP = 6., .2, .3, 1., 10.   # the robot's rule: mV and s of the fluctuation; s of the trace; s of the usual complaint; mV the number stays within
ETA = 15.                                             # the lowest of the five rates of `oye.py rate` (arm `current` alone, stage 1): all five write what the robot wrote
ARMS = dict(current=(0, 0), gain=(1, 1), trial=(1, 0), kept=(0, 1))     # (the fluctuation is multiplied by what the cell hears, the number is)
THIRD, HALF, HELD, MOST, NEARBY = 1 / 3, .5, .8, 4, 1.5


def wrap(a):
    return (a + 180.) % 360. - 180.


def hears(a):
    """angle(s) -> how much the left and the right cell hear, 0 to 1"""
    a = np.asarray(a, float)
    seen = np.abs(a) < FIELD
    return np.stack([np.clip(-a / FULL, 0, 1) * seen, np.clip(a / FULL, 0, 1) * seen], -1)


def fires(s, number, noise, arm):
    """mV over the threshold of each cell. arm (runs, 2): whether the fluctuation and the number are multiplied by what the cell hears"""
    return np.maximum(0, DRIVE * s + np.where(arm[:, 1:], number * s, number) + np.where(arm[:, :1], noise * s, noise) - GAP)


def looks(number, arm, first):
    """nothing learning: from each side, with no pull, the first pull and its opposite -> share of the last half of the look with the thing at the front, (runs, 3 pulls, 2 sides)"""
    n = len(number)
    out = np.zeros((n, 3, 2))
    for j, pull in enumerate((0., 1., -1.)):
        for k, side in enumerate((-1., 1.)):
            a, turn, near = np.full(n, side * START), np.zeros(n), np.zeros(n)
            steps = int(LOOK / DT)
            for i in range(steps):
                o = fires(hears(a), number, 0., arm)
                turn += (TURN * (o[:, 1] - o[:, 0]) - turn) * DT / LAG
                a = wrap(a + (pull * first - turn) * DT)
                if i >= steps // 2:
                    near += np.abs(a) < NEAR
            out[:, j, k] = near / (steps - steps // 2)
    return out


def live(arms, seeds, eta=ETA, stages=3, lengths=None):
    """-> numbers after each stage (runs, stages + 1, 2), share of each stage's second half at the front (runs, stages), looks (runs, stages + 1, 3, 2), share of time a cell fires with
    the thing out of its side (runs, stages)"""
    arm = np.array([ARMS[x] for x in arms for _ in range(seeds)], bool)
    n = len(arm)
    rng = np.random.default_rng(45)
    first = np.tile(np.where(np.arange(seeds) % 2 == 0, PULL, -PULL), len(arms))          # the first pull, by seed: half the lives start pulled each way
    number, noise, e, usual, turn, a = np.zeros((n, 2)), np.zeros((n, 2)), np.zeros((n, 2)), np.zeros(n), np.zeros(n), np.zeros(n)
    numbers, front, seen, idle = [number.copy()], [], [looks(number, arm, first)], []
    k, every = DT / HOLD, int(EVERY / DT)
    for stage in range(stages):
        steps = int((lengths[stage] if lengths else STAGE) / DT)
        pull = first * (-1 if stage % 2 else 1)
        near, stray = np.zeros(n), np.zeros(n)
        for i in range(steps):
            if i % every == 0:
                a = np.full(n, START * (1 if (i // every) % 2 else -1))
            s = hears(a)
            noise += -noise * k + SIZE * np.sqrt(2 * k) * rng.normal(size=(n, 2))
            o = fires(s, number, noise, arm)
            turn += (TURN * (o[:, 1] - o[:, 0]) - turn) * DT / LAG
            speed = pull - turn
            a = wrap(a + speed * DT)
            c = np.clip(np.maximum(0, np.sign(a) * speed) / PULL, 0, 2) * (np.abs(a) < FIELD)      # the complaint: the thing leaves the front, in sight
            better = -(c - usual)
            usual += (c - usual) * DT / USUAL
            e += (np.where(arm[:, :1], noise * s, noise) / SIZE * .1 - e) * DT / TRACE
            number = np.clip(number + eta * DT * e * better[:, None], -TOP, TOP)
            if i >= steps // 2:
                near += np.abs(a) < NEAR
                stray += ((o > 0) & (s == 0)).any(1)
        numbers.append(number.copy()), front.append(near / (steps - steps // 2)), seen.append(looks(number, arm, first)), idle.append(stray / (steps - steps // 2))
    return np.array(numbers).transpose(1, 0, 2), np.array(front).T, np.array(seen).transpose(1, 0, 2, 3), np.array(idle).T, first


def score(arms, seeds, numbers, front, seen, first):
    """-> per arm: the share of the first stage's number that the second stage took away, per seed; whether it holds both pulls after the second stage; the report"""
    out = {}
    for j, x in enumerate(arms):
        r = slice(j * seeds, (j + 1) * seeds)
        side = (first[r] > 0).astype(int)                                       # the cell that helps against the first pull: right if the thing drifts right
        rose = numbers[r, 1, :][np.arange(seeds), side]
        left = numbers[r, 2, :][np.arange(seeds), side]
        lost = np.where(rose > .5, 1 - left / np.maximum(rose, 1e-9), np.nan)
        both = (seen[r, 2, 1:] >= HELD).all((1, 2))                            # after the second stage: the first pull and its opposite, from both sides
        last = (seen[r, 2, 2] >= HELD).all(1)                                   # only the pull just lived
        out[x] = dict(rose=rose, left=left, lost=lost, both=both, last=last, front=front[r], end=numbers[r, 3], again=seen[r, 3, 1:].min((1, 2)), still=seen[r, 3, 0].min(1))
    return out


def tell(out, idle, arms, seeds):
    f = lambda v, d=1: " · ".join("--" if np.isnan(q) else f"{q:+.{d}f}" if d == 1 else f"{q:.2f}" for q in v)
    for j, x in enumerate(arms):
        q = out[x]
        print(f"{x:<8} the cell that helps against the first pull, mV after stage 1: {f(q['rose'])} | after stage 2 (the opposite pull): {f(q['left'])} | share lost: {f(q['lost'], 2)}")
        print(f"         at the front in the second half of each stage (five lives): " + " / ".join(f(q["front"][:, i], 2) for i in range(q["front"].shape[1])))
        print(f"         after stage 2 holds both pulls: {q['both'].astype(int)} | only the one just lived: {(q['last'] & ~q['both']).astype(int)}"
              f" | after stage 3, worst look under a pull: {f(q['again'], 2)} | with no pull: {f(q['still'], 2)}")
        print(f"         a cell fires with the thing out of its side, share of the second half of each stage: " + " / ".join(f(idle[j * seeds:(j + 1) * seeds, i], 2) for i in range(idle.shape[1])))


def bets(out):
    n = lambda v: int(np.nansum(v))
    g, c, t, k = (out[x] for x in ("gain", "current", "trial", "kept"))
    return {1: n(g["front"].min(1) >= HALF) >= MOST,
            2: n(g["lost"] < THIRD) >= MOST and n(c["lost"] >= HALF) >= MOST,
            3: n(g["both"]) >= MOST and n(c["both"]) <= 1,
            4: n(t["lost"] < THIRD) >= MOST and n(k["lost"] >= HALF) >= MOST,
            5: n(g["still"] >= HELD) >= MOST,
            "kill": n(g["lost"] >= HALF) >= 3}


WORDS = {1: "`gain` learns each pull: at the front half or more of the second half of each of the three stages, in 4 lives of 5",
         2: "the opposite pull takes away under a third of the first stage's number with `gain` (4 of 5) and half or more with `current` (4 of 5)",
         3: "after living the two pulls, `gain` holds both in 4 of 5 and `current` in 1 or none",
         4: "it is the try: `trial` keeps the number as `gain` does (under a third lost, 4 of 5) and `kept` loses it as `current` does (half or more, 4 of 5)",
         5: "after the three stages `gain` looks still with no pull (at the front 0.8 or more of the look, both sides) in 4 of 5",
         "kill": "with `gain` the opposite pull takes away half or more of the first stage's number in 3 lives of 5 or more"}

if __name__ == "__main__":
    a = sys.argv[1:]
    arms = list(ARMS)
    if a == ["fake"]:
        assert np.allclose(hears([30., -7.5, 130., 0.]), [[0, 1], [.5, 0], [0, 0], [0, 0]]) and np.isclose(wrap(190.), -170.)
        both = np.array([[0, 0], [1, 1]], bool)
        first = np.array([PULL, PULL])
        born = looks(np.zeros((2, 2)), both, first)
        assert (born[:, 0] >= HELD).all() and (born[:, 1:] < .2).all(), born                    # newborn: still with no pull, holds neither pull
        one = looks(np.array([[0, 6.], [0, 6.]]), both, first)
        assert (one[:, 1] >= HELD).all() and (one[:, 2] < .2).all(), one                        # a number in the right cell holds the pull that drifts the thing right, not the other
        two = looks(np.array([[6., 6.], [6., 6.]]), both, first)
        assert (two[:, 1:] >= HELD).all() and (two[:, 0] >= HELD).all(), two                    # a number in both holds both pulls, in either arm, and looks still
        numbers = np.zeros((4, 4, 2))
        numbers[:, 1, 1], numbers[:2, 2, 1], numbers[2:, 2, 1] = 6., 5., 2.
        seen = np.zeros((4, 4, 3, 2))
        seen[:2, 2, 1:], seen[2:, 2, 2] = 1., 1.
        got = score(["gain", "current"], 2, numbers, np.ones((4, 3)), seen, np.full(4, PULL))
        assert np.allclose(got["gain"]["lost"], 1 / 6) and np.allclose(got["current"]["lost"], 2 / 3) and got["gain"]["both"].all() and not got["current"]["both"].any() and got["current"]["last"].all()
        sys.exit(print("fake: as expected"))
    if a[:1] == ["rate"]:
        for eta in (15., 30., 60., 120., 240.):
            numbers, front, *_ = live(["current"], SEEDS, eta, stages=1)
            side = (np.arange(SEEDS) % 2 == 0).astype(int)
            print(f"rate {eta:>5.0f}: `current`, stage 1, the cell that helps ends at {' · '.join(f'{q:+.1f}' for q in numbers[np.arange(SEEDS), 1, side])} mV"
                  f" | at the front in the second half {' · '.join(f'{q:.2f}' for q in front[:, 0])}")
        sys.exit()
    if a[:1] == ["short"]:
        side = (np.arange(SEEDS) % 2 == 0).astype(int)
        if len(a) == 1:
            for length in (4., 8., 16., 32., 64.):
                numbers, *_ = live(["gain"], SEEDS, stages=1, lengths=[length])
                print(f"first stage of {length:>3.0f} s: `gain`, the cell that helps has {' · '.join(f'{q:+.1f}' for q in numbers[np.arange(SEEDS), 1, side])} mV")
            sys.exit()
        for x in ("gain", "current"):
            numbers, front, seen, *_ = live([x], SEEDS, stages=2, lengths=[float(a[1]), STAGE])
            was, now = numbers[np.arange(SEEDS), 1, side], numbers[np.arange(SEEDS), 2, side]
            print(f"{x:<8} first stage of {float(a[1]):.0f} s, the cell that helps: {' · '.join(f'{q:+.1f}' for q in was)} mV | after the whole opposite stage: {' · '.join(f'{q:+.1f}' for q in now)}"
                  f" | moved {' · '.join(f'{q:+.1f}' for q in now - was)} | within {NEARBY} mV in {int((np.abs(now - was) <= NEARBY).sum())} of {SEEDS}"
                  f" | holds the first pull after it (both sides): {(seen[:, 2, 1] >= HELD).all(1).astype(int)} | the opposite: {(seen[:, 2, 2] >= HELD).all(1).astype(int)}")
        sys.exit()
    numbers, front, seen, idle, first = live(arms, SEEDS)
    out = score(arms, SEEDS, numbers, front, seen, first)
    tell(out, idle, arms, SEEDS)
    for k, ok in bets(out).items():
        print(f"  {k}. {WORDS[k]}: {('reached' if ok else 'not reached') if k == 'kill' else ('met' if ok else 'fails')}")
