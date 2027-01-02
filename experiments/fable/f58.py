"""F58 · A cord born little by little: a unit's young cell stops changing when it is full, and what comes next goes to a new one.

The cord of F09 exists whole from the first step and never matures: any lesson can be undone by the next (F53, F56). Here each motor
unit takes its input through premotor cells that are born one after another. A unit has one young cell at a time. The young cell is the
cord of F09 on that unit (four branches that remember a twitch for different lengths of time, the same rule, nothing else). When the
contact it holds reaches ROOM (the number of F01: the input a unit's cell can hold) it matures: its contacts stop changing for good.
The input that goes on arriving finds no young cell to take it and a new one is born, blank. What a descending cell sends to a unit is
the sum over that unit's cells. Nobody says when a cell is born or how many there will be: the life decides.

Sources (abstracts, according to PubMed): a young motoneuron's dendrites grow until they receive enough input and stop (Tripodi et al.
2008, doi 10.1371/journal.pbio.0060260); once silent synapses are consolidated by experience the critical period ends (Huang et al.
2015, doi 10.1073/pnas.1506488112); in the adult zebrafish cord, use calls the birth of new cells (Chang et al. 2021,
doi 10.1038/s41467-021-25052-1). No cell dies here: they are born one at a time and none is in excess.

With ROOM out of reach the cord is the cord of F09, step by step (python -m experiments.fable.f58 igual).

python -m experiments.fable.f58 NAME ROOM "0,1" "azucar libre SEEDS fill=20 branches=4" ...    the eye x0 the first half of the nest, x1 the second
        ("1,1": the eye open all along). Results in out/fable/f19/NAME, with the births of each unit
"""
import json
import os
import sys

import numpy as np

from experiments.lazo.world import STEP

from . import f19
from .cordon import FAST, FULL, LAST, MARK, USUAL
from .f01 import G, ready
from .f06 import own
from .f09 import Late
from .f53 import Staged


class Born(Late):
    def __init__(self, cells, units, sign, seed, eta, chain, room):
        super().__init__(cells, units, sign, seed, eta, chain)
        self.room, self.born, self.when, self.clock = room, np.zeros(units, int), [], 0

    @property
    def s(self):                                               # all the contact: the mature cells' and the young one's
        return self.old + self.young

    @s.setter
    def s(self, v):
        self.old, self.young = np.array(v, float), np.zeros(np.shape(v))

    def step(self, spikes, learn=True, twitch=True, heard=None, drive=True):
        self.now += (spikes / STEP - self.now) * STEP / FAST
        told = self.now
        if twitch:
            start = (self.left <= 0) & (self.rng.random(len(self.left)) < STEP / self.every)
            self.left[start] = round(LAST / STEP)
        self.twitch = np.where(self.left > 0, self.size, 0.) if twitch else np.zeros_like(self.twitch)
        self.left -= self.left > 0
        if learn:
            rise = (told - self.usual) / FULL * self.sign
            for k, n in enumerate(self.chain):                 # the rule of F09, on the young cells only
                dw = -self.eta / len(self.chain) * STEP * np.outer(self.m[n - 1], rise)
                dw -= dw.mean(0, keepdims=True)
                self.young[k] = np.maximum(self.young[k] + dw, 0)
            for u in np.flatnonzero(self.young.sum((0, 2)) >= self.room):      # a full cell matures, and the next is born blank
                self.old[:, u] += self.young[:, u]
                self.young[:, u] = 0
                self.born[u] += 1
                self.when.append((self.clock, int(u)))
            self.clock += 1
        self.usual += (told - self.usual) * STEP / USUAL
        for n in range(len(self.m) - 1, 0, -1):
            self.m[n] += (self.m[n - 1] - self.m[n]) * STEP / MARK
        self.m[0] += (self.twitch - self.m[0]) * STEP / MARK
        return np.maximum(0, (self.w @ (self.now * self.sign / FULL) if drive else 0.) + self.twitch)


def same(steps=3000, cells=60, units=4):
    """with ROOM out of reach, is it the cord of F09 step by step?"""
    rng, sign = np.random.default_rng(0), np.where(np.random.default_rng(1).random(cells) < .8, 1., -1.)
    a, b = Late(cells, units, sign, 7, .5, (1, 2, 3, 4)), Born(cells, units, sign, 7, .5, (1, 2, 3, 4), 1e9)
    worst = 0.
    for _ in range(steps):
        n = rng.poisson(.4, cells)
        worst = max(worst, float(np.abs(a.step(n, True, True, None, True) - b.step(n, True, True, None, True)).max()))
    print("largest difference in what the units do:", worst, "| in the contacts:", float(np.abs(a.s - b.s).max()), "| contact held:", round(float(a.w.sum()), 3))
    c = Born(cells, units, sign, 7, .5, (1, 2, 3, 4), .05)
    for _ in range(steps):
        c.step(rng.poisson(.4, cells), True, True, None, False)
    print("with a small ROOM: cells matured by unit", c.born.tolist(), "| contact, mature and young:", round(float(c.old.sum()), 3), round(float(c.young.sum()), 3), "| largest young cell", round(float(c.young.sum((0, 2)).max()), 3))


if __name__ == "__main__":
    if sys.argv[1] == "igual":
        same()
        sys.exit()
    os.environ.setdefault("MUJOCO_GL", "egl")
    name, room, (a, b) = sys.argv[1], float(sys.argv[2]), (float(x) for x in sys.argv[3].split(","))
    ready([0])
    made = []

    def cord(cells, units, sign, seed, eta, chain):
        made.append(Born(cells, units, sign, seed, eta, chain, room))
        return made[-1]

    f19.Late = cord
    for spec in sys.argv[4:]:
        arm, bod, seeds, *rest = spec.split()
        for s in seeds.split(","):
            j = dict(name=name, arm=arm, body=bod, seed=int(s)) | {k: float(v) for k, v in (x.split("=") for x in rest)}
            half = round(j.get("minutes", 10.) * 60 / STEP / 2)
            f19.own = lambda net, seed: Staged(own(net, seed), [(half, a), (2 * half, b)], 1., len(G["lc"]))
            r, c = f19.life(j), made[-1]
            r |= dict(room=room, eye=[a, b], born=c.born.tolist(), when=[[round(t * STEP, 1), u] for t, u in c.when],
                      mature=[round(float(x), 2) for x in c.old.sum((0, 2))], young=[round(float(x), 2) for x in c.young.sum((0, 2))])
            (f19.OUT / name / f"{arm}_{bod}_{s}.json").write_text(json.dumps(r))
            f19.show(r)
            first = [sum(1 for t, u in c.when if u == k and t < half) for k in range(len(c.born))]
            print(f"      cells matured by unit {r['born']} (in the first half {first}) | contact in mature cells {r['mature']}, in the young one {r['young']}", flush=True)
