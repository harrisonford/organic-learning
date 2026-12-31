"""Where does the L05 rule push? Weights frozen, its updates only added up and compared with the direction that would help.

For each synapse, g = its effect on (command with the dot left - command with the dot right). A body that turns the wrong
way needs the sum to fall along g (cos < 0), a normal one needs it to rise (cos > 0). Exploration, not a result.
"""
import multiprocessing as mp
import os
import time

import numpy as np

from . import l02, l04, learn
from .learn import Plastic
from .world import STEP, Motion, Rover, wrap

G = l02.G
TRACES, LAGS, USUAL = (.1, .3), (0, 5, 10), (.3, 1., 5.)     # s of eligibility; steps from act to consequence; s of the usual slip
CREDIT, LATE = ("rate", "own"), 500                         # LATE: 10 s, the same consequences out of step with the acts


def look(job):
    sign, seed, seconds = job
    f, lc = G["fly"], G["lc"]
    brain = G["net"][0].twin(seed)
    p = Plastic(brain, G["read"], lc, 0., seed, learn=False)
    eye, body = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), Rover()
    rate, usual = np.zeros(2), np.zeros(len(USUAL))
    e = np.zeros((2, len(TRACES), len(p.slot)))
    u = np.zeros((2, len(USUAL), len(LAGS), 2, len(TRACES), len(p.slot)))      # contingent or late first
    old, news = [], []
    for a in np.radians(l02.path(600 + seed, seconds)):
        body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        n = brain.run(STEP * 1e3, lc, eye(body.look()) * 100., p.goal, p.own())
        now = np.array([sum(s * n[ix].mean() for ix, s in G["read"][k]) for k in ("left", "right")]) / STEP
        rate += (now - rate) * STEP / .05
        body.drive(0., sign * 3. * (rate[0] - rate[1]))
        p.step(n)
        news.append(usual - p.slip)
        usual = usual + (p.slip - usual) * STEP / np.array(USUAL)
        for c, act in enumerate((p.y - p.ymean, p.noise / learn.SIZE * .1)):
            h = p.x[p.at] * act[p.post]
            for i, t in enumerate(TRACES):
                e[c, i] += (h - e[c, i]) * STEP / t
        old = (old + [e.copy()])[-max(LAGS) - 1:]
        for j, lag in enumerate(LAGS):
            if len(old) > lag:
                for w, back in ((0, 0), (1, LATE)):
                    if len(news) > back:
                        for k in range(len(USUAL)):
                            u[w, k, j] += old[-1 - lag] * news[-1 - back][k]
    c, u = G["g"], u * p.sign
    return job, (u @ c) / (np.linalg.norm(u, axis=-1) * np.linalg.norm(c) + 1e-12)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t = time.time()
    l02.ready([0])
    f = G["fly"]
    p = Plastic(G["net"][0].twin(1), G["read"], G["lc"], 0., 1, learn=False)
    side = np.zeros(len(p.goal))
    for k, q in (("left", 1), ("right", -1)):
        for ix, s in G["read"][k]:
            side[np.searchsorted(p.goal, ix)] = q * s
    with mp.get_context("fork").Pool(4) as pool:
        r = pool.map(l04.sweep, [(0, q, s) for q in (1, -1) for s in (1, 2)])
    act = {q: np.mean([a for j, a in r if j[1] == q], axis=0) for q in (1, -1)}
    G["g"] = p.w0 * (act[1] - act[-1])[p.pre] * side[p.post]
    with mp.get_context("fork").Pool(6) as pool:
        out = dict(pool.map(look, [(b, s, 90) for b in (-1, 1) for s in (3, 4, 5)], chunksize=1))
    v = {b: np.stack([c for j, c in out.items() if j[0] == b]) for b in (-1, 1)}         # seed, late, usual, lag, credit, trace
    print("cos with the inborn command, 3 seeds each. Right push: INVERTED < 0 < normal")
    for c, credit in enumerate(CREDIT):
        for k, us in enumerate(USUAL):
            for i, tr in enumerate(TRACES):
                for j, lag in enumerate(LAGS):
                    x, y = v[-1][:, :, k, j, c, i], v[1][:, :, k, j, c, i]
                    good = "  <<" if x[:, 0].max() < 0 < y[:, 0].min() else ""
                    print(f"{credit:4s} usual {us:3.1f} trace {tr:.1f} lag {lag*STEP:.1f}  INVERTED {np.round(x[:, 0], 2)} normal {np.round(y[:, 0], 2)}   late: {np.round(x[:, 1], 2)} {np.round(y[:, 1], 2)}{good}")
    print(round(time.time() - t), "s")
