"""Contracts of the blank cord on an artificial loop. No fly data, no simulator: two cells that fire by where a target is, one joint."""
import numpy as np

from experiments.fable.cordon import Cord
from experiments.lazo.world import STEP


def loop(seed, swap=False, sign=(1, 1), minutes=3., other=None, keep=None, drive=False):
    """error e (deg, + = target to the left). Cell 0 fires with the target to the left, cell 1 to the right. Unit 0 turns left unless swapped.
    Asleep unless drive: the cells do not reach the units, which only twitch."""
    rng, cord, e, v = np.random.default_rng(seed), Cord(2, 2, sign, seed), 20., 30.
    for i in range(round(minutes * 60 / STEP)):
        if rng.random() < STEP / 2:
            v = -v
        hz = np.array([max(0., e), max(0., -e)]) * 2
        n = rng.poisson(hz * STEP)
        if keep is not None:
            keep.append(n)
        u = cord.step(n, heard=None if other is None else other[i], drive=drive)
        turn = (u[1] - u[0] if swap else u[0] - u[1]) * 300
        e = float(np.clip(e + (v - turn) * STEP, -90, 90))
    return cord


def test_born_blank_and_still():
    c = Cord(3, 4, (1, 1, 1), 1)
    assert c.step(np.array([5, 0, 2]), learn=False, twitch=False).sum() == 0


def test_each_cell_ends_on_the_unit_that_silences_it():
    w = loop(1).w
    assert w[0, 0] > 5 * w[1, 0] and w[1, 1] > 5 * w[0, 1] and w[0, 0] > .03


def test_another_body_is_not_a_wrong_body():
    w = loop(1, swap=True).w
    assert w[1, 0] > 5 * w[0, 0] and w[0, 1] > 5 * w[1, 1]


def test_an_inhibitory_cell_ends_on_the_opposite_unit():
    w = loop(1, sign=(-1, 1)).w
    assert w[1, 0] > 5 * w[0, 0] and w[1, 1] > w[0, 1]


def test_what_another_life_heard_does_not_teach():
    mine = []
    loop(2, keep=mine)
    yoked = loop(3, other=np.array(mine)).w
    own = loop(3).w
    side = lambda w: abs(w[0, 0] - w[1, 0]) + abs(w[1, 1] - w[0, 1])
    assert side(yoked) < .34 * side(own)


def test_room_is_kept():
    assert loop(4, minutes=6.).w.sum(1).max() <= 2. + 1e-9
