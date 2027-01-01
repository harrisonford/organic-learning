"""F08 (trial code, not an experiment yet) · How hard to push: the cord finds the strength of its contacts for the body it has.

The cord of F03 is told how much input a motor unit can hold (ROOM). That number is mine, and it is the loop's gain: in a body with weak
wheels the same number tracks badly. Here nothing is told. Two things move a unit's contacts:

  twitches   as before: after a unit twitches, a cell that fires more loses its contact there and gains on the other units. This is the
             only thing that makes contact, asleep or awake.
  a bill     awake, a unit acts because cells drive it. If right after that act a cell fires that has no contact on the unit (the cell
             its own twitch would fire: the act went too far), what the twitch rule would have taken from that cell is taken from the
             contacts that had just driven the unit, each by its share of the drive. A twitch nobody drove, so nobody pays for it.

"No contact on the unit": less than the cell's mean contact over the units. Only excitatory cells count, as bills and as payers.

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

from .cordon import FULL, MARK
from .f01 import EXAM, G, body, exam, live, ready
from .f03 import Shared, still
from .f06 import own, sleep          # f06 also adds the body `flojo`

OUT = Path("out/fable/f08")
KEYS = ("front", "ahead", "err", "effort", "turned")


class Edge(Shared):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.did, self.x, self.bill, self.paid = np.zeros(self.s.shape[0]), np.zeros(self.s.shape[1]), False, np.zeros(self.s.shape[0])

    def step(self, spikes, learn=True, twitch=True, heard=None, drive=True):
        usual = self.usual.copy()
        out = super().step(spikes, learn, twitch, heard, drive)
        w, plus = self.w, self.sign > 0
        if learn and drive and self.bill:
            rise = np.maximum(self.now - usual, 0) / FULL * plus
            none = w < w.mean(0, keepdims=True) + 1e-12                      # the cell has no contact to speak of on this unit
            owed = self.eta * STEP * self.did * (none * rise).sum(1)
            part = w * (self.x * plus)                                       # who had just driven the unit, and how much
            total = part.sum(1)
            ok = (total > 1e-9) & (owed > 0)
            self.s[ok] = np.where(w[ok] > 0, np.maximum(self.s[ok] - owed[ok, None] * part[ok] / total[ok, None], 0), self.s[ok])
            self.paid[ok] += owed[ok]
        self.did += (np.clip(w @ (self.now * self.sign / FULL), 0, 1) * drive - self.did) * STEP / MARK
        self.x += (self.now / FULL - self.x) * STEP / MARK
        return out


def brief(rows, part=slice(0, 3)):
    return {k: round(float(np.mean([r[k] for r in rows[part]])), 3) for k in KEYS}


def test(brain, j, cord):
    hold = {k: getattr(cord, k).copy() for k in ("now", "usual", "mark", "left", "twitch", "did", "x")}
    rows = exam(brain, j["body"], cord, "sueno", EXAM[:3])
    for k, v in hold.items():
        setattr(cord, k, v)
    brain.rest()
    cord.did[:], cord.x[:] = 0, 0
    return brief(rows)


def life(job):
    j = dict(nest=5., awake=15., start=1., bill=1., eta=.5, scale="") | job
    dn, seed, bd = G["dn"], j["seed"], body(j["body"])
    brain = own(G["net"][0], 3000 + seed)
    cord = Edge(len(dn), bd.units, G["sign"][dn], 3000 + seed, j["eta"], 1e9)
    sleep(brain, bd, cord, still(5000 + seed, j["nest"] * 60))
    j["room_nest"], j["after_nest"] = [round(float(x), 2) for x in cord.w.sum(1)], test(brain, j, cord)
    cord.s *= j["start"]
    cord.bill, j["along"] = bool(j["bill"]), []
    path, per = l02.path(6000 + seed, j["awake"] * 60), round(60 / STEP)
    for k in range(0, len(path), per):
        paid = cord.paid.copy()
        err, cmd, _ = live(brain, bd, cord, path[k:k + per], True, True)
        e = np.abs(err)
        j["along"].append(dict(front=round(float((e < 60).mean()), 2), err=round(float(np.median(e)), 1), effort=round(float(np.abs(cmd / bd.top).mean()), 3),
                               room=[round(float(x), 2) for x in cord.w.sum(1)], paid=[round(float(x), 3) for x in cord.paid - paid]))
    j["room"], j["wired"], j["end"] = [round(float(x), 2) for x in cord.w.sum(1)], int((cord.s.max(0) > .01).sum()), test(brain, j, cord)
    j["scaled"] = {}
    for k in [x for x in str(j["scale"]).split(",") if x]:
        s0 = cord.s.copy()
        cord.s = s0 * float(k)
        j["scaled"][k] = test(brain, j, cord)
        cord.s = s0
    name = f"{j['body']}_{seed}_start{j['start']:g}" + ("" if j["bill"] else "_nobill")
    (OUT / j["name"]).mkdir(parents=True, exist_ok=True)
    np.savez_compressed(OUT / j["name"] / name, s=cord.s, dn=dn)
    (OUT / j["name"] / f"{name}.json").write_text(json.dumps(j))
    return j


def parse(name, spec):
    bod, seeds, *rest = spec.split()
    extra = {k: v if k == "scale" else float(v) for k, v in (x.split("=") for x in rest)}
    return [dict(name=name, body=bod, seed=int(s)) | extra for s in seeds.split(",")]


def show(j):
    say = lambda v: f"front {v['front']:.2f}, ahead {v['ahead']:.2f}, error {v['err']:.0f} deg, effort {v['effort']:.2f}, turned {v['turned']:.0f} deg/s"
    mean = lambda r: round(float(np.mean(r)), 2)
    print(f"{j['body']:6s} seed {j['seed']:3d} born x{j['start']:g} {'with' if j['bill'] else 'no'} bill | after the nest: contact {mean(j['room_nest'])}, {say(j['after_nest'])}\n"
          f"      awake, by minute: contact {[mean(a['room']) for a in j['along']]}\n"
          f"      awake, by minute: in front {[a['front'] for a in j['along']]}\n"
          f"      awake, by minute: paid {[mean(a['paid']) for a in j['along']]}\n"
          f"      at the end: contact {j['room']}, wired {j['wired']}, {say(j['end'])}"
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
