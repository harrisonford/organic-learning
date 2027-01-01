"""F04: how much of the connectome does the rule need to take a body? The cord, the nest and the rule are those of F03 (f03.Shared, still world).
What changes is what the brain is, what the cord may hear, or the body.

wiring  entero       the fly, whole
        rala50 ...   each contact kept with that chance (per cent) and all strengths divided by it: a map known in part
        tipo         every cell still talks to the same types on the same side, but to any cell of that type: individuals forgotten
        clase        the same with classes (49 named in FlyWire; where none is named, the super class)
        super        the same with the ten super classes (optic, central, descending ...): a map of regions
        tipo-ciego   as tipo, left and right forgotten too
        r4901 ...    R38: only how many contacts each cell gives and gets is kept, at three times the strength (as F01 and L03)
hears   all          the cord may take contacts from any descending cell
        sin5         not from the five types of the hand-made interface (Yang et al. 2024)
        solo5        only from them
        sin10 ...    not from the cells that the lives of F03 wired most (needs out/fable/f03/f03)
body    any of f01.BODY and f03, or sorteoK: a body drawn by lot (which motors, each one's direction, strength and delay)

python -m experiments.fable.f04 NAME "WIRING HEARS BODY SEEDS [minutes=5 at=1,2,3]" ...      results in out/fable/f04/NAME. One wiring per call.
"""
import glob
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from experiments.lazo.brain import Spikes
from experiments.lazo.l02 import READ
from experiments.lazo.world import STEP

from .f01 import BODY, EXAM, G, body, exam, live, ready
from .f03 import OUT as F03, Shared, front, still

OUT = Path("out/fable/f04")
LOT = 12                                         # bodies drawn by lot


def lot(k):
    """body k: one of the three frames, each motor with its own direction, strength (0.3 to 1 of full) and the same delay (0 to 100 ms)"""
    rng = np.random.default_rng(9000 + k)
    kind = ("eje", "torre", "ambos")[rng.integers(3)]
    motors = dict(eje=2, torre=1, ambos=3)[kind]
    return dict(kind=kind, strength=tuple(float(x) for x in np.round(rng.choice([-1, 1], motors) * rng.uniform(.3, 1., motors), 2)), lag=int(rng.integers(6)))


BODY.update({f"sorteo{k}": lot(k) for k in range(1, LOT + 1)})


def thin(m, keep, seed):
    """each contact kept with chance keep. The caller divides the strength by keep."""
    rng = np.random.default_rng(seed)
    m = m.copy()
    m.data = (np.sign(m.data) * rng.binomial(np.abs(m.data).astype(int), keep)).astype(m.data.dtype)
    m.eliminate_zeros()
    return m


def mixed(m, label, seed):
    """every contact goes to a cell drawn among those with the label of the cell it went to. A cell keeps how much it gives to each label,
    and each cell keeps how many contacts come to it."""
    rng = np.random.default_rng(seed)
    lab = label[m.indices]
    m = m.copy()
    a, b = np.argsort(lab, kind="stable"), np.lexsort((rng.random(len(lab)), lab))
    m.indices[a] = m.indices[b]
    return m


def labels(f, how):
    side = f.side
    kind = f.cells.super_class.fillna("").to_numpy(str)
    typ = np.where(f.type != "", f.type, f.cells.hemibrain_type.fillna("").to_numpy(str))
    typ = np.where(typ != "", typ, np.char.add("cell ", np.arange(f.n).astype(str)))        # a cell with no type stands alone
    cls = f.cells.cell_class.fillna("").to_numpy(str)
    name = dict(tipo=typ, clase=np.where(cls != "", cls, kind), super=kind)[how.replace("-ciego", "")]
    return np.unique(name if how.endswith("-ciego") else np.char.add(np.char.add(name, "|"), side), return_inverse=True)[1]


def wire(how):
    f = G["fly"]
    if how == "entero":
        return G["net"][0]
    if how.startswith("rala"):
        keep = int(how[4:]) / 100
        net = Spikes(thin(f.graph(), keep, 40))
        net.w /= np.float32(keep)
    elif how.startswith("r"):
        net = Spikes(f.graph(int(how[1:])))
        net.w *= np.float32(3)
    else:
        net = Spikes(mixed(f.graph(), labels(f, how), 40))
    return net


def most(k):
    """the k descending cells that the seven lives of F03 wired most (sum of what they give to all units, mean of the lives)"""
    files = sorted(glob.glob(str(F03 / "f03" / "repartida_quieto_eje_2?.npz")))
    assert len(files) == 7, "F03's first arm is needed for this"
    return np.argsort(-np.mean([np.maximum(np.load(p)["s"], 0).sum(0) for p in files], 0))[:k]


def hearing(how):
    f, dn = G["fly"], G["dn"]
    five = np.isin(f.type[dn], list(READ))
    if how == "all":
        return np.ones(len(dn), bool)
    if how in ("sin5", "solo5"):
        return ~five if how == "sin5" else five
    out = np.ones(len(dn), bool)
    out[most(int(how[3:]))] = False
    return out


class Deaf(Shared):
    """the cord of F03 with some descending cells it cannot hear: no contact from them, and they move nothing"""
    hears = None

    def step(self, spikes, *a, **k):
        return super().step(spikes * self.hears, *a, **k)


def life(job):
    j = dict(minutes=5., at="1,2,3", eta=.5) | job
    dn, seed = G["dn"], j["seed"]
    brain = G["net"][j["wiring"]].twin(3000 + seed)
    cord = Deaf(len(dn), body(j["body"]).units, G["sign"][dn], 3000 + seed, j["eta"])
    cord.hears = G["hears"][j["hears"]]
    per, keep, along, k, rows = round(60 / STEP), ([], []), {}, 0, None
    path = still(5000 + seed, j["minutes"] * 60)
    bd = body(j["body"])
    for stop in sorted({round(float(m) * per) for m in str(j["at"]).split(",") if m and 0 < float(m) * per < len(path)} | {len(path)}):
        live(brain, bd, cord, path[k:stop], True, True, keep=keep, drive=False)
        k, hold = stop, (cord.now.copy(), cord.usual.copy(), cord.mark.copy(), cord.left.copy(), cord.twitch.copy())
        rows = exam(brain, j["body"], cord, "sueno", EXAM if stop == len(path) else EXAM[:3])
        cord.now, cord.usual, cord.mark, cord.left, cord.twitch = hold
        brain.rest()
        along[round(stop / per, 2)] = front(rows)
    spikes = np.array(keep[0], "u1")
    j["along"], j["exam"] = along, rows
    for key in ("ahead", "front", "err", "effort", "still", "turned"):
        j[key] = float(np.mean([r[key] for r in rows[:3]]))
        j[key + "_unseen"] = float(np.mean([r[key] for r in rows[3:]]))
    rate = spikes.mean(0) / STEP                                                     # Hz of each descending cell while asleep
    j["wired"], j["room"] = int((cord.s.max(0) > .01).sum()), [round(float(x), 2) for x in cord.w.sum(1)]
    j["firing"], j["rate"] = int((rate > .2).sum()), round(float(rate.mean()), 3)    # cells above 0.2 Hz, and the mean of all 1,303
    name = f"{j['wiring']}_{j['hears']}_{j['body']}_{seed}"
    (OUT / j["name"]).mkdir(parents=True, exist_ok=True)
    np.savez_compressed(OUT / j["name"] / name, s=cord.s, spikes=spikes, twitch=np.array(keep[1], bool), dn=dn, hears=cord.hears)
    (OUT / j["name"] / f"{name}.json").write_text(json.dumps(j))
    return j


def parse(name, spec):
    wiring, hears, bod, seeds, *rest = spec.split()
    extra = {k: v if k == "at" else float(v) for k, v in (x.split("=") for x in rest)}
    return [dict(name=name, wiring=wiring, hears=hears, body=bod, seed=int(s)) | extra for s in seeds.split(",")]


def show(j):
    print(f"{j['wiring']:10s} {j['hears']:6s} {j['body']:9s} seed {j['seed']:3d}  front {j['front']:.2f} ahead {j['ahead']:.2f} still {j['still']:.2f} | each path "
          f"{[round(r['front'], 2) for r in j['exam']]} | room used {j['room']} | by minutes asleep {j['along']} | descending cells above 0.2 Hz asleep "
          f"{j['firing']}, mean {j['rate']} Hz, wired {j['wired']}", flush=True)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name = time.time(), sys.argv[1]
    jobs = [j for spec in sys.argv[2:] for j in parse(name, spec)]
    assert len({j["wiring"] for j in jobs}) == 1, "one wiring per call: each is a whole brain in memory"
    ready([0])
    G["net"][jobs[0]["wiring"]] = wire(jobs[0]["wiring"])
    G["hears"] = {h: hearing(h) for h in {j["hears"] for j in jobs}}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(life, jobs, chunksize=1):
            show(r)
    print(round(time.time() - t), "s")
