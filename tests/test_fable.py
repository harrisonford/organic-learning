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


# --- the quiet nest (F03): the target holds still, so a twitch can only make a cell fire more ---

from experiments.fable.f03 import Shared  # noqa: E402


def nest(seed, cls=Shared, minutes=2., swap_at=None, other=None, keep=None, cord=None):
    """the target is still and every few seconds is somewhere else. Cell 0 (left eye) fires when the target, on the left, slides further
    left across the eye; cell 1 is its mirror. Unit 0 turns left, until the body is swapped at swap_at minutes."""
    rng, e, left, u = np.random.default_rng(seed), 20., 0., np.zeros(2)
    cord = cord or cls(2, 2, (1, 1), seed)
    for i in range(round(minutes * 60 / STEP)):
        if left <= 0:
            e, left = rng.uniform(-80, 80), rng.uniform(4, 8)
        left -= STEP
        swap = swap_at is not None and i >= swap_at * 60 / STEP
        turn = (u[1] - u[0] if swap else u[0] - u[1]) * 300          # what the units did in the last step
        slide = -turn                                                # deg/s the still target slides across the eye, + = to the left
        hz = np.array([max(0., slide) * (e > 0), max(0., -slide) * (e < 0)]) * .5
        n = rng.poisson(hz * STEP)
        if keep is not None:
            keep.append(n)
        u = cord.step(n, heard=None if other is None else other[i], drive=False)
        e = float(np.clip(e - turn * STEP, -90, 90))
    return cord


def test_in_a_still_world_the_old_rule_keeps_little():
    assert nest(1, Cord).w.sum() < .25 * nest(1).w.sum()


def test_sharing_out_makes_a_cord_from_what_a_twitch_excites():
    w = nest(1).w
    assert w[0, 0] > 5 * w[1, 0] and w[1, 1] > 5 * w[0, 1] and w[0, 0] > .05


def test_a_cord_moves_to_a_new_body():
    """two minutes in one body, then the other: after two more minutes the new contacts lead, after four the old ones are nearly gone"""
    first, same, twice = nest(1, minutes=2.).w, nest(1, minutes=4., swap_at=2.).w, nest(1, minutes=6., swap_at=2.).w
    assert same[1, 0] > same[0, 0] and same[0, 1] > same[1, 1]
    assert twice[1, 0] > 5 * twice[0, 0] and twice[0, 1] > 5 * twice[1, 1] and twice[1, 0] > .5 * first[0, 0]


def test_in_the_nest_another_life_does_not_teach():
    mine = []
    nest(2, keep=mine)
    own, yoked = nest(3).w, nest(3, other=np.array(mine)).w
    side = lambda w: abs(w[0, 0] - w[1, 0]) + abs(w[1, 1] - w[0, 1])
    assert side(yoked) < .34 * side(own)


def graph(seed, n=60):
    from scipy import sparse
    rng = np.random.default_rng(seed)
    m = sparse.random(n, n, density=.3, random_state=seed, data_rvs=lambda k: rng.integers(1, 30, k).astype("f4")).tocsr()
    m.data *= np.repeat(rng.choice([-1., 1.], n), np.diff(m.indptr)).astype("f4")
    return m


def test_a_map_known_in_part_keeps_that_part_and_no_sign_changes():
    from experiments.fable.f04 import thin
    m = graph(1)
    t = thin(m, .25, 2)
    assert abs(np.abs(t.data).sum() / np.abs(m.data).sum() - .25) < .03
    assert (np.sign(t.toarray()) * np.sign(m.toarray()) >= 0).all() and (np.abs(t.toarray()) <= np.abs(m.toarray())).all()


def test_forgetting_individuals_keeps_what_each_cell_gives_to_each_label():
    from experiments.fable.f04 import mixed
    m, label = graph(3), np.arange(60) % 4
    x = mixed(m, label, 5)
    give = lambda g: np.array([np.bincount(label[g.indices[g.indptr[i]:g.indptr[i + 1]]], g.data[g.indptr[i]:g.indptr[i + 1]], 4) for i in range(60)])
    assert np.allclose(give(m), give(x))
    assert (np.bincount(m.indices, minlength=60) == np.bincount(x.indices, minlength=60)).all()
    assert (m.indices != x.indices).mean() > .5
    alone = mixed(m, np.arange(60), 5)
    assert (alone.indices == m.indices).all()


def test_a_body_drawn_by_lot_is_always_the_same_body():
    from experiments.fable.f04 import lot
    assert lot(3) == lot(3) and len({str(lot(k)) for k in range(1, 13)}) == 12
    for k in range(1, 13):
        b = lot(k)
        assert all(.3 <= abs(s) <= 1 for s in b["strength"]) and 0 <= b["lag"] <= 5


def test_a_cell_the_cord_cannot_hear_gets_no_contact_and_moves_nothing():
    from experiments.fable.f04 import Deaf
    c = Deaf(3, 4, (1, 1, 1), 1)
    c.hears = np.array([True, False, True])
    rng = np.random.default_rng(1)
    for _ in range(3000):
        c.step(rng.poisson([.4, .4, .4]))
    assert np.abs(c.s[:, 1]).max() == 0 and np.abs(c.s[:, 0]).max() > 0
    c.s[:], c.now[:] = 0., 0.
    c.s[:, 1] = 1.                                              # even with contacts put there by hand
    quiet = [c.step(np.array([0, 9, 0]), learn=False, twitch=False).sum() for _ in range(20)]
    assert max(quiet) == 0


def test_a_cell_that_feels_a_joint_ends_on_the_unit_that_takes_it_away():
    """two afferents that fire regularly by where a joint is, one to each side; unit 0 moves it to the side that cell 0 feels"""
    cord, a, acc = Shared(2, 2, (1, 1), 1), 0., np.zeros(2)
    for _ in range(round(3 * 60 / STEP)):
        acc += 100 * np.clip([a, -a], 0, 1) * STEP
        n = np.floor(acc)
        acc -= n
        u = cord.step(n, drive=False)
        a = float(np.clip(a + (u[0] - u[1]) * 4 * STEP, -1, 1))
    w = cord.w
    assert w[1, 0] > 5 * w[0, 0] and w[0, 1] > 5 * w[1, 1] and w[1, 0] > .1


from experiments.fable.f06 import Inputs, scramble  # noqa: E402


class Net:
    """six cells that send (0-2 fire with A, 3-5 with B) and two descending cells (6, 7), every sender onto both"""
    def __init__(self, seed):
        self.n, self.ptr = 8, np.array([0, 2, 4, 6, 8, 10, 12, 12, 12], "i4")
        self.dst = np.tile([6, 7], 6).astype("i4")
        self.w = np.ones(12, "f4") if seed is None else np.random.default_rng(seed).uniform(.5, 1.5, 12).astype("f4")


BORN = .2                                                       # the lean the toy is born with: (1.5 - 1) / (1.5 + 1)


def wake(seed, heard=False, eta=.5, minutes=3., level=False, busy=1.):
    rng, net = np.random.default_rng(seed), Net(None)
    net.w[[0, 2, 4, 7, 9, 11]] *= 1.5                           # cell 6 is born leaning to A, cell 7 to B
    inp = Inputs(net, np.array([6, 7]), eta, level=level)
    inp.per = np.zeros(round(minutes))                          # how many times the two descending cells fired in each minute
    for i in range(round(minutes * 60 / STEP)):
        a, b = (rng.random(2) < np.array([.1 * busy, .1])) * 40.       # now and then A or B comes, as after a twitch; busy: A comes more often
        n = np.zeros(8, int)
        n[:3], n[3:6] = rng.poisson(a * STEP, 3), rng.poisson(b * STEP, 3)
        drive = np.array([net.w[0:6:2] @ n[:3] + net.w[6:12:2] @ n[3:6], net.w[1:6:2] @ n[:3] + net.w[7:12:2] @ n[3:6]])
        n[6:] = rng.poisson(drive * .5)
        inp.step(n, net, rng.poisson(.4, 2) if heard else None)
        inp.per[min(int(i * STEP / 60), len(inp.per) - 1)] += n[6:].sum()
    return inp, net


def every(inp, n, net):
    """the inputs' rule as it was first written: every contact, every step"""
    from experiments.fable.cordon import FAST, FULL, ROOM, USUAL
    inp.now += (n[inp.cells] / STEP - inp.now) * STEP / FAST
    inp.dnow += (n[inp.dn] / STEP - inp.dnow) * STEP / FAST
    a, b = (inp.now - inp.usual) / FULL, (inp.dnow - inp.dusual) / FULL
    dv = inp.eta * STEP * a[inp.x] * b[inp.d]
    dv -= (np.bincount(inp.x, dv, len(inp.cells)) / inp.fan)[inp.x]
    inp.v = np.maximum(inp.v + dv, 0.)
    inp.v *= np.minimum(1., inp.room / np.maximum(np.bincount(inp.d, inp.v, len(inp.dn)), 1e-9))[inp.d]
    net.w[inp.k] = inp.v * inp.total[inp.d] / ROOM
    inp.usual += (inp.now - inp.usual) * STEP / USUAL
    inp.dusual += (inp.dnow - inp.dusual) * STEP / USUAL


def test_touching_only_the_contacts_off_their_usual_changes_nothing():
    rng, nets = np.random.default_rng(5), (Net(3), Net(3))
    one, other = Inputs(nets[0], np.array([6, 7])), Inputs(nets[1], np.array([6, 7]))
    for i in range(3000):
        n = np.zeros(8, int)
        burst = rng.random(2) < .1
        n[:3], n[3:6], n[6:] = rng.poisson(.8 * burst[0], 3), rng.poisson(.8 * burst[1], 3), rng.poisson(.5 * burst.any(), 2)
        one.step(n, nets[0])
        every(other, n, nets[1])
    assert np.abs(one.v - other.v).max() < 1e-5 and np.abs(one.v - one.born).max() > .005
    assert np.allclose(one.held, np.bincount(one.d, one.v, 2))


def lean(net):
    a, b = net.w[0:6:2].sum() - net.w[6:12:2].sum(), net.w[7:12:2].sum() - net.w[1:6:2].sum()
    return (a + b) / net.w.sum()


def test_what_fires_together_ends_together():
    assert lean(wake(1)[1]) > BORN + .25


def test_sorting_with_no_more_drive_than_the_birth_contacts_would_bring():
    """A comes three times as often as B. Free, the cell that leans to A ends with more drive than it was born to; held, it does not."""
    (free, _), (held, net) = wake(1, busy=3.), wake(1, level=True, busy=3.)
    both = lambda inp: np.bincount(inp.d, inp.v * inp.seen[inp.x], 2) / np.bincount(inp.d, inp.born * inp.seen[inp.x], 2)
    assert both(free).max() > 1.1 and both(held).max() < 1.01
    assert lean(net) > BORN + .25


def test_a_descending_cell_never_holds_more_than_it_was_born_with():
    inp, net = wake(2)
    total = np.bincount(inp.d, net.w[inp.k], 2)
    assert np.all(total <= inp.total * (1 + 1e-5))


def test_hearing_another_life_sorts_nothing():
    own, yoked = lean(wake(3)[1]), lean(wake(3, heard=True)[1])
    assert abs(yoked - BORN) < .3 * (own - BORN)


def test_scrambling_keeps_what_each_sender_gives_and_each_cell_gets():
    net = Net(4)
    net.w[:4] *= -1
    before = np.sort(net.w.copy()), np.bincount(net.dst[net.w > 0], minlength=8), np.bincount(net.dst[net.w < 0], minlength=8)
    scramble(net, np.array([6, 7]), 5)
    assert np.array_equal(np.sort(net.w), before[0])
    assert np.array_equal(np.bincount(net.dst[net.w > 0], minlength=8), before[1]) and np.array_equal(np.bincount(net.dst[net.w < 0], minlength=8), before[2])


def test_an_ear_cannot_tell_ahead_from_behind():
    from experiments.fable.f07 import loud
    assert np.allclose(loud(90), [100, 0]) and np.allclose(loud(0), [50, 50]) and np.allclose(loud(-90), [0, 100])
    assert np.allclose(loud(40), loud(140)) and np.allclose(loud(0), loud(180))


def ears(seed, spread, minutes=5.):
    """two ears on a head that turns; unit 0 turns it left, unit 1 right. The sound is still, and every 4 to 8 s it comes from somewhere
    else within +-spread deg of the front. Each ear fires by how much to its side the sound is, as f07.Ears."""
    rng, cord, head, src, left, acc, u = np.random.default_rng(seed), Shared(2, 2, (1, 1), seed), 0., 0., 0., np.zeros(2), np.zeros(2)
    for _ in range(round(minutes * 60 / STEP)):
        if left <= 0:
            src, left = head + rng.uniform(-spread, spread), rng.uniform(4, 8)
        left -= STEP
        head += (u[0] - u[1]) * 300 * STEP
        side = np.sin(np.radians(src - head))
        acc += 100. * .5 * np.array([1 + side, 1 - side]) * STEP
        n = np.floor(acc)
        acc -= n
        u = cord.step(n, drive=False)
    return cord.w


def test_an_ear_finds_its_unit_when_the_sound_comes_from_ahead():
    w = ears(1, 90)
    assert w[0, 0] + w[1, 1] > .5 and w[1, 0] + w[0, 1] < .05


def test_an_ear_finds_nothing_when_the_sound_comes_from_all_around():
    """a cell that says where something is goes up and comes down again around the circle: a small turn gives evidence both ways"""
    ahead, around = ears(1, 90), ears(1, 180)
    assert abs((around[0, 0] + around[1, 1]) - (around[1, 0] + around[0, 1])) < .34 * (ahead[0, 0] + ahead[1, 1])


# F08, trial code: how hard to push, and when to look back after a twitch
from experiments.fable.f08 import Edge  # noqa: E402


def test_with_one_kind_of_cell_and_no_bill_the_trial_cord_is_the_cord_of_f03():
    rng, sign = np.random.default_rng(0), np.where(np.arange(40) % 7 == 0, -1., 1.)
    old, new = Shared(40, 4, sign, 5, .5, 1e9), Edge(40, 4, sign, 5, .5, 1e9)
    for t in range(2000):
        spikes = rng.poisson(.3, 40) * (rng.random(40) < .2)
        a, b = old.step(spikes, True, True, None, t > 1000), new.step(spikes, True, True, None, t > 1000)
        assert np.allclose(a, b, atol=1e-12)
    assert np.allclose(old.s, new.s, atol=1e-12) and old.w.sum() > .1


def acts(first, then, gap, bill=1, known=None):
    """two units. Cells 0 to 2 drive unit 0, cells 3 to 5 drive unit 1. Every 0.8 s cells `first` fire for 0.1 s and, `gap` steps after
    they start, cells `then` fire for 0.1 s."""
    cord = Edge(6, 2, np.ones(6), 1, .5, 1e9)
    cord.s[0, :3], cord.s[1, 3:], cord.bill = 4., 4., bill
    if known is not None:
        cord.known[:] = known
    for t in range(400):
        spikes, k = np.zeros(6), t % 40
        spikes[first] = k < 5
        spikes[then] += gap <= k < gap + 5
        cord.step(spikes, True, False, None, True)
    return cord


def test_an_act_that_goes_too_far_is_paid_by_the_contacts_that_drove_it():
    cord = acts(slice(0, 3), slice(3, 6), 6)                     # unit 0 acts, and right after the cells of the other side fire
    assert cord.w[0].sum() < 11.7 and np.allclose(cord.w[0, :3], cord.w[0, 0]) and cord.w[0, 3:].sum() == 0
    assert cord.w[1].sum() > 11.99                               # unit 1 was driven after, by its own cells: nobody bills it


def test_cells_that_go_on_firing_or_fire_much_later_bill_nobody():
    cord = acts(slice(0, 3), slice(3, 6), 25)
    assert cord.w.sum(1).min() > 11.95
    cord = acts(slice(0, 3), slice(0, 3), 5)                     # its own drivers go on: the unit is weak, not wrong
    assert cord.w.sum(1).min() > 11.99


def test_without_being_driven_nobody_pays():
    cord = Edge(6, 2, np.ones(6), 1, .5, 1e9)
    cord.s[0, :3], cord.s[1, 3:], cord.bill = 4., 4., 1
    for t in range(400):
        cord.step((np.arange(6) >= 3) * (t % 40 < 5), True, False, None, False)      # asleep: the drive does not reach the units
    assert cord.paid.sum() == 0


def test_a_cell_bills_the_unit_whose_twitches_fire_it_when_told_so():
    known = np.zeros((2, 6))
    known[0, 3:], known[1, :3] = 1., 1.                          # unit 0's twitches fire cells 3 to 5, unit 1's fire cells 0 to 2
    assert acts(slice(0, 3), slice(3, 6), 6, 2, known).w[0].sum() < 11.7
    assert acts(slice(0, 3), slice(3, 6), 6, 2, known * 0).paid.sum() == 0         # cells that no unit's twitches fire bill nobody


def test_a_cell_that_looks_back_later_learns_from_what_comes_late():
    """one unit twitches; cell 0 fires right away, cell 1 fires 0.2 s later. Kind 0 (the cord of F03) catches the first, kind 3 the second."""
    def run(kind):
        cord = Edge(2, 2, np.ones(2), 3, .5, 1e9, 1e12, delays=4)          # it never twitches by itself
        cord.kind[:] = kind
        for t in range(3000):
            k = t % 60
            cord.left[0] = 5 if k == 0 else cord.left[0]
            cord.step(np.array([1. * (1 <= k < 6), 1. * (11 <= k < 16)]), True, True, None, False)
        return cord.w[1]                                         # the contact each cell made on the unit that did not twitch
    early, late = run(0), run(3)
    assert early[0] > 4 * early[1] and late[1] > 2 * late[0]


def test_the_control_bills_every_contact_alike():
    def run(bill):
        cord = Edge(6, 2, np.ones(6), 1, .5, 1e9)
        cord.s[0, :3], cord.s[0, 3], cord.s[1, 4:], cord.bill = 4., 4., 4., bill       # cell 3 has contact on unit 0 and never fires
        for t in range(400):
            cord.step(1. * np.array([t % 40 < 5] * 3 + [0] + [6 <= t % 40 < 11] * 2), True, False, None, True)
        return cord.w[0]
    own, alike = run(1), run(3)
    assert own[3] == 4 and own[:3].max() < 3.95                  # only the contacts that drove the act pay
    assert alike[3] < 3.97 and np.allclose(alike[:4], alike[0])  # the control takes from all of them


# F09: contacts that remember a twitch for different lengths of time

from experiments.fable.f09 import CHAIN, Late


def test_with_one_branch_the_cord_of_f09_is_the_cord_of_f03_with_no_limit():
    rng = np.random.default_rng(5)
    a, b = Shared(30, 4, np.where(np.arange(30) % 5, 1., -1.), 7, .5, 1e9), Late(30, 4, np.where(np.arange(30) % 5, 1., -1.), 7, .5)
    for t in range(1500):
        spikes = 1. * (rng.random(30) < .1)
        assert np.allclose(a.step(spikes, True, True, None, t % 3 > 0), b.step(spikes, True, True, None, t % 3 > 0))
    assert a.w.sum() > 0 and np.allclose(a.w, b.w)


def late(chain, delay, steps=3000):
    """unit 0 twitches every 1.2 s; cell 0 falls silent `delay` steps after each twitch starts, for 5 steps; cell 1 never changes"""
    cord = Late(2, 2, np.ones(2), 3, .5, chain)
    cord.every = 1e12                                            # it never twitches by itself
    for t in range(steps):
        k = t % 60
        cord.left[0] = 5 if k == 0 else cord.left[0]
        cord.step(np.array([0. if delay <= k < delay + 5 else 1., 1.]), True, True, None, False)
    return cord


def test_the_branch_whose_memory_lasts_as_long_as_the_body_takes_is_the_one_that_wires():
    soon, late_ = late(CHAIN["varias"], 2), late(CHAIN["varias"], 12)
    share = lambda c: np.maximum(c.s[:, 0, 0], 0) / np.maximum(c.s[:, 0, 0], 0).sum()      # cell 0 on the unit that silences it, by branch
    assert soon.w[0, 0] > 5 * soon.w[1, 0] and late_.w[0, 0] > 10 * late_.w[1, 0]          # both bodies wire the cell to the right unit
    assert share(soon)[0] > share(soon)[3] and share(late_)[3] > share(late_)[0]
    assert share(late_)[2:].sum() > share(soon)[2:].sum() + .2


def test_one_short_memory_wires_the_prompt_body_and_hardly_the_late_one():
    assert late(CHAIN["una"], 12).w[0, 0] < .2 * late(CHAIN["una"], 2).w[0, 0]
    assert late(CHAIN["tarde"], 12).w[0, 0] > late(CHAIN["una"], 12).w[0, 0] * 3
    wrong = late(CHAIN["tarde"], 2)                               # a prompt body with only the long memory: it meets the rebound
    assert wrong.w[1, 0] > 10 * wrong.w[0, 0]


def test_a_cord_that_hears_another_life_does_not_use_its_own_cells_to_learn():
    rng = np.random.default_rng(1)
    tape = 1. * (rng.random((600, 3)) < .2)
    a, b = Late(3, 2, np.ones(3), 4, .5, CHAIN["ajena"]), Late(3, 2, np.ones(3), 4, .5, CHAIN["ajena"])
    a.tape, b.tape = tape, tape
    for t in range(600):
        a.step(np.zeros(3), True, True, None, False)
        b.step(1. * (rng.random(3) < .5), True, True, None, False)
    assert a.w.sum() > 0 and np.allclose(a.s, b.s)


# F10: the measure of order of a cord on two wheels

from experiments.fable.f10 import order


def test_a_cord_where_each_cell_turns_one_way_is_ordered_and_one_that_pushes_a_wheel_both_ways_is_not():
    w = np.zeros((4, 3))
    w[1, 0] = w[2, 0] = 1.          # cell 0: left wheel back, right wheel forward: turns left
    w[0, 1] = w[3, 1] = 2.          # cell 1 turns right
    assert order(w) == (1., 0.)
    w[0, 2] = w[1, 2] = 3.          # cell 2 pushes the left wheel both ways
    one, both = order(w)
    assert one == .5 and both == .5


from pytest import approx

from experiments.fable.f10_table import caused


def test_what_a_twitch_causes_counts_only_the_twitches_that_start_when_asked_and_takes_away_what_happens_without_a_twitch():
    steps = 6000
    twitch, spikes = np.zeros((steps, 4), bool), np.zeros((steps, 2), "u1")
    for t in range(100, steps - 100, 100):
        twitch[t:t + 5, 0] = True                       # unit 0 (turns right) twitches every 2 s
        if t < steps // 2:
            spikes[t + 3:t + 8, 0] = 1                  # in the first half, cell 0 answers each twitch with 5 spikes
    w = np.zeros((4, 2))
    w[1, 0] = 1.                                        # cell 0 is wired to a unit that turns the other way
    early = np.arange(steps) < steps // 2
    assert caused(spikes, twitch, w, 0, 2)[0] == approx(2.5, abs=.3)
    assert caused(spikes, twitch, w, 0, 2, early)[0] == approx(5., abs=.2)
    assert caused(spikes, twitch, w, 0, 2, ~early)[0] == approx(0., abs=.2)
    rng, steps = np.random.default_rng(5), 30000
    twitch, ramp = np.zeros((steps, 4), bool), np.zeros((steps, 2), "u1")
    for t in np.flatnonzero(rng.random(steps) < .01):
        twitch[t:t + 5, 0] = True                       # twitches at any moment
    phase = np.arange(steps) % 97
    ramp[:, 0] = phase > 48                             # the cell fires half of the time on a rhythm of its own, twitch or no twitch
    calm = (phase >= 13) & (phase <= 48)                # steps that come after 260 ms of silence of the cell
    on = np.flatnonzero(twitch[1:, 0] & ~twitch[:-1, 0]) + 1
    on, total = on[(on > 14) & (on < steps - 16) & calm[on]], np.concatenate([[0.], np.cumsum(ramp[:, 0])])
    assert ((total[on + 15] - total[on + 2]) - (total[on] - total[on - 13])).mean() > 2          # with no shams it reads as spikes that the twitch caused
    assert abs(caused(ramp, twitch, w, 0, 10, calm)[0]) < 1
