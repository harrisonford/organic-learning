"""F05: the body's own senses enter the cord. A neck that stops, and two cells that feel where the head is.

Until now the cord took contacts only from the brain's descending cells. A body also feels itself. Here the head pans on a neck that stops at
RANGE deg to each side, and two afferent cells of the neck fire by where the head is. They are cells of the cord like any other: born with no
contact, under the same rule (f03.Shared), with no constant of their own. Nothing says what they are for.

body    cuello   the wheels on the pivot and the panning head of cuerpo.py (ambos), the neck with its stop
feel    postura  each afferent fires more the further the head is turned to its side, from the middle to the stop (as the prosternal organ of
                 a fly's neck: Paulk and Gilbert 2006, afferents "excited by head yaw toward the ipsilateral side")
        tope     each fires only in the last quarter before the stop (a limit detector: Pratt et al. 2026 in the fly's leg; Burgess and
                 Clark 1969 in the cat's knee)
arms    FEEL     the cord hears the descending cells and the two afferents
        sorda    it hears only the descending cells (the afferents fire and reach nothing)
        medula   it hears only the afferents: a cord with no brain
        ajena    the rule hears its own descending cells, and the afferents of another life of the arm FEEL (same firing, not what its own
                 twitches did to its own neck)
Afferents fire regularly, as proprioceptors do, not at random. FULL Hz at the stop.

pan=-1: the neck's motor answers the other way, so the unit that takes the head away from each side is the other one.

python -m experiments.fable.f05 NAME "ARM FEEL SEEDS [minutes=5 at=1,2,3 pan=-1]" ...      results in out/fable/f05/NAME
"""
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from experiments.lazo import l02
from experiments.lazo.world import STEP, Motion

from .cordon import FULL
from .cuerpo import Body, wrap
from .f01 import EXAM, G, ready
from .f03 import front, still
from .f04 import Deaf

OUT = Path("out/fable/f05")
RANGE = 60.                                      # deg the neck turns to each side. Mine: a fly's head yaws about 30, a pan servo 90
EDGE = .75                                       # tope: the share of the range from which a limit detector fires
ROUND = 12.                                      # the round exam: the dot goes round to one side for ROUND s at 75 deg/s, then to the other
LET = 55.                                        # deg from the middle at which the head is let go with nothing to see
AWAY = {0: 5, 1: 4}                              # the unit that turns the head away from each afferent's side (left afferent 0: unit 5 turns right)


class Neck(Body):
    def __init__(self, feel="postura", **k):
        super().__init__("ambos", **k)
        j = self.joint("pan")
        self.model.jnt_limited[j] = 1
        self.model.jnt_range[j] = np.radians([-RANGE, RANGE])
        self.how, self.acc = feel, np.zeros(2)

    def rate(self):
        """Hz of the two afferents: left, right"""
        a = self.angle("pan") / RANGE                            # + = the head is turned to the left
        side = np.array([a, -a])
        return FULL * np.clip(side if self.how == "postura" else (side - EDGE) / (1 - EDGE), 0, 1)

    def feel(self):
        """their spikes in this step, fired regularly"""
        self.acc += self.rate() * STEP
        n = np.floor(self.acc)
        self.acc -= n
        return n


def live(brain, b, cord, path, learn, twitch, drive, keep=None, other=None):
    """one stretch of life. Returns error (deg, dot minus gaze), the head on the neck (deg) and the chassis (deg), per step. path None: no dot."""
    f, lc, dn = G["fly"], G["lc"], G["dn"]
    eye, err, pan, yaw = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), [], [], []
    sees = cord.hears[:len(dn)].any()
    for i, a in enumerate(np.radians(path)):
        b.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17] if np.isfinite(a) else [0, 0, -5.]
        n = brain.run(STEP * 1e3, lc, eye(b.look()) * 100.)[dn] if sees else np.zeros(len(dn))
        cells = np.concatenate([n, b.feel()])
        b.act(cord.step(cells, learn, twitch, None if other is None else np.concatenate([n, other[i]]), drive))
        if keep is not None:
            keep[0].append(np.minimum(cells, 255).astype("u1"))
            keep[1].append(cord.twitch > 0)
            keep[2].append(b.angle("pan"))
        err.append(wrap(np.degrees(a) - b.gaze()) if np.isfinite(a) else np.nan)
        pan.append(b.angle("pan"))
        yaw.append(b.angle("yaw"))
    return np.array(err, "f4"), np.array(pan, "f4"), np.array(yaw, "f4")


def round_trip():
    n = round(ROUND / STEP)
    out = np.cumsum(np.full(n, 75. * STEP))
    return np.concatenate([out, out[-1] - np.cumsum(np.full(n, 75. * STEP))])


def exams(brain, cord, feel, paths=EXAM, more=True, motor=1.):
    """awake, nothing learning, no twitches. Tracking on the paths of F01; the dot going round, which no head can follow alone;
    and the head left turned with nothing to see. (A dot that jumps and stays still says nothing: this eye sees only what moves.)"""
    def fresh():
        brain.rest()
        cord.now[:], cord.usual[:], cord.mark[:], cord.left[:] = 0, 0, 0, 0
        return Neck(feel, strength=(1., 1., motor))

    out = dict(track=[], round=[], let=[])
    for seed, speed in paths:
        b = fresh()
        err, pan, yaw = live(brain, b, cord, l02.path(seed, 20, speed), False, False, True)
        e = np.abs(err[50:])
        out["track"].append(dict(path=seed, speed=speed, front=float((e < 60).mean()), ahead=float((e < 30).mean()), turned=float(np.abs(pan[50:]).mean()),
                                 edge=float((np.abs(pan[50:]) > EDGE * RANGE).mean()), chassis=float(np.abs(np.diff(yaw)).sum() / max(np.abs(np.diff(yaw + pan)).sum(), 1e-9))))
    if more:
        b, n = fresh(), round(ROUND / STEP)
        err, pan, yaw = live(brain, b, cord, round_trip(), False, False, True)
        for k, way in ((0, 1.), (1, -1.)):
            e, p, y = np.abs(err[k * n:(k + 1) * n]), pan[k * n:(k + 1) * n], yaw[k * n:(k + 1) * n]
            out["round"].append(dict(way=way, front=float((e[100:] < 60).mean()), lead=float(way * p[200:].mean()), edge=float((np.abs(p[100:]) > EDGE * RANGE).mean()),
                                     chassis=float(way * (y[-1] - y[0]) / (75. * ROUND))))
        for start in (-LET, LET):
            b = fresh()
            b.d.qpos[b.model.jnt_qposadr[b.joint("pan")]] = np.radians(start)
            b.mj.mj_forward(b.model, b.d)
            _, pan, _ = live(brain, b, cord, np.full(round(4 / STEP), np.nan), False, False, True)
            out["let"].append(dict(start=start, after_2s=float(pan[95:105].mean()), after_4s=float(pan[-10:].mean())))
    return out


def life(job):
    j = dict(minutes=5., at="1,2,3", eta=.5, pan=1.) | job
    dn, seed, feel = G["dn"], j["seed"], j["feel"]
    brain = G["net"][0].twin(3000 + seed)
    bd = Neck(feel, strength=(1., 1., j["pan"]))
    cord = Deaf(len(dn) + 2, bd.units, np.append(G["sign"][dn], [1., 1.]), 3000 + seed, j["eta"])
    cord.hears = np.ones(len(dn) + 2, bool)
    if j["arm"] == "sorda":
        cord.hears[-2:] = False
    if j["arm"] == "medula":
        cord.hears[:-2] = False
    per, keep, along, k, last = round(60 / STEP), ([], [], []), {}, 0, None
    other = np.load(OUT / j["name"] / f"{feel}_{feel}_{j['other']}.npz")["spikes"][:, -2:].astype(float) if j["arm"] == "ajena" else None
    path = still(5000 + seed, j["minutes"] * 60)
    for stop in sorted({round(float(m) * per) for m in str(j["at"]).split(",") if m and 0 < float(m) * per < len(path)} | {len(path)}):
        live(brain, bd, cord, path[k:stop], True, True, False, keep, None if other is None else other[k:stop])
        k, hold = stop, (cord.now.copy(), cord.usual.copy(), cord.mark.copy(), cord.left.copy(), cord.twitch.copy())
        last = exams(brain, cord, feel, EXAM if stop == len(path) else EXAM[:3], more=stop == len(path), motor=j["pan"])
        cord.now, cord.usual, cord.mark, cord.left, cord.twitch = hold
        brain.rest()
        along[round(stop / per, 2)] = front(last["track"])
    t, rd = last["track"], last["round"]
    j.update(along=along, exam=last, front=front(t), front_unseen=front(t, slice(3, 5)), turned=front(t, key="turned"), edge=front(t, key="edge"),
             chassis=front(t, key="chassis"), round_front=float(np.mean([r["front"] for r in rd])), lead=float(np.mean([r["lead"] for r in rd])),
             round_edge=float(np.mean([r["edge"] for r in rd])), round_chassis=float(np.mean([r["chassis"] for r in rd])),
             let=float(np.mean([abs(r["after_4s"]) for r in last["let"]])))
    w = cord.w
    away = AWAY if j["pan"] > 0 else {0: AWAY[1], 1: AWAY[0]}
    j["reflex"] = [[round(float(w[away[c], len(dn) + c]), 3), round(float(w[away[1 - c], len(dn) + c]), 3)] for c in (0, 1)]     # away, toward
    j["room"], j["wired"] = [round(float(x), 2) for x in w.sum(1)], int((cord.s[:, :len(dn)].max(0) > .01).sum())
    j["asleep_turned"] = round(float(np.abs(keep[2]).mean()), 1)
    name = f"{j['arm']}_{feel}{'' if j['pan'] > 0 else '-r'}_{seed}"
    (OUT / j["name"]).mkdir(parents=True, exist_ok=True)
    np.savez_compressed(OUT / j["name"] / name, s=cord.s, spikes=np.array(keep[0], "u1"), twitch=np.array(keep[1], bool), pan=np.array(keep[2], "f4"), dn=dn)
    (OUT / j["name"] / f"{name}.json").write_text(json.dumps(j))
    return j


def parse(name, spec):
    arm, feel, seeds, *rest = spec.split()
    extra = {k: v if k == "at" else float(v) for k, v in (x.split("=") for x in rest)}
    seeds = [int(s) for s in seeds.split(",")]
    return [dict(name=name, arm=arm, feel=feel, seed=s, other=seeds[(i + 1) % len(seeds)]) | extra for i, s in enumerate(seeds)]


def show(j):
    print(f"{j['arm']:8s} {j['feel'] + ('' if j['pan'] > 0 else ' r'):10s} seed {j['seed']:3d}  front {j['front']:.2f} unseen {j['front_unseen']:.2f} | head off the middle {j['turned']:4.1f} deg, "
          f"near the stop {j['edge']:.2f} of the time, chassis does {j['chassis']:.2f} of the turning | going round: front {j['round_front']:.2f}, the head leads by {j['lead']:5.1f} deg, near the stop "
          f"{j['round_edge']:.2f}, the chassis goes {j['round_chassis']:.2f} of the way | let go at 55 deg, after 4 s {j['let']:4.1f} deg | "
          f"afferent contacts [away, toward] {j['reflex']} | room {j['room']} | by minutes asleep {j['along']}", flush=True)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, name = time.time(), sys.argv[1]
    jobs = [j for spec in sys.argv[2:] for j in parse(name, spec)]
    ready([0])
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for r in pool.imap_unordered(life, jobs, chunksize=1):
            show(r)
    print(round(time.time() - t), "s")
