"""F08 (trial code, not an experiment yet) · How hard to push: the cord finds the strength of its contacts for the body it has.

The cord of F03 is told how much input a motor unit can hold (ROOM). That number is mine, and it is the loop's gain: in a body with weak
wheels the same number tracks badly. Here nothing is told. Two things move a unit's contacts:

  twitches   as before: after a unit twitches, a cell that fires more loses its contact there and gains on the other units. This is the
             only thing that makes contact, asleep or awake.
  a bill     awake, a unit acts because cells drive it. If right after that act a cell fires that the unit's own twitch would fire (the
             act went too far), what the twitch rule would have taken from that cell is taken from the contacts that had just driven
             the unit, each by its share of the drive. A twitch nobody drove, so nobody pays for it.

Which cells bill a unit, two ways tried: bill=1, those with no contact on it (less than the cell's mean contact over the units);
bill=2, those that have fired after its twitches more than after the average unit's, over the life. Only excitatory cells count, as
bills and as payers. bill=3 is a control: billed as in 1, and every contact of the unit pays by its size, whether it drove the act or not.

The fly does this in tethered flight: it compares its own torque pulses with what it sees move and "adjusts its internal gain so as to keep
the total gain constant" (Wolf and Heisenberg 1990, doi 10.1007/BF00188119).

A life: NEST minutes asleep in the still nest (twitches, nothing sent to the motors), then every contact is multiplied by START (to set the
cord above or below where it should settle), then AWAKE minutes following the moving dot with twitches going on.

python -m experiments.fable.f08 NAME "BODY SEEDS [nest=5 awake=15 start=1 bill=1 scale=.5,2]" ...       results in out/fable/f08/NAME
"""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from experiments.lazo import l02
from experiments.lazo.world import STEP

from .cordon import FAST, FULL, LAST, MARK, USUAL
from .f01 import EXAM, G, body, exam, live, ready
from .f03 import Shared, still
from .f06 import own, sleep          # f06 also adds the body `flojo`

OUT = Path("out/fable/f08")
KEYS = ("front", "ahead", "err", "effort", "turned")


class Edge(Shared):
    """delays: how many kinds of descending cell there are by the time their contacts look back after a twitch. Kind 0 is the cord of
    F03 (a mark that fades in MARK); each next kind looks MARK later (the mark of the one before, passed on). 1: all as in F03."""
    def __init__(self, *a, delays=1, **k):
        super().__init__(*a, **k)
        units, cells = self.s.shape
        self.did, self.x, self.bill, self.paid = np.zeros(units), np.zeros(cells), False, np.zeros(units)
        self.m, self.kind = np.zeros((int(delays), units)), np.random.default_rng(90 + cells).integers(0, int(delays), cells)
        self.known = np.zeros((units, cells))                    # how much each cell has fired after each unit's twitches, over the life

    def step(self, spikes, learn=True, twitch=True, heard=None, drive=True):
        assert heard is None
        self.now += (spikes / STEP - self.now) * STEP / FAST
        if twitch:
            start = (self.left <= 0) & (self.rng.random(len(self.left)) < STEP / self.every)
            self.left[start] = round(LAST / STEP)
        self.twitch = np.where(self.left > 0, self.size, 0.) if twitch else np.zeros_like(self.twitch)
        self.left -= self.left > 0
        plus = self.sign > 0
        if learn:
            rise = (self.now - self.usual) / FULL
            mark = self.m[self.kind].T
            self.known += STEP * mark * np.maximum(rise, 0)
            dw = -self.eta * STEP * mark * (rise * self.sign)
            dw -= dw.mean(0, keepdims=True)
            self.s = np.maximum(self.s + dw, -self.depth)
            if drive and self.bill:
                w = self.w
                if self.bill == 2:                                           # the cell is one that this unit's own twitches fire
                    none = self.known > self.known.mean(0, keepdims=True) * (1 + 1e-9)
                else:                                                        # the cell has no contact to speak of on this unit
                    none = w < w.mean(0, keepdims=True) + 1e-12
                owed = self.eta * STEP * self.did * (none * (np.maximum(rise, 0) * plus)).sum(1)
                part = w * (plus if self.bill == 3 else self.x * plus)       # who had just driven the unit, and how much (3: all alike)
                total = part.sum(1)
                ok = (total > 1e-9) & (owed > 0)
                self.s[ok] = np.where(w[ok] > 0, np.maximum(self.s[ok] - owed[ok, None] * part[ok] / total[ok, None], 0), self.s[ok])
                self.paid[ok] += owed[ok]
        self.usual += (self.now - self.usual) * STEP / USUAL
        self.mark += (self.twitch - self.mark) * STEP / MARK
        for k in range(len(self.m) - 1, 0, -1):
            self.m[k] += (self.m[k - 1] - self.m[k]) * STEP / MARK
        self.m[0] += (self.twitch - self.m[0]) * STEP / MARK
        d = self.w @ (self.now * self.sign / FULL)
        self.did += (np.clip(d, 0, 1) * drive - self.did) * STEP / MARK
        self.x += (self.now / FULL - self.x) * STEP / MARK
        return np.maximum(0, (d if drive else 0.) + self.twitch)


def brief(rows, part=slice(0, 3)):
    return {k: round(float(np.mean([r[k] for r in rows[part]])), 3) for k in KEYS}


def test(brain, j, cord):
    hold = {k: getattr(cord, k).copy() for k in ("now", "usual", "mark", "left", "twitch", "did", "x", "m")}
    cord.m[:] = 0
    rows = exam(brain, j["body"], cord, "sueno", EXAM[:3])
    for k, v in hold.items():
        setattr(cord, k, v)
    brain.rest()
    cord.did[:], cord.x[:] = 0, 0
    return brief(rows)


def life(job):
    j = dict(nest=5., awake=15., start=1., bill=1., eta=.5, scale="", delays=1.) | job
    dn, seed, bd = G["dn"], j["seed"], body(j["body"])
    brain = own(G["net"][0], 3000 + seed)
    cord = Edge(len(dn), bd.units, G["sign"][dn], 3000 + seed, j["eta"], 1e9, delays=j["delays"])
    sleep(brain, bd, cord, still(5000 + seed, j["nest"] * 60))
    j["room_nest"], j["after_nest"] = [round(float(x), 2) for x in cord.w.sum(1)], test(brain, j, cord)
    cord.s *= j["start"]
    cord.bill, j["along"] = int(j["bill"]), []
    path, per = l02.path(6000 + seed, j["awake"] * 60) if j["awake"] else [], round(60 / STEP)
    for k in range(0, len(path), per):
        paid = cord.paid.copy()
        err, cmd, _ = live(brain, bd, cord, path[k:k + per], True, True)
        e = np.abs(err)
        j["along"].append(dict(front=round(float((e < 60).mean()), 2), err=round(float(np.median(e)), 1), effort=round(float(np.abs(cmd / bd.top).mean()), 3),
                               room=[round(float(x), 2) for x in cord.w.sum(1)], paid=[round(float(x), 3) for x in cord.paid - paid]))
    j["room"], j["wired"], j["end"] = [round(float(x), 2) for x in cord.w.sum(1)], int((cord.s.max(0) > .01).sum()), test(brain, j, cord) if j["awake"] else j["after_nest"]
    j["kinds"] = [round(float(cord.w[:, cord.kind == k].sum() / max(cord.w.sum(), 1e-12)), 2) for k in range(len(cord.m))]       # share of the contact held by each kind
    j["scaled"] = {}
    for k in [x for x in str(j["scale"]).split(",") if x]:
        s0 = cord.s.copy()
        cord.s = s0 * float(k)
        j["scaled"][k] = test(brain, j, cord)
        cord.s = s0
    name = f"{j['body']}_{seed}_start{j['start']:g}" + {0: "_nobill", 1: "", 2: "_bill2", 3: "_bill3"}[int(j["bill"])] + (f"_delays{j['delays']:g}" if j["delays"] > 1 else "")
    (OUT / j["name"]).mkdir(parents=True, exist_ok=True)
    np.savez_compressed(OUT / j["name"] / name, s=cord.s, dn=dn, kind=cord.kind)
    (OUT / j["name"] / f"{name}.json").write_text(json.dumps(j))
    return j


def parse(name, spec):
    bod, seeds, *rest = spec.split()
    extra = {k: v if k == "scale" else float(v) for k, v in (x.split("=") for x in rest)}
    return [dict(name=name, body=bod, seed=int(s)) | extra for s in seeds.split(",")]


def show(j):
    say = lambda v: f"front {v['front']:.2f}, ahead {v['ahead']:.2f}, error {v['err']:.0f} deg, effort {v['effort']:.2f}, turned {v['turned']:.0f} deg/s"
    mean = lambda r: round(float(np.mean(r)), 2)
    print(f"{j['body']:6s} seed {j['seed']:3d} born x{j['start']:g} bill {j['bill']:g} | after the nest: contact {mean(j['room_nest'])}, {say(j['after_nest'])}\n"
          f"      awake, by minute: contact {[mean(a['room']) for a in j['along']]}\n"
          f"      awake, by minute: in front {[a['front'] for a in j['along']]}\n"
          f"      awake, by minute: paid {[mean(a['paid']) for a in j['along']]}\n"
          f"      at the end: contact {j['room']}, wired {j['wired']}, share of the contact by kind of cell {j['kinds']}, {say(j['end'])}"
          + "".join(f"\n      the same cord x{k}: {say(v)}" for k, v in j["scaled"].items()), flush=True)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name = time.time(), sys.argv[1]
    jobs = [j for spec in sys.argv[2:] for j in parse(name, spec)]
    ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(life, jobs, chunksize=1):
            show(r)
    print(round(time.time() - t), "s")
