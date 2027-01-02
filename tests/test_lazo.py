"""Small numerical contracts for the closed loop. Artificial circuits, no fly data."""
import numpy as np
import pytest
from scipy import sparse

from experiments.lazo import learn
from experiments.lazo.brain import Spikes
from experiments.lazo.world import AZ, EL, STEP, Motion, wrap


def net(edges, n=8, seed=1):
    w = np.zeros((n, n), "f4")
    for a, b, c in edges:
        w[a, b] = c
    return Spikes(sparse.csr_matrix(w), seed)


def test_silent_without_input():
    assert net([(0, 1, 100)]).run(500).sum() == 0


def test_chain_and_sign():
    drive = dict(cells=[0], hz=[100])
    up = net([(0, 1, 200)]).run(1000, **drive)
    down = net([(0, 1, -200)]).run(1000, **drive)
    assert 60 < up[0] < 140 and up[1] > 0
    assert down[1] == 0


def test_inhibition_stops_a_driven_cell():
    free = net([(0, 2, 60)]).run(1000, [0, 1], [150, 150])[2]
    held = net([(0, 2, 60), (1, 2, -200)]).run(1000, [0, 1], [150, 150])[2]
    assert free > 0 and held < free / 2


def test_same_seed_same_life_and_twins_are_apart():
    a, b = (net([(0, 1, 100)], seed=7).run(400, [0], [100]) for _ in range(2))
    np.testing.assert_array_equal(a, b)
    one = net([(0, 1, 100)])
    two = one.twin(2)
    one.run(400, [0], [100])
    assert two.run(400).sum() == 0


def test_own_activity_has_the_rate_asked_for():
    n = 2000
    s = Spikes(sparse.csr_matrix((n, n), dtype="f4"), 3)
    assert s.run(5000, own=2.).mean() / 5 == pytest.approx(2., rel=.08)


def test_motion_front_to_back_only():
    """a dark dot moving away from the midline drives its own eye, coming back drives neither"""
    az = np.array([30., 60., -30., -60.])
    left = az > 0
    grid = np.meshgrid(AZ, EL)

    def seen(path):
        eye, out = Motion(az, np.zeros(4), left), []
        for b in path:
            out.append(eye(1. - .9 * (np.hypot(grid[0] - b, grid[1]) < 14)))
        return np.array(out)
    away, back = seen(np.arange(10, 80, 1.5)), seen(np.arange(80, 10, -1.5))
    assert away[:, left].max() > .5 and away[:, ~left].max() < .05
    assert back[:, left].max() < .25 * away[:, left].max()


def test_only_an_object_counts_as_seen():
    az = np.array([30., 60., -30., -60.])
    eye, grid = Motion(az, np.zeros(4), az > 0), np.meshgrid(AZ, EL)
    floor = np.where(grid[1] < 0, .75, .85)
    eye(floor)
    assert eye.seen == 0
    eye(floor * (1 - .9 * (np.hypot(grid[0] - 30, grid[1]) < 14)))
    assert eye.seen > .02


def plastic(eta=50., **k):
    b = net([(0, 6, 40), (1, 6, -40), (2, 7, 40), (3, 4, 40)])
    p = learn.Plastic(b, dict(left=[(np.array([6]), 1)], right=[(np.array([7]), 1)]), np.array([0]), eta, 1, **k)
    return b, p


def counts(**k):
    n = np.zeros(8, "i4")
    for c, v in k.items():
        n[int(c[1:])] = v
    return n


def test_plasticity_keeps_signs_limits_and_the_rest_of_the_brain():
    b, p = plastic(eta=1e5)
    before = b.w.copy()
    rng = np.random.default_rng(0)
    for _ in range(400):
        p.own()
        p.step(rng.poisson(1., 8).astype("i4"), consequence=rng.normal())
    inside = np.isin(b.dst, [6, 7])
    np.testing.assert_array_equal(b.w[~inside], before[~inside])
    np.testing.assert_array_equal(np.sign(b.w[inside]), np.sign(before[inside]))
    ratio = b.w[inside] / before[inside]
    assert ratio.min() >= 1 / learn.K - 1e-6 and ratio.max() <= learn.K + 1e-6 and np.ptp(ratio) > 0


def test_attempt_followed_by_more_than_usual_is_favoured():
    for after, grows in ((2., True), (0., False)):
        b, p = plastic()
        for _ in range(600):
            p.step(counts(c2=1), consequence=1.)        # what it usually gets
        m = p.m.copy()
        for _ in range(5):
            p.noise = np.array([-6., 6.])               # an attempt to turn right: cell 7 up, cell 6 down
            p.step(counts(c2=1), consequence=after)
        d = (p.m - m)[(p.pre == 2)][0]
        assert (d > 0) == grows and d != 0


def test_attempts_are_see_saw():
    b, p = plastic()
    z = np.array([p.own().copy() for _ in range(20000)])
    np.testing.assert_allclose(z[:, 0], -z[:, 1])
    assert z[:, 0].std() == pytest.approx(learn.SIZE, rel=.15)


def test_attempts_shrink_when_it_goes_well_only_if_calm():
    for calm in (True, False):
        b, p = plastic(calm=calm)
        for _ in range(3000):
            p.step(counts(), consequence=1.)
        well = p.size()
        for _ in range(3000):
            p.step(counts(), consequence=0.)
        assert (well < .3 * p.size()) == calm


def test_frozen_changes_nothing():
    b, p = plastic(learn=False)
    before = b.w.copy()
    for _ in range(50):
        p.step(counts(c0=2, c6=2))
    np.testing.assert_array_equal(b.w, before)


def test_wrap():
    np.testing.assert_allclose(wrap([190, -190, 10]), [-170, 170, 10])


def test_shuffle_keeps_degrees_signs_and_the_rest():
    from experiments.lazo.l18 import shuffled
    rng = np.random.default_rng(0)
    m = sparse.random(200, 40, .3, "csr", random_state=1)
    ptr, dst = m.indptr, m.indices.astype("i4")
    pre = np.repeat(np.arange(200), np.diff(ptr))
    w = (rng.integers(1, 9, len(dst)) * np.where(pre % 3 == 0, -1, 1)).astype("f4")
    slot = np.flatnonzero(dst < 10)
    new = shuffled(dst, w, pre[slot], slot, 5)
    rest = np.setdiff1d(np.arange(len(dst)), slot)
    assert (new[rest] == dst[rest]).all() and (new[slot] != dst[slot]).mean() > .5
    for s in (1, -1):
        assert (np.bincount(new[w * s > 0], minlength=40) == np.bincount(dst[w * s > 0], minlength=40)).all()
    assert len(set(zip(pre.tolist(), new.tolist()))) == len(dst)


def small(kind, **k):
    ref = net([(0, 1, 1.), (2, 1, 1.)])
    return kind(ref.twin(1), dict(left=[(np.array([1]), 1)], right=[(np.array([3]), 1)]), np.array([0]), 300., 1, **k)


def test_the_rule_can_listen_to_cells_and_not_to_the_program():
    from experiments.lazo.l29 import UNIT, Inner
    a, b, deaf = (small(Inner).listen(np.array(c)) for c in ([4], [4], [5]))
    n = np.zeros(8, "i4")
    n[4] = 1                                                                   # one spike per step: 1 / STEP Hz
    for _ in range(200):
        a.step(n, 0.), b.step(n, 99.), deaf.step(n, 99.)
    assert a.slip == b.slip == pytest.approx(UNIT / STEP, rel=.01)
    assert deaf.slip == 0


def test_seeing_it_counts_for_and_losing_it_counts_twice_against():
    from experiments.lazo.l35 import UNIT, Judge
    from experiments.lazo.teach import WEIGHT
    see, lose, deaf = (small(Judge).listen(np.array([4]), np.array([5])) for _ in range(3))
    a, b = np.zeros(8, "i4"), np.zeros(8, "i4")
    a[4], b[5] = 1, 1
    for _ in range(200):
        see.step(a), lose.step(b), deaf.step(np.zeros(8, "i4"), 99.)
    assert see.slip == pytest.approx(UNIT / STEP, rel=.01) and lose.slip == pytest.approx(-WEIGHT * UNIT / STEP, rel=.01)
    assert deaf.slip == 0                                                      # nothing from the program gets in


def test_an_attempt_fires_one_side_of_the_central_complex_and_none_when_there_is_no_attempt():
    from types import SimpleNamespace
    from experiments.lazo.l37 import Burst
    p = object.__new__(Burst)
    p.b, p.z, p.turn, p.rng, p.size = SimpleNamespace(next=None), 0., np.array([1., -1.]), np.random.default_rng(3), lambda: 6.
    seen = []
    for _ in range(300):
        p.own()
        seen.append((*p.b.next, p.noise[0]))
    left, right, told = np.array(seen).T
    assert (np.minimum(left, right) == 0).all() and left.max() > 10 and right.max() > 10
    assert (told[right > 0] > 0).all() and (told[left > 0] < 0).all()          # the right cells make the turn to the left
    p.size = lambda: 0.
    p.own()
    assert p.b.next == (0., 0.) and not p.noise.any()


def test_own_synapses_are_a_copy(tmp_path):
    from experiments.lazo.learn import own
    w = np.arange(10, dtype="f4")
    a, b = own(w, tmp_path / "s.f4"), own(w, tmp_path / "s.f4")
    a[3] = 99
    assert w[3] == 3 and b[3] == 3 and a[3] == 99
    assert np.array_equal(own(w, tmp_path / "s.f4"), w)                  # what one brain writes never reaches the file
    other = own(w + 1, tmp_path / "s.f4")                               # synapses that are not the ones in the file
    assert np.array_equal(other, w + 1)


def braked(monkeypatch, eta):
    """cells 0 (seen ahead) and 1 (seen to one side) excite the brake, cell 3; 0 also excites 2, which is no brake"""
    from types import SimpleNamespace
    from experiments.lazo import l02, l78
    b = net([(0, 3, 10), (1, 3, 10), (0, 2, 10)])
    monkeypatch.setitem(l02.G, "fly", SimpleNamespace(type=np.array(["x", "x", "x", "VES041", "x", "x", "x", "x"])))
    return b, l78.Brake(b, eta)


def test_the_brake_learns_from_what_it_sees_when_things_get_better(monkeypatch):
    b, brake = braked(monkeypatch, 300.)
    born, ahead, side = b.w.copy(), np.array([1, 0, 0, 0, 0, 0, 0, 0]), np.array([0, 1, 0, 0, 0, 0, 0, 0])
    for _ in range(20):                                         # one second with the target to one side and a bad signal, one ahead and a good one
        for n, signal in ((side, -.2), (ahead, 0.)):
            for _ in range(50):
                brake.step(n, signal)
    post = np.repeat(np.arange(8), np.diff(b.ptr))
    at = lambda s, d: float((b.w / born)[(post == s) & (b.dst == d)][0])
    assert at(0, 3) > 1.5 and at(1, 3) < .7 and at(0, 2) == 1
    assert brake.m.max() <= 10 and brake.m.min() >= .1 and (np.sign(b.w) == np.sign(born)).all()


def test_a_brake_that_does_not_learn_stays_as_born(monkeypatch):
    b, brake = braked(monkeypatch, 0.)
    born = b.w.copy()
    for signal in (-.3, 0.) * 50:
        brake.step(np.ones(8), signal)
    assert (b.w == born).all()


def test_leap_is_the_first_of_three_good_minutes():
    from experiments.lazo.look_leap import MIN, leap, minutes
    assert leap(np.array([.4, .95, .5, .9, 1., .92, .3])) == 4
    assert leap(np.array([.4, .95, .95, .5])) == 0 and leap(np.ones(3)) == 1 and leap(np.ones(0)) == 0
    near, at = minutes(np.r_[np.full(MIN, 80.), np.full(MIN, -10.), 0.])
    assert near.tolist() == [0., 1.] and at.tolist() == [80., -10.]


def test_a_resumed_life_feels_as_it_did():
    from experiments.lazo.l97 import lately
    from experiments.lazo.learn import LATELY
    from experiments.lazo.world import STEP
    slip = np.random.default_rng(1).normal(-.05, .1, 400)
    assert lately(slip) == pytest.approx(sum(x * STEP / LATELY * (1 - STEP / LATELY) ** (399 - i) for i, x in enumerate(slip)))
    assert lately(np.zeros(5)) == 0


def test_without_the_pump_the_see_saw_is_the_old_one(monkeypatch):
    from experiments.lazo import l13, l65
    from experiments.lazo.look_pump import Pumped
    heard = []
    monkeypatch.setattr(l13.Steered, "run", lambda self, ms, cells, hz, biased, mv, **k: (heard.append(mv.copy()), np.full(2, 1))[1])

    def currents(kind, pump, steps=400):
        b = object.__new__(kind)
        b.turns, b.rng, b.level, b.z, b.tired, b.pump = np.arange(2), np.random.default_rng(3), 1., np.zeros(2), np.zeros(2), pump
        heard.clear()
        for _ in range(steps):
            b.run(20.)
        return np.array(heard)
    old, same, tires = currents(l65.Lit, 0.), currents(Pumped, 0.), currents(Pumped, 70.)
    np.testing.assert_array_equal(old, same)
    drop = (old - tires).mean(1)
    assert drop[0] == 0 and np.all(np.diff(drop) >= 0)                      # it only builds up while the cells fire the same
    assert drop[-1] == pytest.approx(70 * .5 * (1 - np.exp(-399 * .02 / 6.)), rel=.01)      # 1 spike per 20 ms is 50 Hz


class Cell:
    """two steering cells (2, 3), an eye cell (0) that tells both where the dot is, and the see-saw (1), that is marked as still"""
    pre, post, goal = np.array([0, 1, 0, 1]), np.array([0, 0, 1, 1]), np.array([2, 3])
    still, at = np.array([False, True, False, True]), np.array([0, 1, 0, 1])
    x = np.zeros(2)


@pytest.mark.parametrize("how", ["quick", "foresees"])
def test_a_slow_answer_to_the_eye_is_not_a_try(how):
    """what the see-saw says = a slow answer to the dot + a fast push of its own: the cell should be left with the push"""
    from experiments.lazo import foresee
    p = Cell()
    p = foresee.quick(p) if how == "quick" else foresee.foresees(p, .1)
    rng, felt, left, push = np.random.default_rng(5), [], [], []
    for k in range(6000):
        dot, own = 1 + np.sin(2 * np.pi * k * STEP / 8), rng.normal() * .5
        p.x = np.array([dot, 0.])
        said = np.array([dot + own, -dot - own])
        felt.append(said[0]), push.append(own), left.append(p.surprise(said)[0])
    felt, left, push = (np.array(v[3000:]) for v in (felt, left, push))
    assert np.corrcoef(left, push)[0, 1] > .9 > np.corrcoef(felt, push)[0, 1] + .2
    assert abs(left.mean()) < .05


def test_foreseeing_uses_neither_the_see_saw_nor_the_other_steering_cells():
    from experiments.lazo import foresee
    p = foresee.foresees(Cell(), .1)
    p.x = np.array([0., 1.])                                                 # only the see-saw speaks: nothing to foresee it from
    for _ in range(200):
        np.testing.assert_array_equal(p.surprise(np.array([1., -1.])), [1., -1.])


@pytest.mark.parametrize("how", ["within", "dealt"])
def test_a_new_deal_keeps_the_contacts_and_changes_who_gets_them(monkeypatch, how):
    from types import SimpleNamespace

    from experiments.lazo import l55, l123, l129, l133
    n, side = 42, np.array(["left", "right"] * 21)
    out = np.arange(2, n)                                                    # 40 output cells; cell 0 is of the see-saw, cell 1 is not
    b = SimpleNamespace(ptr=np.r_[0, 12, 20, np.full(n - 2, 20)], dst=np.r_[np.arange(2, 26, 2), np.arange(2, 10)], w=np.arange(20.))
    was = b.dst.copy()
    monkeypatch.setattr(l123, "Rider", lambda *_: SimpleNamespace(dn=out))
    monkeypatch.setattr(l129, "steers", dict)
    monkeypatch.setitem(l133.G, "fly", SimpleNamespace(type=np.array([l55.TURNS[0]] + ["other"] * (n - 1)), side=side))
    monkeypatch.setitem(l133.G, "net", {0: b})
    monkeypatch.setitem(l133.G, "map", None)
    l133.deal(how, 3)
    np.testing.assert_array_equal(b.dst[12:], was[12:])                      # nobody else's contacts move
    np.testing.assert_array_equal(b.w, np.arange(20.))
    new = b.dst[:12]
    assert len(set(new)) == 12 and set(new) <= set(out) and set(new) != set(was[:12])
    assert (set(side[new]) == {"left"}) == (how == "within")
