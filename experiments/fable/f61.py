"""F61 · A cord whose cells are born and die: can it leave one body for another?

The cord of F58 keeps what it learns first because a mature cell never changes. For the same reason it should not be able to leave a body:
if the motors answer the other way, its mature cells go on saying what was true of the old body. Here a mature cell can die.

The rule of F09 asks each contact for more or for less. In F58 only the young cell of a unit answers. When the rule asks for less of a
contact than the young cell holds, the rest of the request used to be lost. Here it falls on the mature cells of that unit that hold
that contact, the last to mature first. A mature cell cannot weaken a contact: it keeps the request as a mark on it. When more than half
of what a cell holds is marked, the cell dies and its contacts go with it. Nobody says which cell dies or when.

In an animal the signal that weakens a synapse is also one that kills: proBDNF through p75NTR facilitates long-term depression (Woo et al.
2005, doi 10.1038/nn1510), induces neuronal apoptosis (Teng et al. 2005, doi 10.1523/JNEUROSCI.5123-04.2005) and at a developing
neuromuscular synapse retracts the less active terminal while the mature form stabilises the active one (Je et al. 2012, doi
10.1073/pnas.1207767109). New neurons are culled in a window soon after they are born (Tashiro et al. 2006, doi 10.1038/nature05028): that
is why the last to mature takes the mark first. Chosen by me: the half, and that order.

Without deaths, the mature contact less its marks plus the young contact is the cord of F09 to the last digit (python -m ... prueba).

python -m experiments.fable.f61 prueba
python -m experiments.fable.f61 cambia NAME CORD "SEEDS [minutes=10 then=10]"     CORD: f09 | nace | muere | azar | recambio. Ten minutes asleep in the free
    body, then the two wheels answer the other way and it sleeps ten more. Saved as azucar_libre_inv_SEED in out/fable/f19/NAME
    azar and recambio are controls that need the lives of f61_muere: the same deaths, of cells drawn by lot (azar: at the same moments; recambio: at moments drawn by lot)
python -m experiments.fable.f61 nuevo NAME "SEEDS"                                  the cord of F09 born in the body with the wheels the other way
python -m experiments.fable.f61 vida NAME 0,1 "azucar libre SEEDS fill=20 branches=4"     a life of F58 with the cord that dies (eye by halves)
python -m experiments.fable.f19_caza NAME_caza NAME "azucar libre_inv SEEDS see=1 world=1"
python -m experiments.fable.f61 tabla
"""
import json
import os
import sys

import numpy as np

from experiments.lazo.world import STEP

from . import f19
from .cordon import FAST, FULL, LAST, MARK, ROOM, USUAL
from .f01 import G, ready
from .f06 import own
from .f09 import Late
from .f17 import body
from .f18 import Nest
from .f53 import Staged
from .f58 import Born

HALF = .5                                        # a mature cell dies when more than this part of what it holds is marked
SNAP = round(30 / STEP)                          # steps between two pictures of the cord
INV = ([1, 3], [0, 2])                           # the units that take the body forward, and back, when the wheels answer the other way


class Mortal(Born):
    def __init__(self, cells, units, sign, seed, eta, chain, room, half=HALF):
        super().__init__(cells, units, sign, seed, eta, chain, room)
        self.half, self.mature, self.died, self.deaths = half, [[] for _ in range(units)], np.zeros(units, int), []

    @property
    def s(self):
        return self.old + self.young

    @s.setter
    def s(self, v):
        self.old, self.young = np.array(v, float), np.zeros(np.shape(v))
        if hasattr(self, "mature"):                            # a cord loaded whole: one mature cell per unit
            self.mature = [[[self.old[:, u].copy(), np.zeros_like(self.old[:, u]), 0.]] for u in range(self.old.shape[1])]

    @property
    def marks(self):
        out = np.zeros_like(self.old)
        for u, cells in enumerate(self.mature):
            for w, mark, _ in cells:
                out[:, u] += mark
        return out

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
            for k, n in enumerate(self.chain):                 # the rule of F09, on the young cells
                dw = -self.eta / len(self.chain) * STEP * np.outer(self.m[n - 1], rise)
                dw -= dw.mean(0, keepdims=True)
                y = self.young[k] + dw
                self.young[k] = np.maximum(y, 0)
                for u in np.flatnonzero(y.min(1) < 0):         # what the rule asked to take away and the young cell did not hold
                    need = np.maximum(-y[u], 0)
                    for c in reversed(self.mature[u]):         # falls on the mature cells that hold it, the last to mature first
                        take = np.minimum(need, c[0][k] - c[1][k])
                        c[1][k] += take
                        c[2] += float(take.sum())
                        need -= take
                        if need.max() <= 0:
                            break
            for u, cells in enumerate(self.mature):            # a cell with more than half of what it holds marked dies
                gone = [c for c in cells if c[2] > self.half * c[0].sum()]
                if gone:
                    cells[:] = [c for c in cells if not any(c is g for g in gone)]
                    self.old[:, u] = sum((c[0] for c in cells), np.zeros_like(self.young[:, u]))
                    self.died[u] += len(gone)
                    self.deaths += [(self.clock, int(u))] * len(gone)
            for u in np.flatnonzero(self.young.sum((0, 2)) >= self.room):      # a full cell matures, and the next is born blank
                self.mature[u].append([self.young[:, u].copy(), np.zeros_like(self.young[:, u]), 0.])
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


class Chance(Mortal):
    """control: no mark kills. Cells die when a list says, and the one that dies is a mature cell of that unit drawn by lot"""

    def __init__(self, cells, units, sign, seed, eta, chain, room, plan):
        super().__init__(cells, units, sign, seed, eta, chain, room, 1e9)
        self.plan, self.lot = sorted(plan), np.random.default_rng(70000 + seed)

    def step(self, spikes, learn=True, twitch=True, heard=None, drive=True):
        while learn and self.plan and self.plan[0][0] <= self.clock:
            u = self.plan.pop(0)[1]
            if self.mature[u]:
                self.mature[u].pop(int(self.lot.integers(len(self.mature[u]))))
                self.old[:, u] = sum((c[0] for c in self.mature[u]), np.zeros_like(self.young[:, u]))
                self.died[u] += 1
                self.deaths.append((self.clock, int(u)))
        return super().step(spikes, learn, twitch, heard, drive)


def plan(kind, seed, steps):
    """the deaths of the life of f61_muere with this seed: at the same moments (azar), or as many in each unit at moments drawn by lot over the whole life (recambio)"""
    dead = json.loads((f19.OUT / "f61_muere" / f"azucar_libre_inv_{seed}.json").read_text())["deaths"]
    if kind == "azar":
        return [(round(t / STEP), u) for t, u in dead]
    return [(int(x), u) for x, (t, u) in zip(np.random.default_rng(80000 + seed).integers(0, steps, len(dead)), dead)]


def seen(kind):
    """the same cord, keeping a picture of what every cell sends to every unit twice a minute while it learns"""
    class Seen(kind):
        def step(self, spikes, learn=True, twitch=True, heard=None, drive=True):
            out = super().step(spikes, learn, twitch, heard, drive)
            if learn:
                self.tick = getattr(self, "tick", 0) + 1
                if self.tick % SNAP == 0:
                    self.film = getattr(self, "film", []) + [self.w.astype("f4")]
            return out
    return Seen


CORDS = dict(f09=lambda c, u, s, seed, eta, chain, room: seen(Late)(c, u, s, seed, eta, chain),
             nace=lambda c, u, s, seed, eta, chain, room: seen(Born)(c, u, s, seed, eta, chain, room),
             muere=lambda c, u, s, seed, eta, chain, room: seen(Mortal)(c, u, s, seed, eta, chain, room))


def test(steps=6000, cells=60, units=4, room=.5):
    rng, sign = np.random.default_rng(0), np.where(np.random.default_rng(1).random(cells) < .8, 1., -1.)
    a, b, c = Late(cells, units, sign, 7, .5, (1, 2, 3, 4)), Born(cells, units, sign, 7, .5, (1, 2, 3, 4), .05), Mortal(cells, units, sign, 7, .5, (1, 2, 3, 4), .05, 1e9)
    worst = 0.
    for _ in range(steps):
        n = rng.poisson(.4, cells)
        a.step(n, True, True, None, False)
        worst = max(worst, float(np.abs(b.step(n, True, True, None, True) - c.step(n, True, True, None, True)).max()))
    print("no cell can die: largest difference from the cord of F58 in what the units do", worst, "| cells matured", c.born.tolist())
    print("   mature contact less its marks plus the young contact, against the cord of F09: largest difference", float(np.abs(a.s - (c.old - c.marks + c.young)).max()),
          "| contact: cord of F09", round(float(a.w.sum()), 3), "this cord", round(float(c.w.sum()), 3), "marked", round(float(c.marks.sum()), 3))
    # a body that answers: while a unit twitches, its own cells fire less and the others more; then the body changes and it is the other way
    own_ = np.arange(cells) % units
    for name, make in (("born and dies", lambda: Mortal(cells, units, np.ones(cells), 7, .5, (1, 2, 3, 4), room)), ("born only    ", lambda: Born(cells, units, np.ones(cells), 7, .5, (1, 2, 3, 4), room)),
                       ("cord of F09  ", lambda: Late(cells, units, np.ones(cells), 7, .5, (1, 2, 3, 4)))):
        d, rng, rows = make(), np.random.default_rng(3), []
        for part, way in ((0, 1.), (1, -1.)):
            for i in range(3 * steps):
                on = d.twitch > 0
                rate = 20. * (1 - .8 * way * np.where(on[own_], 1., -1.) * on.any())
                d.step(rng.poisson(np.maximum(rate, 0) * STEP), True, True, None, False)
                if (i + 1) % steps == 0:
                    right = d.w[own_, np.arange(cells)].sum() / max(d.w.sum(), 1e-9)          # of the contact, the part on each cell's own unit
                    rows.append(f"{right:.2f}")
            if part == 0 and hasattr(d, "died"):
                before = int(d.died.sum())
        print(f"{name} | contact on each cell's own unit, by thirds of each body: first body {' '.join(rows[:3])} | second body {' '.join(rows[3:])} | contact {d.w.sum():.1f}"
              + (f" | cells matured {int(d.born.sum())}, died in the first body {before}, in the second {int(d.died.sum()) - before}" if hasattr(d, "died") else f" | cells matured {int(d.born.sum())}" if hasattr(d, "born") else ""))


def push(w, units):
    z = np.load(f19.SETS)
    ask = w @ (z["alone"] * G["sign"][G["dn"]] / FULL)
    return round(float(ask[units[0]].sum() - ask[units[1]].sum()), 3)


def change(j):
    """a life asleep in the free body; then both wheels answer the other way, and nobody tells the cord"""
    j = dict(minutes=10., then=10., eta=.5, fill=20., room=ROOM, arm="azucar", body="libre_inv") | j
    seed, plug, dn = j["seed"], f19.plugs("azucar"), G["dn"]
    b, brain = body("libre"), own(G["net"][0], 3000 + seed)
    if j["cord"] in ("azar", "recambio"):
        cord = seen(Chance)(len(dn), b.units, G["sign"][dn], 3000 + seed, j["eta"], (1, 2, 3, 4), j["room"], plan(j["cord"], seed, round((j["minutes"] + j["then"]) * 60 / STEP)))
    else:
        cord = CORDS[j["cord"]](len(dn), b.units, G["sign"][dn], 3000 + seed, j["eta"], (1, 2, 3, 4), j["room"])
    nest = Nest(5000 + seed)
    f19.live(brain, b, cord, nest, j["minutes"] * 60, True, True, False, plug, j["fill"])
    at = len(cord.film)
    b.strength = -b.strength
    f19.live(brain, b, cord, nest, j["then"] * 60, True, True, False, plug, j["fill"])
    j["push"] = dict(net=push(cord.w, INV), film=[push(w, INV) for w in cord.film], change=at)       # in the new body's sense, all along
    j["contact"] = [round(float(x), 2) for x in cord.w.sum(1)]
    if hasattr(cord, "born"):
        j |= dict(born=cord.born.tolist(), when=[[round(t * STEP, 1), u] for t, u in cord.when])
    if hasattr(cord, "died"):
        j |= dict(died=cord.died.tolist(), deaths=[[round(t * STEP, 1), u] for t, u in cord.deaths], marked=round(float(cord.marks.sum() / max(cord.old.sum(), 1e-9)), 3))
    (f19.OUT / j["name"]).mkdir(parents=True, exist_ok=True)
    np.savez_compressed(f19.OUT / j["name"] / f"azucar_libre_inv_{seed}", s=cord.s, dn=dn, film=np.array(cord.film))
    (f19.OUT / j["name"] / f"azucar_libre_inv_{seed}.json").write_text(json.dumps(j))
    return j


def say(j):
    f, at = j["push"]["film"], j["push"]["change"]
    late = next((f"{(i + 1) * SNAP * STEP / 60:.1f}" for i, x in enumerate(f[at:]) if x > 0), "never")
    print(f"{j['cord']:5s} seed {j['seed']:3d} | hunger's push in the new body's sense: at the change {f[at - 1]:+.2f}, by minute after it {' '.join(f'{x:+.2f}' for x in f[at + 1::2])} | forward again after {late} min"
          f" | contact {j['contact']}" + (f" | matured {j['born']}" if "born" in j else "") + (f", died {j['died']} ({sum(1 for t, u in j['deaths'] if t < j['minutes'] * 60)} before the change), marked {j['marked']:.2f} of the mature contact" if "died" in j else ""), flush=True)


def table(seeds=range(91, 98)):
    O = f19.OUT
    load = lambda name, body, s: json.loads(q.read_text()) if (q := O / name / f"azucar_{body}_{s}.json").exists() else None
    fed = lambda name, body, s: json.loads(q.read_text())["hunt"]["meals"] if (q := O / name / f"azucar_{body}_{s}_see1_world1_speed0_far0.8.json").exists() else None
    row = lambda v, f: " · ".join("-" if x is None else format(x, f) for x in v)
    total = lambda v: sum(x for x in v if x is not None)
    back = {}
    print("the body changes at mid-life (both wheels answer the other way); hunger's push in the new body's sense")
    for cord in ("f09", "nace", "muere", "azar", "recambio"):
        js = [load(f"f61_{cord}", "libre_inv", s) for s in seeds]
        if not any(js):
            continue
        back[cord] = [None if j is None else next(((i + 1) * SNAP * STEP / 60 for i, x in enumerate(j["push"]["film"][j["push"]["change"]:]) if x > 0), np.inf) for j in js]
        meals = [fed(f"f61_{cord}_caza", "libre_inv", s) for s in seeds]
        print(f"{cord:5s} push at the change {row([j and j['push']['film'][j['push']['change'] - 1] for j in js], '+.2f')} | at the end {row([j and j['push']['net'] for j in js], '+.2f')}\n"
              f"      minutes until it is forward again {row(back[cord], '.1f')} | meals in new places, new body {row(meals, 'd')} | total {total(meals)}"
              + ("" if cord == "f09" else f"\n      cells matured {row([j and sum(j['born']) for j in js], 'd')}" + ("" if cord == "nace" else f" | died {row([j and sum(j['died']) for j in js], 'd')}, before the change "
                 f"{row([j and sum(1 for t, u in j['deaths'] if t < j['minutes'] * 60) for j in js], 'd')}")))
    for c in ("azar", "recambio"):
        ok = [i for i in range(len(back["muere"])) if back["muere"][i] is not None and back.get(c, [None] * 7)[i] is not None]
        if ok:
            m, x = (np.array([back[k][i] for i in ok]) for k in ("muere", c))
            print(f"control {c}, of {len(ok)}: within 1 min of the cord that dies by its marks in {int((np.abs(np.where(np.isinf(x), 99, x) - np.where(np.isinf(m), 99, m)) < 1).sum())} | later by 1 min or more in {int((np.where(np.isinf(x), 99, x) - np.where(np.isinf(m), 99, m) >= 1).sum())}")
    ref = [fed("f61_nuevo_caza", "libre_inv", s) for s in seeds]
    print(f"cord of F09 born in the new body: push {row([(j := load('f61_nuevo', 'libre_inv', s)) and j['push']['net'] for s in seeds], '+.2f')} | meals {row(ref, 'd')} | total {total(ref)}")
    ok = [i for i in range(len(back["muere"])) if back["muere"][i] is not None and back["nace"][i] is not None and back["f09"][i] is not None]
    if ok:
        m, n, f = (np.array([back[c][i] for i in ok]) for c in ("muere", "nace", "f09"))
        print(f"of {len(ok)}: born-and-dies forward within 6 min in {int((m <= 6).sum())} | earlier than the cord of F09 in {int((m < f).sum())} (same or earlier {int((m <= f).sum())}) | born-only still backward at the end in "
              f"{sum(1 for i in ok if load('f61_nace', 'libre_inv', list(seeds)[i])['push']['net'] < 0)} | born-only not before minute 8 in {int((n >= 8).sum())} | dies 2 min or more before born-only in {int((n - m >= 2).sum())}"
              f" | born-only within 1 min of the one that dies in {int((n - m < 1).sum())} | dies no earlier than born-only in {int((m >= n).sum())}")
    print("where nothing changes: the cord that is born and dies, beside the cord of F58 and the cord of F09")
    for arm, (new, mid, old) in dict(siempre=("f61_siempre", "f58_siempre", "f22"), ciego_ve=("f61_ciego_ve", "f58_ciego_ve", "f53_ciego_ve"), ve_ciego=("f61_ve_ciego", "f58_ve_ciego", "f53_ve_ciego")).items():
        js = [load(new, "libre", s) for s in seeds]
        print(f"{arm:9s} push {row([j and j['push']['net'] for j in js], '+.2f')} | F58 {row([(j := load(mid, 'libre', s)) and j['push']['net'] for s in seeds], '+.2f')} | F09 {row([(j := load(old, 'libre', s)) and j['push']['net'] for s in seeds], '+.2f')}\n"
              f"          meals in new places {row(a := [fed(new + '_caza', 'libre', s) for s in seeds], 'd')} total {total(a)} | F58 {total([fed(mid + '_caza', 'libre', s) for s in seeds])} | F09 {total([fed(old + '_caza', 'libre', s) for s in seeds])}\n"
              f"          cells matured {row([j and sum(j['born']) for j in js], 'd')} | died {row([j and sum(j['died']) for j in js], 'd')} | marked {row([j and j['marked'] for j in js], '.2f')} of the mature contact")
    for lab, (a, b) in (("born and dies", ("f61_ciego_ve", "f61_ve_ciego")), ("cord of F58 ", ("f58_ciego_ve", "f58_ve_ciego")), ("cord of F09 ", ("f53_ciego_ve", "f53_ve_ciego"))):
        x, y = ([j["push"]["net"] for s in seeds if (j := load(n, "libre", s))] for n in (a, b))
        if len(x) == len(y) and x:
            print(f"order, {lab}: closed->open over open->closed, ratio of mean pushes {np.mean(x) / np.mean(y):.2f} | open->closed higher in {sum(1 for p, q in zip(x, y) if q > p)} of {len(x)}")


if __name__ == "__main__":
    if sys.argv[1] == "prueba":
        test()
        sys.exit()
    if sys.argv[1] == "tabla":
        table()
        sys.exit()
    os.environ.setdefault("MUJOCO_GL", "egl")
    ready([0])
    if sys.argv[1] == "cambia":
        name, cord, (seeds, *rest) = sys.argv[2], sys.argv[3], sys.argv[4].split()
        for s in seeds.split(","):
            say(change(dict(name=name, cord=cord, seed=int(s)) | {k: float(v) for k, v in (x.split("=") for x in rest)}))
    elif sys.argv[1] == "nuevo":
        f19.UNITS["libre_inv"] = INV
        for s in sys.argv[3].split(","):
            f19.show(f19.life(dict(name=sys.argv[2], arm="azucar", body="libre_inv", seed=int(s), fill=20., branches=4)))
    elif sys.argv[1] == "vida":
        name, (a, b), made = sys.argv[2], (float(x) for x in sys.argv[3].split(",")), []

        def cord(cells, units, sign, seed, eta, chain):
            made.append(Mortal(cells, units, sign, seed, eta, chain, ROOM))
            return made[-1]

        f19.Late = cord
        for spec in sys.argv[4:]:
            arm, bod, seeds, *rest = spec.split()
            for s in seeds.split(","):
                j = dict(name=name, arm=arm, body=bod, seed=int(s)) | {k: float(v) for k, v in (x.split("=") for x in rest)}
                half = round(j.get("minutes", 10.) * 60 / STEP / 2)
                f19.own = lambda net, seed: Staged(own(net, seed), [(half, a), (2 * half, b)], 1., len(G["lc"]))
                r, c = f19.life(j), made[-1]
                r |= dict(eye=[a, b], born=c.born.tolist(), when=[[round(t * STEP, 1), u] for t, u in c.when], died=c.died.tolist(), deaths=[[round(t * STEP, 1), u] for t, u in c.deaths],
                          marked=round(float(c.marks.sum() / max(c.old.sum(), 1e-9)), 3))
                (f19.OUT / name / f"{arm}_{bod}_{s}.json").write_text(json.dumps(r))
                f19.show(r)
                print(f"      cells matured by unit {r['born']}, died {r['died']} | marked {r['marked']:.2f} of the mature contact", flush=True)
