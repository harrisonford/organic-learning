"""L122: L120 and L121 in one robot. Two ways of having learned the same inverted body while seeing only a dot: inside the brain (the synapse sizes of L99 after its first ten minutes, read by the ten steering cells) and below
it (the cord of Fable's F03 after eight minutes, PR 27). Both now drive the same body, Fable's `eje`, whose two wheels answer the other way. Each is also driven there as it was before it met that body.
luz   the exam of Fable's F14 (after Wu et al. 2016): the cells of one visual type and one side fire by programme for a second, with nothing to see, or with the dot still in front. A bench control, not conduct.
      How far the gaze turned, toward the lit side: half of (left lit minus right lit), so a brain's own lean drops out
sigue the dot of F01, three paths of 20 s: the time it is within 60 deg
Each one keeps the eye and the currents it learned with. Nothing learns here.
python -m experiments.lazo.l122 FOLDER_OF_F03_LIVES [n lives]"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from experiments.fable.cuerpo import Body

from . import l02, l35, l55, l68, l98
from .learn import Plastic
from .world import STEP, Motion, wrap

OUT, G = Path("out/lazo/l122"), l02.G
LIT = ("LC10a", "LPLC2", "LC6", "LC4", "LC16", "LPLC1")
SHOWN = ("LPLC2", "LC16")
PATHS = (701, 702, 703)                                          # F01: 75 deg/s
ARMS = ("inside before", "inside after", "below before", "below after")


def whole(net):
    """the map as F03 had it: l68.ready silences four cells (LAL125, LAL108) for the lives of this line, and here they speak again"""
    f, new = G["fly"], net.twin(1)
    g, new.w = f.graph(0), np.array(net.w)
    for c in np.flatnonzero(f.type == l68.DOUBT):
        new.w[new.ptr[c]:new.ptr[c + 1]] = (g.data[g.indptr[c]:g.indptr[c + 1]] * .275).astype("f4")
    return new


class Inside:
    """the brain of a life of L99: what it learned is in its synapses; ten cells and a fixed gain are the way out. As in its own exams, the search is off"""
    def __init__(self, seed, after):
        self.b = G["net"][0].twin(seed)
        p = Plastic(self.b, G["read"], G["lc"], 0., 1, learn=False)
        if after:
            with np.load(f"out/lazo/l99/six_own_{seed}.npz") as z:
                p.put(z["m"][0])
        self.goal, self.eye = p.goal, l35.Eye()
        self.cells = self.eye.cells

    def start(self):
        self.b.rest()
        self.eye, self.rate = l35.Eye(), np.zeros(2)

    def act(self, body, cells, hz):
        n = self.b.run(STEP * 1e3, np.r_[self.cells, cells], np.r_[self.eye(body.look()), hz], self.goal, l55.REST)
        now = np.array([sum(s * n[ix].mean() for ix, s in G["read"][k]) for k in ("left", "right")]) / STEP
        self.rate += (now - self.rate) * STEP / .05
        body.hand(l35.GAIN * (self.rate[0] - self.rate[1]))


class Below:
    """the brain as it was born and the cord of a life of F03: what it learned is in the contacts of the 1303 descending cells onto four motor units. cordon.py, awake and not learning"""
    def __init__(self, seed, after):
        self.b = G["cordnet"].twin(3000 + seed)
        with np.load(Path(G["folder"]) / f"repartida_quieto_eje_invertido_{seed}.npz") as z:
            self.dn, self.w = z["dn"], np.maximum(z["snaps"][-1 if after else 0], 0)
        self.sign, self.cells = G["fly"].sign()[self.dn] / 100., G["lc"]

    def start(self):
        f, lc = G["fly"], G["lc"]
        self.b.rest()
        self.eye, self.now = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), np.zeros(len(self.dn))

    def act(self, body, cells, hz):
        n = self.b.run(STEP * 1e3, np.r_[self.cells, cells], np.r_[self.eye(body.look()) * 100., hz])
        self.now += (n[self.dn] / STEP - self.now) * STEP / .05
        body.act(np.maximum(0, self.w @ (self.now * self.sign)))


def drive(who, path, lit=None, hide=False):
    """deg, the gaze and the error at every step. lit: (cells, first step, last step)"""
    who.start()
    body, gaze, err = Body("eje", strength=(-1., -1.)), [], []
    for i, a in enumerate(np.radians(path)):
        body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), -5. if hide else .17]
        on = lit is not None and lit[1] <= i < lit[2]
        who.act(body, lit[0] if on else np.zeros(0, int), np.full(len(lit[0]) if on else 0, 100.))
        gaze.append(body.gaze())
        err.append(wrap(np.degrees(a) - gaze[-1]))
    return np.degrees(np.unwrap(np.radians(gaze))), np.array(err)


def job(j):
    arm, seed = j
    f, who = G["fly"], (Inside if arm.startswith("inside") else Below)(seed, arm.endswith("after"))
    follows = [float((np.abs(drive(who, l02.path(p, 20, 75.))[1][50:]) < 60).mean()) for p in PATHS]
    turn = []
    for dot, types in ((False, LIT), (True, SHOWN)):
        for t in types:
            a = round((1. if dot else .4) / STEP)
            z = a + round(1. / STEP)
            g = [drive(who, np.zeros(z), (np.flatnonzero((f.type == t) & (f.side == s)), a, z), hide=not dot)[0] for s in ("left", "right")]
            turn.append([x[-1] - x[a - 1] for x in g])
    return arm, seed, follows, np.array(turn)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, G["folder"], n = time.time(), sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 7
    OUT.mkdir(parents=True, exist_ok=True)
    l68.ready()
    l98.setup("steady")                                          # the currents of those lives
    G["cordnet"] = whole(G["net"][0])
    jobs = [(a, s + (41 if a.startswith("inside") else 21)) for s in range(n) for a in ARMS]
    R = {}
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        for arm, seed, follows, turn in pool.imap_unordered(job, jobs, chunksize=1):
            R[arm, seed] = follows, turn
            print(arm, seed, np.round(follows, 2), ((turn[:, 0] - turn[:, 1]) / 2).round(), flush=True)
    F = np.array([[R[a, s + (41 if a.startswith("inside") else 21)][0] for s in range(n)] for a in ARMS])
    T = np.array([[R[a, s + (41 if a.startswith("inside") else 21)][1] for s in range(n)] for a in ARMS])
    np.savez(OUT / "all", follows=F, turn=T, arms=ARMS, lit=LIT, shown=SHOWN)
    T = (T[..., 0] - T[..., 1]) / 2
    for a, arm in enumerate(ARMS):
        print(f"{arm:<14} dot within 60 deg {F[a].mean():.2f} {F[a].mean(1).round(2)}")
        for k, name in enumerate([*LIT, *(f"{x} dot" for x in SHOWN)]):
            print(f"   {name:<10} {T[a, :, k].mean():6.0f} deg toward | {T[a, :, k].round().astype(int)} | toward in {(T[a, :, k] > 0).sum()}")
    print(round(time.time() - t), "s")
