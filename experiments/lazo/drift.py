"""Which way does a credit rule push, before letting it learn? Weights frozen, its updates only added up.

g = effect of each synapse on (command with the dot left - command with the dot right). A body that turns the wrong way needs
the sum to go against g (cos < 0), a normal one along g (cos > 0). late: the same consequences 10 s out of step with the acts.
Fluctuation of the steering cells: each on its own, or see-saw (left up, right down). Credit: rate = the cell's firing about
its mean; own = only the fluctuation. Consequence: slip = fewer pursuit spikes; seen = how much of the object the eyes see.
"""
import multiprocessing as mp
import os
import time

import numpy as np

from . import l02, l04, learn
from .learn import Plastic
from .world import STEP, Motion, Rover

G = l02.G
TRACES, LAGS, USUAL, LATE = (.1, .3), (0, 5, 10), 1., 500
MODES, CREDIT, GOAL = ("each", "saw"), ("rate", "own"), ("slip", "seen")


def look(job):
    mode, sign, seed, seconds = job
    f, lc = G["fly"], G["lc"]
    brain = G["net"][0].twin(seed)
    p = Plastic(brain, G["read"], lc, 0., seed, learn=False, credit="rate" if mode == "each" else "attempt")
    eye, body = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), Rover()
    rate, usual = np.zeros(2), np.zeros(2)
    e = np.zeros((2, len(TRACES), len(p.slot)))
    u = np.zeros((2, 2, len(LAGS), 2, len(TRACES), len(p.slot)))         # in step or late, goal, lag, credit, trace
    old, news = [], []
    for a in np.radians(l02.path(700 + seed, seconds)):
        body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        n = brain.run(STEP * 1e3, lc, eye(body.look()) * 100., p.goal, p.own())
        now = np.array([sum(s * n[ix].mean() for ix, s in G["read"][k]) for k in ("left", "right")]) / STEP
        rate += (now - rate) * STEP / .05
        body.drive(0., sign * 3. * (rate[0] - rate[1]))
        p.step(n)
        c = np.array([-n[lc].sum() / 20., eye.seen])
        news.append(c - usual)
        usual = usual + (c - usual) * STEP / USUAL
        for q, act in enumerate((p.y - p.ymean, p.noise / learn.SIZE * .1)):
            h = p.x[p.at] * act[p.post]
            for i, t in enumerate(TRACES):
                e[q, i] += (h - e[q, i]) * STEP / t
        old = (old + [e.copy()])[-max(LAGS) - 1:]
        for j, lag in enumerate(LAGS):
            for w, back in ((0, 0), (1, LATE)):
                if len(old) > lag and len(news) > back:
                    for k in range(2):
                        u[w, k, j] += old[-1 - lag] * news[-1 - back][k]
    g, u = G["g"], u * p.sign
    return job, (u @ g) / (np.linalg.norm(u, axis=-1) * np.linalg.norm(g) + 1e-12)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t = time.time()
    l02.ready([0])
    p = Plastic(G["net"][0].twin(1), G["read"], G["lc"], 0., 1, learn=False)
    with mp.get_context("fork").Pool(4) as pool:
        r = pool.map(l04.sweep, [(0, q, s) for q in (1, -1) for s in (1, 2)])
    act = {q: np.mean([a for j, a in r if j[1] == q], axis=0) for q in (1, -1)}
    G["g"] = p.w0 * (act[1] - act[-1])[p.pre] * p.turn[p.post]
    with mp.get_context("fork").Pool(6) as pool:
        out = pool.map(look, [(m, b, s, 45) for m in MODES for b in (-1, 1) for s in (6, 7, 8)], chunksize=1)
    print("cos with the inborn command, seeds 6 7 8. Right push: INVERTED < 0 < normal, marked <<")
    for m in MODES:
        x, y = (np.stack([c for j, c in out if j[0] == m and j[1] == b]) for b in (-1, 1))
        for k, goal in enumerate(GOAL):
            for q, credit in enumerate(CREDIT):
                for i, tr in enumerate(TRACES):
                    for j, lag in enumerate(LAGS):
                        a, b = x[:, :, k, j, q, i], y[:, :, k, j, q, i]
                        print(f"{m:4s} {goal} {credit:4s} trace {tr} lag {lag * STEP:.1f}  INVERTED {np.round(a[:, 0], 2)} normal {np.round(b[:, 0], 2)}"
                              f"  late {np.round(a[:, 1], 2)} {np.round(b[:, 1], 2)}{'  <<' if a[:, 0].max() < 0 < b[:, 0].min() else ''}")
    print(round(time.time() - t), "s")
