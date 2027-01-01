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


def test_the_engine_gives_every_spike_of_the_plain_loop(monkeypatch):
    """lif.cpp skips cells at rest and goes in blocks; lif_plain.cpp visits every cell at every step"""
    from scipy import sparse
    from experiments.lazo import brain
    rng, n = np.random.default_rng(3), 5000
    w = sparse.random(n, n, .01, "csr", random_state=3, data_rvs=lambda k: rng.choice([-3., 1, 2, 5, 9], k))
    fed, held = np.sort(rng.choice(n, 300, replace=False)), np.sort(rng.choice(n, 12, replace=False))
    told = []
    for source in ("lif.cpp", "lif_plain.cpp"):
        monkeypatch.setattr(brain.Spikes, "lib", brain.engine(source))
        b, r, out = brain.Spikes(w, 5), np.random.default_rng(4), []
        for k in range(60):
            if k == 40:
                b.rest()
            quiet = 20 <= k < 30
            out.append(b.run(20 if k % 7 else 3, fed, 0. if quiet else r.uniform(0, 90, len(fed)), held, 0. if quiet else r.uniform(0, 12, len(held)), own=.5 if k % 3 == 0 else 0.))
        told.append(np.array(out))
        del b                                                   # before the other engine comes: each frees only what it made
    assert told[0].sum() > 5000 and (told[0].sum(0) > 0).sum() > 1000
    assert np.array_equal(*told)
