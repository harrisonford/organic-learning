"""F06: can the body fill in a map that says who talks to the descending cells but not to which one?
The cord, the nest and the cord's rule are those of F03 (f03.Shared, still world, asleep). New: the brain can change too, one step in.
The excitatory contacts onto descending cells follow the oldest rule of development: what fires together wires together. In a still nest
the only thing that makes cells fire together is what comes back from the body's own twitches.

wiring  entero     the fly
        revuelto   every contact onto a descending cell goes to a descending cell drawn by lot (among contacts of the same sign). A cell that
                   sends keeps how many contacts it makes there and how strong; a descending cell keeps how many it gets of each sign.
                   Each life has its own draw. The rest of the brain is the fly's.
rule    cordon     only the cord changes (F03)
        hebb       the cord, and the contacts onto descending cells that come from cells that are not descending
        hebb-todo  the same with the contacts between descending cells too
        casa       as hebb, and a descending cell that fires more than it did in its first minute gives up room, all its contacts alike,
                   until it fires as then (it never takes more than it was born with). The rule waits for that first minute.
        parejo     as hebb, and a descending cell never takes more drive than the contacts it was born with would bring it: each contact
                   counts by how much its sender has fired so far. Sorting with no more drive. A tool, not a claim about the fly.
        ganancia   no rule inside: these contacts are born GAIN times stronger. More drive with nothing sorted.
        ajena      as hebb, but those contacts hear the descending cells of another life: the same firing, not what goes with its own inputs
        alreves    as hebb with the sign turned: what fires together comes apart

python -m experiments.fable.f06 NAME "WIRING RULE BODY SEEDS [minutes=10 at=2,5]" ...      results in out/fable/f06/NAME
"""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from experiments.lazo.brain import SLOTS, Spikes
from experiments.lazo.world import STEP, Motion

from .cordon import FAST, FULL, ROOM, USUAL
from .f01 import BODY, EXAM, G, body, exam, ready
from .f03 import Shared, front, still

OUT = Path("out/fable/f06")
SLOW = 60.                                       # s over which a descending cell averages how much it fires
QUIET = 1e-4                                     # of FULL: under a hundredth of a Hz from its usual, a cell counts as at its usual


def own(net, seed):
    """this life's own brain: the fly's wiring with its own copy of the strengths, so that they can change"""
    new = object.__new__(Spikes)
    new.ptr, new.dst, new.w, new.n = net.ptr, net.dst, net.w.copy(), net.n
    new.me = net.lib.born(net.n, SLOTS, seed)
    return new


def scramble(brain, dn, seed):
    rng, to = np.random.default_rng(seed), np.zeros(brain.n, bool)
    to[dn] = True
    k = np.flatnonzero(to[brain.dst])
    brain.dst = brain.dst.copy()
    for s in (1, -1):
        q = k[np.sign(brain.w[k]) == s]
        brain.dst[q] = brain.dst[q][rng.permutation(len(q))]
    return len(k)


BODY.update(flojo=dict(kind="eje", strength=(.3, .3)))          # for trials: both wheels at a third of their strength


class Full(Shared):
    """for trials: no room given. A unit driven beyond its full activity (1, the size of a twitch) scales its contacts down in proportion.
    The drive counts asleep too, when it is not sent to the motors."""
    def step(self, spikes, learn=True, twitch=True, heard=None, drive=True):
        out = super().step(spikes, learn, twitch, heard, drive)
        if learn:
            d = self.w @ (self.now * self.sign / FULL)
            over = d > 1
            self.top = np.maximum(getattr(self, "top", np.zeros(len(d))) * (1 - STEP / 60.), d)      # the largest drive of the last minute or so
            self.s[over] = np.where(self.s[over] > 0, self.s[over] / d[over, None], self.s[over])
        return out


class Inputs:
    """the excitatory contacts onto descending cells. Sizes are counted as in the cord: a descending cell is born full (ROOM) and cannot
    hold more, whatever it held in mV at birth; a cell that sends shares its changes out among its contacts there, so they add up to zero."""
    def __init__(self, brain, dn, eta=.5, between=False, steady=False, level=False):
        at, to = np.full(brain.n, -1), np.zeros(brain.n, bool)
        at[dn], to[dn] = np.arange(len(dn)), True
        self.k = np.flatnonzero(to[brain.dst] & (brain.w > 0))
        if not between:
            self.k = self.k[~to[np.searchsorted(brain.ptr, self.k, side="right") - 1]]
        self.d, self.dn, self.eta = at[brain.dst[self.k]], dn, eta
        self.cells, self.x = np.unique(np.searchsorted(brain.ptr, self.k, side="right") - 1, return_inverse=True)      # who sends each contact
        self.total = np.maximum(np.bincount(self.d, brain.w[self.k], len(dn)), 1e-9)          # mV a descending cell holds at birth
        self.v = brain.w[self.k] / self.total[self.d] * ROOM
        self.born, self.fan = self.v.copy(), np.bincount(self.x, minlength=len(self.cells))
        self.by = np.argsort(self.d, kind="stable")                                           # the contacts, in the order of the cell that gets them
        self.dptr = np.searchsorted(self.d[self.by], np.arange(len(dn) + 1))
        self.xptr = np.searchsorted(self.x, np.arange(len(self.cells) + 1))                   # they come in the order of the cell that sends
        self.held = np.bincount(self.d, self.v, len(dn))                                      # what each descending cell holds now
        self.steady, self.age, self.count, self.set, self.slow, self.room = steady, 0., np.zeros(len(dn)), None, None, np.full(len(dn), ROOM)
        self.level, self.seen = level, np.zeros(len(self.cells))                              # how many times each sender has fired
        self.rest()

    def rest(self):
        self.now, self.usual = np.zeros(len(self.cells)), np.zeros(len(self.cells))
        self.dnow, self.dusual = np.zeros(len(self.dn)), np.zeros(len(self.dn))

    @staticmethod
    def of(ptr, cells, order=None):
        """the contacts of `cells`, from the table of where each cell's contacts start"""
        if not len(cells):
            return np.zeros(0, int)
        out = np.concatenate([np.arange(ptr[c], ptr[c + 1]) for c in cells])
        return out if order is None else order[out]

    def step(self, n, brain, heard=None):
        """n: spikes of every cell in this 20 ms. A contact grows when its two cells fire above their usual at the same time.
        Only the contacts between cells that are off their usual are touched: the rest would change by nothing."""
        self.now += (n[self.cells] / STEP - self.now) * STEP / FAST
        self.dnow += ((n[self.dn] if heard is None else heard) / STEP - self.dnow) * STEP / FAST
        a, b = (self.now - self.usual) / FULL, (self.dnow - self.dusual) / FULL
        self.age += STEP
        self.seen += n[self.cells]
        if self.steady and self.set is None:                     # the first minute: the cell finds out how much it fires as it was born
            self.count += n[self.dn]
            if self.age >= SLOW:
                self.set = self.count / self.age
                self.slow = self.set.copy()
        else:
            i = self.of(self.dptr, np.flatnonzero(np.abs(b) > QUIET), self.by)
            i, new = i[np.abs(a[self.x[i]]) > QUIET], np.zeros(0, int)
            if len(i):
                dv = self.eta * STEP * a[self.x[i]] * b[self.d[i]]
                share = np.bincount(self.x[i], dv, len(self.cells)) / self.fan
                new = self.of(self.xptr, np.unique(self.x[i]))                                # every contact of the cells that send: what one gains, the others give
                old = self.v[new].copy()
                self.v[i] += dv
                self.v[new] = np.maximum(self.v[new] - share[self.x[new]], 0.)
                self.held += np.bincount(self.d[new], self.v[new] - old, len(self.dn))
                if self.level:                                   # the cells that gained: no more drive than their birth contacts would bring
                    c = self.of(self.dptr, np.unique(self.d[i]), self.by)
                    r, part = self.seen[self.x[c]], np.ones(len(self.dn))
                    has, was = np.bincount(self.d[c], self.v[c] * r, len(self.dn)), np.bincount(self.d[c], self.born[c] * r, len(self.dn))
                    more = has > was
                    part[more] = was[more] / has[more]
                    old = self.v[c].copy()
                    self.v[c] *= part[self.d[c]]
                    self.held += np.bincount(self.d[c], self.v[c] - old, len(self.dn))
                    new = np.union1d(new, c)
            if self.steady:
                self.slow += (n[self.dn] / STEP - self.slow) * STEP / SLOW
                both = self.set + self.slow
                self.room = np.minimum(ROOM, self.room * np.exp(STEP / SLOW * np.where(both > 0, (self.set - self.slow) / np.maximum(both, 1e-12), 0.)))
            over = np.flatnonzero(self.held > self.room)
            if len(over):
                c = self.of(self.dptr, over, self.by)
                part = np.ones(len(self.dn))
                part[over] = self.room[over] / self.held[over]
                self.v[c] *= part[self.d[c]]
                self.held[over] = self.room[over]
                new = np.concatenate([new, c])
            if len(new):
                brain.w[self.k[new]] = self.v[new] * self.total[self.d[new]] / ROOM
        self.usual += (self.now - self.usual) * STEP / USUAL
        self.dusual += (self.dnow - self.dusual) * STEP / USUAL

    def drive(self, weight=None):
        """the drive the contacts bring now over the drive the birth contacts would bring, with every sender firing as it has so far.
        Over all descending cells, each counted by `weight` (what it holds on the cord) if given."""
        r = self.seen[self.x] * (1. if weight is None else weight[self.d])
        return float((self.v * r).sum() / max((self.born * r).sum(), 1e-12))


def sleep(brain, b, cord, path, inputs=None, heard=None, keep=None, drive=False):
    """a stretch of sleep in the still nest: the units twitch, the cord's rule runs, and the inputs' rule if there is one.
    Returns how many times each descending cell fired."""
    f, lc, dn = G["fly"], G["lc"], G["dn"]
    eye, fired = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), np.zeros(len(dn))
    for i, a in enumerate(np.radians(path)):
        b.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        n = brain.run(STEP * 1e3, lc, eye(b.look()) * 100.)
        b.act(cord.step(n[dn], True, True, None, drive))
        if inputs is not None:
            inputs.step(n, brain, None if heard is None else heard[i])
        fired += n[dn]
        if keep is not None:
            keep.append(np.minimum(n[dn], 255).astype("u1"))
    return fired


def sides(inputs, weight):
    """how one-sided the inputs of the descending cells are, by the side of the head the sending cell is on: 0 both sides alike, 1 one side
    only. Mean over descending cells, each counted by `weight` (what it holds on the cord)."""
    side = G["fly"].side[inputs.cells][inputs.x]
    out = []
    for v in (inputs.born, inputs.v):
        left = np.bincount(inputs.d, v * (side == "left"), len(inputs.dn))
        right = np.bincount(inputs.d, v * (side == "right"), len(inputs.dn))
        out.append(float(np.average(np.abs(left - right) / np.maximum(left + right, 1e-9), weights=weight + 1e-12)))
    return [round(x, 3) for x in out]


def life(job):
    j = dict(minutes=10., at="2,5", eta=.5, room=ROOM) | job
    dn, seed = G["dn"], j["seed"]
    brain = own(G["net"][0], 3000 + seed)
    j["moved_at_birth"] = scramble(brain, dn, 7000 + seed) if j["wiring"] == "revuelto" else 0
    j["cap"] = j.pop("room")                                     # the room a unit is given; j["room"] below is what it ends up using
    cord = (Full if j.get("full") else Shared)(len(dn), body(j["body"]).units, G["sign"][dn], 3000 + seed, j["eta"], 1e9 if j.get("full") else j["cap"])
    inputs = Inputs(brain, dn, -j["eta"] if j["rule"] == "alreves" else j["eta"], j["rule"] == "hebb-todo", j["rule"] == "casa", j["rule"] == "parejo")
    if j["rule"] == "ganancia":
        brain.w[inputs.k] *= np.float32(j["gain"])
    heard = np.load(OUT / j["name"] / f"{j['wiring']}_hebb_{j['body']}_{j['other']}.npz")["spikes"] if j["rule"] == "ajena" else None
    per, keep, along, k, rows, fired = round(60 / STEP), [] if j.get("keep") else None, {}, 0, None, np.zeros(len(dn))
    path, bd = still(5000 + seed, j["minutes"] * 60), body(j["body"])
    for stop in sorted({round(float(m) * per) for m in str(j["at"]).split(",") if m and 0 < float(m) * per < len(path)} | {len(path)}):
        fired += sleep(brain, bd, cord, path[k:stop], None if j["rule"] in ("cordon", "ganancia") else inputs, None if heard is None else heard[k:stop], keep, bool(j.get("reflex")))
        k, hold = stop, (cord.now.copy(), cord.usual.copy(), cord.mark.copy(), cord.left.copy(), cord.twitch.copy())
        rows = exam(brain, j["body"], cord, "sueno", EXAM if stop == len(path) else EXAM[:3])
        cord.now, cord.usual, cord.mark, cord.left, cord.twitch = hold
        brain.rest()
        inputs.rest()
        along[round(stop / per, 2)] = front(rows)
    j["along"], j["exam"] = along, rows
    if j.get("scale"):                                           # for trials: the same cord with every contact k times as strong
        s0, j["scaled"] = cord.s.copy(), {}
        for k in str(j["scale"]).split(","):
            cord.s = s0 * float(k)
            scaled = exam(brain, j["body"], cord, "sueno", EXAM[:3])
            j["scaled"][k] = {key: round(float(np.mean([r[key] for r in scaled])), 3) for key in ("front", "ahead", "err", "effort", "turned")}
        cord.s = s0
    for key in ("ahead", "front", "err", "effort", "still", "turned"):
        j[key] = float(np.mean([r[key] for r in rows[:3]]))
        j[key + "_unseen"] = float(np.mean([r[key] for r in rows[3:]]))
    rate = fired / len(path) / STEP
    j["wired"], j["room"] = int((cord.s.max(0) > .01).sum()), [round(float(x), 2) for x in cord.w.sum(1)]
    j["firing"], j["rate"] = int((rate > .2).sum()), round(float(rate.mean()), 3)
    j["top"] = [round(float(x), 2) for x in getattr(cord, "top", [])]                                # Full: the largest drive each unit got lately
    j["changed"] = round(float(np.abs(inputs.v - inputs.born).sum() / inputs.born.sum()), 3)          # share of the input strength that moved
    j["sides"] = sides(inputs, cord.w.sum(0))                                                        # at birth, at the end
    j["rooms"] = [round(float(x), 3) for x in np.quantile(inputs.room, [0, .1, .5])] + [int((inputs.room < ROOM * .99).sum())]
    j["drive"] = [round(inputs.drive(), 3), round(inputs.drive(cord.w.sum(0)), 3)]                    # all descending cells; those on the cord
    name = f"{j['wiring']}_{j['rule']}_{j['body']}_{seed}" + (f"_room{j['cap']:g}" if j["cap"] != ROOM else "") + ("_reflex" if j.get("reflex") else "") + ("_full" if j.get("full") else "")
    (OUT / j["name"]).mkdir(parents=True, exist_ok=True)
    np.savez_compressed(OUT / j["name"] / name, s=cord.s, spikes=np.array(keep if keep else [], "u1"), dn=dn, v=inputs.v.astype("f4"),
                        born=inputs.born.astype("f4"), to=inputs.d.astype("i2"), source=inputs.cells[inputs.x].astype("i4"), rate=rate.astype("f4"),
                        room=inputs.room.astype("f4"))
    (OUT / j["name"] / f"{name}.json").write_text(json.dumps(j))
    return j


def parse(name, spec):
    wiring, rule, bod, seeds, *rest = spec.split()
    extra = {k: v if k in ("at", "scale") else float(v) for k, v in (x.split("=") for x in rest)}
    seeds = [int(s) for s in seeds.split(",")]
    return [dict(name=name, wiring=wiring, rule=rule, body=bod, seed=s, other=seeds[(i + 1) % len(seeds)]) | extra for i, s in enumerate(seeds)]


def show(j):
    print(f"{j['wiring']:8s} {j['rule']:9s} {j['body']:6s} room {j['cap']:g} seed {j['seed']:3d}  front {j['front']:.2f} unseen {j['front_unseen']:.2f} | by minutes asleep {j['along']} | "
          f"inputs: {j['changed']:.2f} of the strength moved, one-sidedness at birth and at the end {j['sides']} | descending cells above 0.2 Hz asleep "
          f"{j['firing']}, mean {j['rate']} Hz, wired {j['wired']} | room used {j['room']}, largest drive lately {j['top']} | descending cells' own room: least, tenth, median, how many gave up some {j['rooms']}"
          f" | drive over what the birth contacts would bring: all cells, those on the cord {j['drive']} | ahead {j['ahead']:.2f}, error {j['err']:.0f} deg, effort {j['effort']:.2f}"
          + "".join(f"\n      contacts x{k}: front {v['front']:.2f}, ahead {v['ahead']:.2f}, error {v['err']:.0f} deg, effort {v['effort']:.2f}, turned {v['turned']:.0f} deg/s"
                    for k, v in j.get("scaled", {}).items()), flush=True)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name = time.time(), sys.argv[1]
    jobs = [j for spec in sys.argv[2:] for j in parse(name, spec)]
    ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(life, jobs, chunksize=1):
            show(r)
    print(round(time.time() - t), "s")
