"""L123: two places that learn, one life. Below the brain, the cord of Fable's F03 (PR 27) learned asleep which way this body turns: both wheels answer the other way. Now the same body also pulls to one side all the time, and
the robot is awake. In the brain, the rule of this line (L99: the synapses onto ten steering cells, a see-saw of the brain's own that tries, two cells that complain) is on for ten minutes; it acts through the cord.
both    the cord that already knows the inverted body (F03, after its eight minutes there)
brain   the cord as it was before (it knows the normal body): the brain has to learn everything, the wheels and the pull
Exams before and after, nothing learns and nothing tries: following the dot with the pull and without it, and the light of L122 (cells of a threat that was never lived, one side, one second) without the pull.
pilot: what each pull does to the cord alone, to choose it.
python -m experiments.lazo.l123 FOLDER_OF_F03_LIVES pilot|PULL [n lives] [seconds]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from experiments.fable.cuerpo import Body

from . import l02, l35, l55, l65, l68, l98
from .learn import Plastic
from .world import STEP, wrap

OUT, G = Path("out/lazo/l123"), l02.G
LIT, PATHS = ("LC10a", "LPLC2", "LC6", "LC16"), (701, 702, 703)


class Pulled(Body):
    """Fable's rover on its pivot, both wheels the other way, and a pull in deg/s (+ = left) that the wheels carry whatever is asked, as in L45"""
    pull = 0.

    def act(self, units):
        u, t = np.asarray(units, float), np.radians(self.pull) * .082 / .05
        left = np.array([self.model.actuator(i).trnid[0] == self.joint("left") for i in range(self.model.nu)])
        cmd = np.clip(np.clip(u[0::2] - u[1::2], -1, 1) * self.top * self.strength + np.where(left, -t, t), -self.top, self.top)
        self.d.ctrl[:] = cmd
        self.mj.mj_step(self.model, self.d, nstep=10)
        return cmd


class Rider:
    """a brain and the cord under it. p: the rule, learning and trying; without it the brain only acts"""
    def __init__(self, seed, after):
        with np.load(Path(G["folder"]) / f"repartida_quieto_eje_invertido_{seed}.npz") as z:
            self.dn, self.w = z["dn"], np.maximum(z["snaps"][-1 if after else 0], 0)
        self.sign = G["fly"].sign()[self.dn] / 100.

    def ride(self, brain, path, pull, goal, own, p=None, lit=None, hide=False):
        eye, body, now, gaze, err = l35.Eye(), Pulled("eje", strength=(-1., -1.)), np.zeros(len(self.dn)), [], []
        for i, a in enumerate(np.radians(path)):
            body.pull = pull[i] if np.ndim(pull) else pull
            body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), -5. if hide else .17]
            cells, hz = eye.cells, eye(body.look())
            if lit is not None and lit[1] <= i < lit[2]:
                cells, hz = np.r_[cells, lit[0]], np.r_[hz, np.full(len(lit[0]), 100.)]
            n = brain.run(STEP * 1e3, cells, hz, goal, own() if callable(own) else own)
            now += (n[self.dn] / STEP - now) * STEP / .05
            body.act(np.maximum(0, self.w @ (now * self.sign)))
            if p:
                p.step(n, eye.near.seen)
            gaze.append(body.gaze())
            err.append(wrap(np.degrees(a) - gaze[-1]))
        return np.degrees(np.unwrap(np.radians(gaze))), np.array(err, "f4")


def exam(rider, m, pull, rest=True, light=True):
    """(following with the pull, without it), deg turned toward the lit side"""
    f, b = G["fly"], G["net"][0].twin(77)
    p = Plastic(b, G["read"], G["lc"], 0., 1, learn=False)
    if m is not None:
        p.put(m)
    rest = (p.goal, l55.REST) if rest else (np.zeros(0, int), np.zeros(0))
    follow = []
    for x in (pull, 0.):
        for q in PATHS:
            b.rest()
            follow.append(float((np.abs(rider.ride(b, l02.path(q, 20, 75.), x, *rest)[1][50:]) < 60).mean()))
    turn, a, z = [], round(.4 / STEP), round(1.4 / STEP)
    for t in LIT if light else ():
        g = []
        for s in ("left", "right"):
            b.rest()
            x = rider.ride(b, np.zeros(z), 0., *rest, lit=(np.flatnonzero((f.type == t) & (f.side == s)), a, z), hide=True)[0]
            g.append(x[-1] - x[a - 1])
        turn.append((g[0] - g[1]) / 2)
    return np.array(follow).reshape(2, 3).mean(1), np.array(turn)


def life(job):
    arm, seed, size, seconds = job
    pull, rider = size if seed % 2 else -size, Rider(seed, arm == "both")
    p = l65.rule(G["net"][0], 20 + seed, 300., "turns")     
    old = exam(rider, None, pull)
    err = rider.ride(p.b, l02.path(8300 + seed, seconds), pull, p.goal, p.own, p)[1]
    new = exam(rider, p.m, pull)
    np.savez(OUT / f"{arm}_{seed}", err=err, m=p.m, pull=pull, follow=[old[0], new[0]], turn=[old[1], new[1]])
    return arm, seed, pull, (np.abs(err).reshape(-1, len(err) // 10) < 60).mean(1).round(2), old, new


def pilot(job):
    seed, pull, rest = job
    return job, exam(Rider(seed, True), None, pull, rest, light=False)[0]


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, G["folder"], what = time.time(), sys.argv[1], sys.argv[2]
    n, seconds = int(sys.argv[3]) if len(sys.argv) > 3 else 7, float(sys.argv[4]) if len(sys.argv) > 4 else 600.
    OUT.mkdir(parents=True, exist_ok=True)
    l68.ready()
    l98.setup("steady")
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        if what == "pilot":
            for (seed, pull, rest), r in pool.imap(pilot, [(s, x * k, r) for r in (False, True) for x in (60., 120.) for s in (21,) for k in (1, -1)], chunksize=1):
                print(f"cord alone {seed}, pull {pull:.0f}, {'steering cells awake' if rest else 'as in F03'}: following {r[0]:.2f}, without the pull {r[1]:.2f}", flush=True)
        else:
            for arm, seed, pull, curve, old, new in pool.imap_unordered(life, [(a, 21 + s, float(what), seconds) for s in range(n) for a in ("both", "brain")], chunksize=1):
                print(f"{arm:<5} {seed} pull {pull:.0f} | by tenths {curve} | before: pulled {old[0][0]:.2f} free {old[0][1]:.2f} light {old[1].round()} | after: pulled {new[0][0]:.2f} free {new[0][1]:.2f} light {new[1].round()}", flush=True)
    print(round(time.time() - t), "s")
