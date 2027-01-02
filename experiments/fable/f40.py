"""F40 · Does a push help at the entrance of a sense and not further in? The sated runs of F38 with the same steady bias on two groups.
Nothing learns. Pushing cells by programme is a bench control. The arm was proposed by the ideas line (its H15).

In F38 a bias on 79 cells of the eye's path that hunger alone does not fire made the sated robot follow the ball as hunger does, and the
same bias on the cells hunger shares with the eye made it follow worse. The ideas line found what tells the two groups apart: the first
receives 9,121 direct contacts from LC10a, the second 5.

  still      F38's pool: cells fired over 5 Hz by the eye alone (LC10a of either side, 100 Hz) and not by hunger alone; not output cells
  entrada    those of the pool that receive any direct contact from an LC10a cell
  adentro    those of the pool that receive none; as many as entrada, drawn by lot (rng 40). If the pool holds fewer of one kind than of
             the other, both groups have the smaller number, the larger drawn by lot
  bias       F38's, the same for every cell

python -m experiments.fable.f40 banco          finds the groups (out/fable/sentidos/f40_empuje.npz) and how much of each group's firing
                                               under the bias is there without the eye (F38's two groups too)
python -m experiments.fable.f40 NAME "SEEDS push=2 on=entrada speed=60 source=f22" ...        runs in out/fable/f19/NAME
python -m experiments.fable.f40 tabla
"""
import json
import multiprocessing as mp
import os
import sys
import time

import numpy as np

from . import f26, f38
from .dulce import LEAST
from .f01 import G, ready
from .f06 import own
from .f19 import OUT, WALK

SETS = "out/fable/sentidos/f40_empuje.npz"
ARMS = (("entrance, bias", "f40_entrada", "entrada"), ("inside, bias", "f40_adentro", "adentro"))
NONE = (np.zeros(0, int), np.zeros(0))


def find():
    f, dn, net = G["fly"], G["dn"], G["net"][0]
    brain = own(net, 3001)
    walk = np.flatnonzero(f.type == WALK)
    eye = [np.flatnonzero((f.type == "LC10a") & (f.side == s)) for s in ("left", "right")]
    hungry, left, right = (f38.fire(brain, c, np.full(len(c), 100.)) for c in (walk, *eye))
    out = np.zeros(f.n, bool)
    out[dn] = True
    given = np.zeros(f.n, bool)
    given[np.r_[walk, eye[0], eye[1]]] = True
    still = ((left > LEAST) | (right > LEAST)) & ~(hungry > LEAST) & ~out & ~given
    direct = np.zeros(f.n)
    for i in np.r_[eye[0], eye[1]]:
        np.add.at(direct, net.dst[net.ptr[i]:net.ptr[i + 1]], np.abs(net.w[net.ptr[i]:net.ptr[i + 1]]))
    first, deep, rng = np.flatnonzero(still & (direct > 0)), np.flatnonzero(still & (direct == 0)), np.random.default_rng(40)
    n = min(len(first), len(deep))
    entrada = np.sort(first if len(first) == n else rng.choice(first, n, replace=False))
    adentro = np.sort(deep if len(deep) == n else rng.choice(deep, n, replace=False))
    old = np.load(f38.SETS)
    mv = float(old["mv"])
    np.savez_compressed(SETS, entrada=entrada, adentro=adentro, mv=mv, added=np.zeros(n, "f4"))
    direct /= .275                                           # the net's weights are mV, .275 a contact
    print(f"the pool: {int(still.sum())} cells; {len(first)} receive direct contacts from LC10a ({direct[first].sum():.0f} contacts), {len(deep)} receive none; each group has {n} cells; bias {mv:.2f} mV")
    print(f"of F38's groups, cells with direct contacts from LC10a: shared {int((direct[old['shared']] > 0).sum())} of {len(old['shared'])} ({direct[old['shared']].sum():.0f} contacts), other {int((direct[old['other']] > 0).sum())} of {len(old['other'])} ({direct[old['other']].sum():.0f} contacts)")
    print("group | cells | Hz in all: eye at 30 Hz, no bias | bias, no eye | bias and eye at 30 Hz | of the firing under bias with the eye, the part that is there without the eye | side kept: of the group's firing under bias, left eye against right eye, the part that changes")
    for name, cells in (("F38 shared", old["shared"]), ("F38 other", old["other"]), ("entrance", entrada), ("inside", adentro)):
        b = np.full(len(cells), mv)
        calm = np.mean([f38.fire(brain, e, np.full(len(e), 30.))[cells].sum() for e in eye])
        blind = f38.fire(brain, *NONE, cells, b)[cells].sum()
        seen = [f38.fire(brain, e, np.full(len(e), 30.), cells, b)[cells] for e in eye]
        both = np.mean([s.sum() for s in seen])
        print(f"{name:10s} | {len(cells):3d} | {calm:6.0f} | {blind:6.0f} | {both:6.0f} | {blind / max(both, 1e-9):.2f} | {np.abs(seen[0] - seen[1]).sum() / max(seen[0].sum() + seen[1].sum(), 1e-9):.2f}", flush=True)


def follow(job):
    f38.SETS = SETS
    return f38.follow(job)


def table():
    seeds = range(91, 98)
    every = lambda name: [json.loads(p.read_text()) for p in (OUT / name).glob("*.json")]
    read = lambda name: {j["seed"]: j for j in every(name)}
    sated = {j["seed"]: j["read"]["ahead"] for j in every("f34_entero") if not j["hz"] > 0}
    hungry = {j["seed"]: j["read"]["ahead"] for j in every("f34_cuello") if j["hz"] > 0}
    print("ball ahead, share of the time, cords 91 to 97")
    print(f"{'sated, no push (F34)':28s} | " + " · ".join(f"{sated[s]:.2f}" for s in seeds))
    print(f"{'hungry, no neck (F34)':28s} | " + " · ".join(f"{hungry[s]:.2f}" for s in seeds))
    for arm, name in (("F38 other cells, bias", "f38_otras_sesgo"), ("F38 shared cells, bias", "f38_comp_sesgo")) + tuple(a[:2] for a in ARMS):
        got = {s: j["read"] for s, j in read(name).items()}
        if all(s in got for s in seeds):
            a = [got[s]["ahead"] for s in seeds]
            print(f"{arm:28s} | " + " · ".join(f"{x:.2f}" for x in a) + f" | 0.5 or more in {sum(x >= .5 for x in a)} of 7; rises 0.15 or more over sated in {sum(x - sated[s] >= .15 for x, s in zip(a, seeds))}; median {np.median(a):.2f}"
                  + f" | turned {min(got[s]['turned'] for s in seeds):.0f} to {max(got[s]['turned'] for s in seeds):.0f} deg/s, within 3 m in {sum(abs(got[s]['forward']) <= 3 for s in seeds)}")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    if sys.argv[1] == "tabla":
        table()
        sys.exit()
    if sys.argv[1] == "banco":
        ready([0])
        find()
        sys.exit()
    t, name, jobs = time.time(), sys.argv[1], []
    for spec in sys.argv[2:]:
        seeds, *rest = spec.split()
        opt = {k: (v if k in ("state", "source", "arm", "on") else float(v)) for k, v in (x.split("=") for x in rest)}
        jobs += [dict(name=name, seed=int(s)) | opt for s in seeds.split(",")]
    ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap(follow, jobs, chunksize=1):
            f26.show(r)
    print(round(time.time() - t), "s")
