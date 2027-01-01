"""F19 · The fly decides what is food: the robot's hunger goes in through the fly's command to walk, and its mouth through the fly's taste.

F18 gives the cord a need made by hand (cells that fall silent while the mouth is on the prey). Here nothing falls silent by hand. The
body's reserve fires the fly's cells that start forward walking (type CL210: the Bolt neurons of Bidaye et al. 2020), more the emptier it
is, and goes on firing them while the robot eats. The mouth fires taste receptors of the fly. The cord, born blank, hears the 1,303
descending cells and nothing else. In the fly's brain the taste of sugar switches off walking commands on their way down (Sapkal et al.
2024; in our bench it cuts 69 of the 89 output cells that CL210 fires, and bitter cuts none): if the cord's rule keeps a contact on the unit
that quiets a cell, those cells should end on the units that bring the mouth to what tastes of sugar.

The nest and the hunt are those of F18 (f18.py). A prey is eaten after a second of mouth on it, in all.

arms:  azucar   the mouth fires the sugar receptors
       amargo   the mouth fires the bitter receptors
       mudo     the mouth fires nothing (the reserve fills the same)
       brain=0  no brain: the cord hears the cells of the eye, the cells of the need and the taste receptors themselves
python -m experiments.fable.f19 f19 "azucar libre 1" "amargo libre 1" "azucar libre 2" "amargo libre 2" "azucar libre 3" "amargo libre 3" "mudo libre 1,2,3" "azucar libre 1,2,3 brain=0"
python -m experiments.fable.f19 tabla f19
F19b, a newborn that stays hungry while it eats (the reserve fills in 20 s of mouth on the prey, not in 2): the same with fill=20
python -m experiments.fable.f19 f19b "azucar libre 1 fill=20" "amargo libre 1 fill=20" ... ; python -m experiments.fable.f19 tabla f19b
F19c, F19b with the cord of F09 (each unit takes its input through four branches that remember a twitch for different lengths of time):
the same with fill=20 branches=4
F19d, which part of that cord does it: one branch with the short memory and no limit to its contact (fill=20 late=1), and one branch with
the longest memory (fill=20 late=1 first=4)
F19e, the mouth on other kinds of taste cell of the fly: arms clavija (taste peg), atractivo (putative_attractive), sal (high_salt/heavy_metal), agua (water)
F20, F19c in the car of F17: body auto
F19g, the cord of F09 with the limit of F03 (what a unit holds over all its branches cannot pass ROOM): the same with cap=1
F21, a second stage after the nest, awake: hungry in the world of the hunt, the cord drives the body, the units still twitch and the rule
is on, for awake= minutes. The cord as the nest left it is kept in NAME_nido.npz
"""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from experiments.lazo.world import STEP, Motion, wrap

from .cordon import FULL, ROOM
from .f01 import G, ready
from .f03 import Shared
from .f06 import own
from .f09 import Late
from .f11 import Eye
from .f17 import body
from .f18 import BALL, EAT, EMPTY, FILL, FRONT, RATE, REACH, Hunt, Nest, walked

OUT = Path("out/fable/f19")
WALK = "CL210"
TASTE = dict(azucar="sugar", amargo="bitter", mudo=None, clavija="taste peg", atractivo="putative_attractive", sal="high_salt/heavy_metal", agua="water")
# clavija148: the 73 gustatory taste-peg cells and the 75 mechanosensory cells of the same sub-class. F19e's first `clavija` lives ran so by
# mistake (the arm was picked by sub-class alone); kept under this name
SETS = "out/fable/sentidos/dulce_CL210.npz"      # W and T, fixed on the bench before any life (dulce.py corte CL210)
UNITS = dict(libre=([0, 2], [1, 3]), auto=([0], [1]))      # the units that take each body forward, and back
AHEAD = 30.                                      # deg: the prey is ahead when it is this near the heading


class Capped(Late):
    """the cord of F09 with the limit of F03: what a unit holds, over all its branches, cannot pass room; past it everything shrinks alike"""

    def __init__(self, cells, units, sign, seed, eta, chain, room):
        super().__init__(cells, units, sign, seed, eta, chain)
        self.room = room

    def step(self, spikes, learn=True, twitch=True, heard=None, drive=True):
        out = super().step(spikes, learn, twitch, heard, drive)
        if learn:
            self.s *= np.minimum(1, self.room / np.maximum(self.s.sum((0, 2)), 1e-9))[None, :, None]
        return out


def plugs(arm):
    f = G["fly"]
    sub, cls = f.cells.cell_sub_class.fillna("").to_numpy(str), f.cells.cell_class.fillna("").to_numpy(str)
    if arm == "clavija148":
        return np.flatnonzero(f.type == WALK), np.flatnonzero(sub == "taste peg")
    return np.flatnonzero(f.type == WALK), np.flatnonzero((sub == TASTE[arm]) & (cls == "gustatory")) if TASTE[arm] else np.zeros(0, int)


def live(brain, b, cord, world, seconds, learn, twitch, drive, plug, fill=FILL):
    f, lc, dn = G["fly"], G["lc"], G["dn"]
    eye, rover = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), b.model.body("rover").id
    cells, reserve, on, eaten, out = np.r_[lc, plug[0], plug[1]], 0., 0., False, dict(need=[], taste=[], reserve=[], pos=[], gaze=[], dist=[], meal=[], bear=[])
    for i in range(round(seconds / STEP)):
        pos, head = b.d.xpos[rover][:2].copy(), np.radians(b.gaze())
        at = world.prey(pos, head, eaten)
        bear = float(wrap(np.degrees(np.arctan2(at[1] - pos[1], at[0] - pos[0])) - b.gaze()))     # where the prey is, from the heading
        b.d.mocap_pos[0] = [at[0], at[1], .17]
        mouth = pos + FRONT * np.array([np.cos(head), np.sin(head)])
        taste = bool(np.hypot(*(at - mouth)) <= BALL + REACH)
        reserve = min(1., reserve + STEP / fill) if taste else max(0., reserve - STEP / EMPTY)
        need = RATE * (1 - reserve)
        n = brain.run(STEP * 1e3, cells, np.r_[eye(b.look()) * 100., np.full(len(plug[0]), need), np.full(len(plug[1]), RATE * taste)])[dn]
        b.act(cord.step(n, learn, twitch, None, drive))
        on += STEP * taste
        eaten = on >= EAT
        on = 0. if eaten else on
        for k, v in zip(out, (need, taste, reserve, pos, b.gaze(), np.hypot(*(at - pos)), eaten, bear)):
            out[k].append(v)
    return {k: np.array(v) for k, v in out.items()}


def bouts(taste):
    """s of each stretch with the mouth on the prey"""
    t = np.r_[0, taste.astype(int), 0]
    return (np.flatnonzero(np.diff(t) < 0) - np.flatnonzero(np.diff(t) > 0)) * STEP


def share(w, cells, units):
    """of the contact of these cells, the part on these units"""
    return round(float(w[np.ix_(units, cells)].sum() / max(w[:, cells].sum(), 1e-9)), 3)


def life(job):
    j = dict(minutes=10., eta=.5, room=ROOM, brain=1, hunt=180., fill=FILL, branches=1, late=0, first=1, cap=0, awake=0.) | job
    seed, arm = j["seed"], j["arm"]
    plug = plugs(arm)
    if not j["brain"]:
        G["dn"] = np.r_[G["lc"], plug[0], plug[1]]
    dn, b = G["dn"], body(j["body"])
    brain = own(G["net"][0], 3000 + seed) if j["brain"] else Eye(G["fly"].n, 3000 + seed)
    chain = tuple(range(int(j["first"]), int(j["first"]) + int(j["branches"])))      # the stages of each branch's memory of a twitch
    many = len(chain) > 1 or bool(j["late"])                                           # the cord of F09; late=1 asks for it with one branch
    cord = Capped(len(dn), b.units, G["sign"][dn], 3000 + seed, j["eta"], chain, j["room"]) if many and j["cap"] else Late(len(dn), b.units, G["sign"][dn], 3000 + seed, j["eta"], chain) if many else Shared(len(dn), b.units, G["sign"][dn], 3000 + seed, j["eta"], j["room"])
    (OUT / j["name"]).mkdir(parents=True, exist_ok=True)
    name = f"{arm}{'' if j['brain'] else '-ojo'}_{j['body']}_{seed}"
    nest = live(brain, b, cord, Nest(5000 + seed), j["minutes"] * 60, True, True, False, plug, j["fill"])
    if j["awake"]:                               # the second stage: awake
        np.savez_compressed(OUT / j["name"] / f"{name}_nido", s=cord.s, dn=dn)
        brain.rest()
        cord.now[:], cord.usual[:], cord.mark[:], cord.left[:] = 0, 0, 0, 0
        if many:
            cord.m[:] = 0
        day = live(brain, body(j["body"]), cord, Hunt(6000 + seed), j["awake"] * 60, True, True, True, plug, j["fill"])
        j["day"] = dict(meals=int(day["meal"].sum()), walked=round(walked(day), 2), taste=round(float(day["taste"].mean()), 3), reserve=round(float(day["reserve"].mean()), 2))
    w, (fwd, back) = cord.w, UNITS[j["body"]]
    j["nest"] = dict(taste=round(float(nest["taste"].mean()), 3), begins=len(bouts(nest["taste"])), need=round(float(nest["need"].mean()), 1),
                     reserve=round(float(nest["reserve"].mean()), 2), walked=round(walked(nest), 2))
    j["contact"] = [round(float(x), 2) for x in w.sum(1)]
    if j["brain"]:
        z = np.load(SETS)
        W, T, sign = z["W"], z["T"], G["sign"][dn]
        groups = dict(W=W, T_exc=T[sign[T] > 0], T_inh=T[sign[T] < 0], rest=np.setdiff1d(np.arange(len(dn)), np.r_[W, T]))
    else:
        n = len(G["lc"])
        groups = dict(eye=np.arange(n), need=np.arange(n, n + len(plug[0])), taste=np.arange(n + len(plug[0]), len(dn)))
    j["groups"] = {k: dict(cells=len(c), contact=round(float(w[:, c].sum()), 3), forward=share(w, c, fwd), by_unit=[round(float(x), 3) for x in w[:, c].sum(1)]) for k, c in groups.items() if len(c)}
    if j["brain"]:                               # what hunger alone asks of the units: the bench firing under the walking command, through this cord
        hz = z["alone"] * sign / FULL
    else:                                        # without brain: the need cells at full rate
        hz = np.zeros(len(dn))
        hz[groups["need"]] = RATE * G["sign"][dn][groups["need"]] / FULL
    net = lambda m: round(float(m[fwd].sum() - m[back].sum()), 3)
    j["push"] = dict(units=[round(float(x), 3) for x in w @ hz], net=net(w @ hz), by_branch=[net(np.maximum(0, k) @ hz) for k in cord.s] if many else [])
    if len(chain) > 1:                           # of each group's contact, the part in the longer half of the branches: on the forward units, and on the others
        p, half = np.maximum(0, cord.s), len(chain) // 2
        for k, c in groups.items():
            if len(c):
                j["groups"][k]["late"] = [round(float(p[half:][:, u][:, :, c].sum() / max(p[:, u][:, :, c].sum(), 1e-9)), 3) for u in (fwd, back)]
    np.savez_compressed(OUT / j["name"] / name, s=cord.s, dn=dn)
    brain.rest()
    cord.now[:], cord.usual[:], cord.mark[:], cord.left[:] = 0, 0, 0, 0
    if many:
        cord.m[:] = 0
    b, world = body(j["body"]), Hunt(7000 + seed)
    r = live(brain, b, cord, world, j["hunt"], False, False, True, plug, j["fill"])
    on = bouts(r["taste"])
    j["hunt"] = dict(meals=int(r["meal"].sum()), lost=int(world.lost), walked=round(walked(r), 2), reserve=round(float(r["reserve"].mean()), 2), mouth=round(float(r["taste"].mean()), 3),
                     bouts=len(on), bout=round(float(np.median(on)), 2) if len(on) else 0., at=[round(float(x), 1) for x in np.flatnonzero(r["meal"]) * STEP],
                     turned=round(float(np.abs(wrap(np.diff(r["gaze"]))).sum() / j["hunt"]), 1), nearest=round(float(r["dist"].min()), 2))
    go = np.diff(r["pos"], axis=0)                 # of the way made forward, the part made with the prey ahead (1/6 if the heading ignores the prey)
    go = np.maximum(0, go[:, 0] * np.cos(np.radians(r["gaze"][:-1])) + go[:, 1] * np.sin(np.radians(r["gaze"][:-1])))
    j["hunt"] |= dict(forward=round(float(go.sum()), 2), toward=round(float(go[np.abs(r["bear"][:-1]) < AHEAD].sum() / max(go.sum(), 1e-9)), 3))
    np.savez_compressed(OUT / j["name"] / f"{name}_caza", pos=r["pos"].astype("f4"), gaze=r["gaze"].astype("f4"), bear=r["bear"].astype("f4"), dist=r["dist"].astype("f4"), taste=r["taste"], meal=r["meal"])
    (OUT / j["name"] / f"{name}.json").write_text(json.dumps(j))
    return j


def show(j):
    h, n = j["hunt"], j["nest"]
    print(f"{j['arm']:6s} {j['body']:6s} seed {j['seed']}{'' if j['brain'] else ' NO BRAIN'} | nest: mouth on the prey {n['taste']:.2f} of the time in {n['begins']} stretches, reserve {n['reserve']:.2f} | "
          + (f"awake {j['awake']:g} min: meals {j['day']['meals']}, walked {j['day']['walked']:.1f} m | " if "day" in j else "")
          + (f"hunger alone pushes forward minus back {j['push']['net']:+.2f}" + (f" (by branch {' '.join(f'{x:+.2f}' for x in j['push']['by_branch'])})" if j["push"]["by_branch"] else "") + " | " if "push" in j else "")
          + " | ".join(f"{k} ({g['cells']} cells): contact {g['contact']:.2f}, on forward units {g['forward']:.2f}"
                       + (f", in the long branches {g['late'][0]:.2f} of what is on forward units and {g['late'][1]:.2f} of what is on back units" if "late" in g else "") for k, g in j["groups"].items()))
    print(f"      hunt: reserve {h['reserve']:.2f}, meals {h['meals']} (at s {h['at']}), mouth on a prey {h['mouth']:.2f} of the time in {h['bouts']} stretches of {h['bout']:.2f} s (median), "
          f"prey moved after 30 s {h['lost']}, walked {h['walked']:.2f} m, turned {h['turned']:.0f} deg/s, nearest {h['nearest']:.2f} m"
          + (f", made {h['forward']:.1f} m forward, {h['toward']:.2f} of it with the prey ahead" if "toward" in h else ""), flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "tabla":
        for j in sorted((json.loads(p.read_text()) for p in (OUT / sys.argv[2]).glob("*.json")), key=lambda j: (j["body"], not j["brain"], j["arm"], j["seed"])):
            show(j)
        sys.exit()
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name = time.time(), sys.argv[1]
    jobs = []
    for spec in sys.argv[2:]:
        arm, bod, seeds, *rest = spec.split()
        jobs += [dict(name=name, arm=arm, body=bod, seed=int(s)) | {k: float(v) for k, v in (x.split("=") for x in rest)} for s in seeds.split(",")]
    ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap(life, jobs, chunksize=1):
            show(r)
    print(round(time.time() - t), "s")
