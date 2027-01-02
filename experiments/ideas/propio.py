"""H39, a bench with no fly in it: what can a cell know of what it caused? Two cells, left and right, each hears its half of an eye and turns the gaze to its side.
Each has a number of its own (mV) added to its drive, and a fluctuation of its own (a new draw every 0.2 s, as in the plasticity line's L161). One reward for both: how much
the eye sees of a dot that wanders (most at the front). Three rules for the number, all of the form  number += rate x trace(what the cell calls its own) x (seen - usual):
    own        its own is the fluctuation itself, read directly (L161; a cell cannot read it)
    fired      its own is what it fired minus what it usually fires (L166 of the plasticity line)
    residual   its own is what it fired minus what its input asked for; what the input asks is a line the cell fits as it lives (what its dendrite predicts of its soma)
Three bodies: useful (the gaze answers at once), late (it answers 0.3 s late), none (the gaze does not answer: the cell causes nothing).
    propio.py            the bench, 5 seeds of 600 s, a few seconds          propio.py fake
    propio.py room       the second and last bench: a higher threshold and a stronger eye (THRESH 8, A 14), so that the number has room to help before the cell fires with no dot
                         on its side, and the angle wraps at 180 deg, so that a gaze that lost the dot comes round to it
Everything here is made up to see the logic of the rules; it says nothing of the fly.
"""
import sys
import time

import numpy as np

DT, LONG, SEEDS = .01, 600., 5
RULES, BODIES = ("own", "fired", "residual"), ("useful", "late", "none")
A, THRESH, SIZE, HOLD, TURN, LATE = 10., 4., 3., .2, 8., .3          # drive per unit seen, mV; threshold; fluctuation sd, mV, and how long it holds; deg/s per unit fired; the late body's delay
RATE, TRACE, USUAL, CAP, FIT, BASE = .2, .3, 3., 10., 5., .2         # the rule's rate; its trace, s; the time of "usual", s; the limit, mV; the rates of the cell's fit of its own input (slope, floor)
MOVED, QUIET = 2., 1.5                                               # mV: a number moved; a number stayed
WRAP = False


def live(seed, seconds=LONG, rate=RATE, fluct=SIZE):
    """every rule on every body at once; returns the numbers at the end [rule, body, cell], the share of the last third with the dot within 20 deg,
    and the share of what each cell fired (its variance, last third) that its fit of its input leaves unexplained"""
    rng = np.random.default_rng(seed)
    shape = (len(RULES), len(BODIES))
    rule, body = np.indices(shape)
    k = np.where(body == 2, 0., TURN)
    lag, n = round(LATE / DT), round(seconds / DT)
    dot, vel, gaze = np.zeros(shape), np.zeros(shape), np.zeros(shape)
    lift, xi, trace = np.zeros((*shape, 2)), np.zeros((*shape, 2)), np.zeros((*shape, 2))
    usual_fire, fit, base, usual_seen = np.zeros((*shape, 2)), np.zeros((*shape, 2)), np.zeros((*shape, 2)), np.full(shape, .5)
    past, near, count = np.zeros((lag + 1, *shape)), np.zeros(shape), 0
    s0, s1, s2 = np.zeros((*shape, 2)), np.zeros((*shape, 2)), np.zeros((*shape, 2))
    for i in range(n):
        if i % round(HOLD / DT) == 0:
            xi = fluct * np.repeat(rng.standard_normal((1, len(BODIES), 2)), len(RULES), 0)      # the same draws for the three rules
        vel += -vel * DT + 40. * np.sqrt(2 * DT) * rng.standard_normal((1, len(BODIES)))         # the dot's speed wanders (sd 40 deg/s) and it is held loosely near the front
        dot += (vel - dot / 5.) * DT
        e = (dot - gaze + 180) % 360 - 180 if WRAP else dot - gaze
        seen = np.exp(-e ** 2 / (2 * 30. ** 2))
        hears = seen[..., None] * np.stack([1 / (1 + np.exp(e / 8.)), 1 / (1 + np.exp(-e / 8.))], -1)      # the left cell hears the dot at the left
        asked = A * hears - THRESH + lift
        fired = np.maximum(asked + xi, 0)
        past[i % (lag + 1)] = fired[..., 1] - fired[..., 0]
        push = np.where(body == 1, past[(i + 1) % (lag + 1)], past[i % (lag + 1)])
        gaze += k * push * DT
        guess = np.maximum(fit * hears + base, 0)                                                  # what the cell expects to fire from what it hears
        err = fired - guess
        fit += FIT * err * hears * DT
        base += BASE * err * DT
        usual_fire += (fired - usual_fire) * DT / 1.
        mine = np.where(rule[..., None] == 0, xi, np.where(rule[..., None] == 1, fired - usual_fire, err))
        trace += (mine - trace) * DT / TRACE
        lift = np.clip(lift + rate * trace * (seen - usual_seen)[..., None] * DT, -CAP, CAP)
        usual_seen += (seen - usual_seen) * DT / USUAL
        if i >= 2 * n // 3:
            near += np.abs(e) < 20
            count += 1
            s0, s1, s2 = s0 + err ** 2, s1 + fired, s2 + fired ** 2
    return lift, near / max(count, 1), s0 / np.maximum(s2 - s1 ** 2 / max(count, 1), 1e-9)


def score(lifts):
    """lifts [seed, rule, body, cell] -> the bets"""
    m = lifts.mean(-1)                                                                # the two cells together
    most = lambda ok: ok.sum(0) >= len(lifts) - 1
    moved, quiet = most(np.abs(m) >= MOVED), most(np.abs(m) < QUIET)
    up = most((lifts >= MOVED).all(-1))
    mean = m.mean(0)
    return {1: bool(moved[1, 2] and quiet[0, 2] and quiet[2, 2]), 2: bool(up[0, 0] and up[2, 0]), 3: bool(abs(mean[2, 0] - mean[0, 0]) < QUIET and abs(mean[2, 1] - mean[0, 1]) < QUIET),
            4: bool(quiet[0, 1] and quiet[2, 1]), "kill": bool(quiet[1, 2] or moved[2, 2])}


WORDS = {1: "where the cell causes nothing, fired moves the number and own and residual leave it", 2: "in the useful body own and residual raise both cells", 3: "residual ends near own, in the useful body and in the late one",
         4: "in the late body own and residual leave the number", "kill": "fired leaves the number where nothing is caused, or residual moves it there"}

if __name__ == "__main__":
    if sys.argv[1:] == ["fake"]:
        lift, near, _ = live(1, 20., rate=0.)
        assert not lift.any() and (np.diff(near, axis=0) == 0).all(), "with no rate nothing is written and the three rules live the same life"
        lift, near, left = live(1, 120., rate=0., fluct=0.)
        assert near[0, 0] > near[0, 2] + .2, near                                   # the useful body keeps the dot nearer than the body that does not answer
        assert (left < .25).all(), left                                             # with no fluctuation the cell's fit explains most of what it fires, already after two minutes
        assert (live(1, 120., rate=0.)[2] > left).all()                             # and with the fluctuation on, less
        made = np.zeros((5, 3, 3, 2))
        made[:, 1, 2], made[:, 0, 0], made[:, 2, 0] = 5, (3, 4), (3.5, 3)
        assert score(made) == {1: True, 2: True, 3: True, 4: True, "kill": False}, score(made)
        made[:, 2, 2], made[:2, 0, 0] = -4, 0
        assert score(made) == {1: False, 2: False, 3: True, 4: True, "kill": True}, score(made)
        sys.exit(print("fake: as expected"))
    if sys.argv[1:] == ["room"]:
        THRESH, A, WRAP = 8., 14., True
    t0 = time.time()
    got = [live(s) for s in range(1, SEEDS + 1)]
    lifts, near, left = (np.array([g[j] for g in got]) for j in range(3))
    print(f"{SEEDS} seeds of {LONG:.0f} s | the number at the end, mV (left/right), seed by seed; then the share of the last third with the dot within 20 deg (mean of the seeds)")
    for r, rule in enumerate(RULES):
        for b, body in enumerate(BODIES):
            print(f"  {rule:<9} {body:<7} " + " · ".join(f"{x[r, b, 0]:+.1f}/{x[r, b, 1]:+.1f}" for x in lifts) + f" | {near[:, r, b].mean():.2f} | left unexplained by the cell's fit {left[:, r, b].mean():.2f}")
    m = lifts.mean((0, -1))
    print("  mean of the seeds and the two cells, mV: " + " | ".join(f"{rule} " + " ".join(f"{body} {m[r, b]:+.1f}" for b, body in enumerate(BODIES)) for r, rule in enumerate(RULES)))
    for k, ok in score(lifts).items():
        print(f"  {k}. {WORDS[k]}: {('reached' if ok else 'not reached') if k == 'kill' else ('met' if ok else 'fails')}")
    print(f"{time.time() - t0:.0f} s")
