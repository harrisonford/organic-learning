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
TRACES, LAGS = (.1, .3, 1.), (0, 5, 10)              # s of eligibility; steps between the act and its consequence


def look(job):
    size, sign, seed, seconds = job
    learn.SIZE = size
    f, lc = G["fly"], G["lc"]
    brain = G["net"][0].twin(seed)
    p = Plastic(brain, G["read"], lc, 0., seed, learn=False)
    eye, body = Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), Rover()
    rate = np.zeros(2)
    e, u, old = np.zeros((len(TRACES), len(p.slot))), np.zeros((len(TRACES), len(LAGS), len(p.slot))), []
    fired, on = np.zeros((2, len(p.goal))), np.zeros(2)
    for a in np.radians(l02.path(600 + seed, seconds)):
        body.d.mocap_pos[0] = [.55 * np.cos(a), .55 * np.sin(a), .17]
        n = brain.run(STEP * 1e3, lc, eye(body.look()) * 100., p.goal, p.own())
        now = np.array([sum(s * n[ix].mean() for ix, s in G["read"][k]) for k in ("left", "right")]) / STEP
        rate += (now - rate) * STEP / .05
        body.drive(0., sign * 3. * (rate[0] - rate[1]))
        usual = p.usual
        p.step(n)
        h = p.x[p.at] * (p.y - p.ymean)[p.post]
        for i, t in enumerate(TRACES):
            e[i] += (h - e[i]) * STEP / t
        old = (old + [e.copy()])[-max(LAGS) - 1:]
        for j, lag in enumerate(LAGS):
            if len(old) > lag:
                u[:, j] += old[-1 - lag] * (usual - p.slip)
        b = wrap(np.degrees(a) - body.heading())
        if 15 < abs(b) < 150:
            fired[int(b < 0)] += n[p.goal]
            on[int(b < 0)] += STEP
    c, u = G["g"], u * p.sign
    return job, (u @ c) / (np.linalg.norm(u, axis=2) * np.linalg.norm(c) + 1e-12), fired / np.maximum(on, STEP)[:, None], on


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
    jobs = [(z, b, s, 60) for z in (6., 15., 30.) for b in (-1, 1) for s in (1, 2)]
    with mp.get_context("fork").Pool(7) as pool:
        out = pool.map(look, jobs, chunksize=1)
    name = [f"{f.type[c]}{f.side[c][0]}" for c in p.goal]
    for (z, b, s, _), cos, hz, on in out:
        print(f"own {z:4.0f} mV body {'normal  ' if b > 0 else 'INVERTED'} seed {s}: cos (rows trace {TRACES}, columns lag {LAGS})", np.round(cos, 3).tolist())
    for z in (6., 15., 30.):
        hz = np.mean([o[2] for o in out if o[0][0] == z and o[0][1] < 0], axis=0)
        print(f"own {z:.0f} mV, Hz with dot left ", dict(zip(name, np.round(hz[0]).astype(int).tolist())))
        print(f"            Hz with dot right", dict(zip(name, np.round(hz[1]).astype(int).tolist())))
    print(round(time.time() - t), "s")
