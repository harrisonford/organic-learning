"""L77: the rewired brains of L03 keep how many inputs each cell has but not how strong they are: the ten steering cells got a fourth of the fly's excitation.
Here every cell of a shuffled brain receives the same excitation and the same inhibition, in mV, as in the fly. Who talks to whom is the only thing left to differ.
4901-4903: the shuffles of L03. 5001 and up: new ones, every synapse keeps its sender and takes the receiver of another at random.
A factor for the whole brain is then chosen by activity alone (match.py): the one whose left-right difference, with the body held, is nearest to the fly's.
Then part A of L03: turning in place, 4 paths x 3 starts. python -m experiments.lazo.l77 4901,4902,... [paths]"""
import json
import multiprocessing as mp
import os
import resource
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l03, match
from .brain import Spikes

OUT, G, FACTORS = Path("out/lazo/l77"), l02.G, (1., 1.25, 1.5, 1.75, 2., 2.5, 3.)


def total(m):
    return [np.bincount(m.dst, np.maximum(s * m.w, 0), m.n) for s in (1, -1)]


def shuffled(name):
    f = G["fly"]
    m = Spikes(f.graph(name if name < 5000 else 0))
    if name >= 5000:
        m.dst = m.dst[np.random.default_rng(name).permutation(len(m.dst))]
    scale = [np.divide(a, b, out=np.zeros(m.n), where=b > 0) for a, b in zip(G["fair"], total(m))]
    m.w *= np.where(m.w > 0, scale[0][m.dst], scale[1][m.dst]).astype("f4")
    return m


def tell(net):
    """|left - right| in Hz, all steering, and the mean rate of the brain, with the body held while the target goes by both ways"""
    G["net"] = {(0, 1.): net}
    r = [match.one((0, 1., way))[1:] for way in (1, -1)]
    return [float(x) for x in np.mean(r, 0)[[1, 0, 2]]]


def own(_):
    return tell(G["net"][0])


def go(job):
    name, paths, like = job
    net, t = shuffled(name), time.time()
    got, birth, tried = [float(x[G["ten"]].mean()) for x in total(net)], net.w.copy(), {}
    for k in FACTORS:
        net.w[:] = birth * np.float32(k)
        tried[k] = tell(net)
        if tried[k][0] > like:
            break
    k = min(tried, key=lambda q: abs(tried[q][0] - like))
    net.w[:] = birth * np.float32(k)
    G["net"] = {name: net}
    rows = [l03.life(("A", "fair", name, s, q)) for s in paths for q in (0, 120, 240)]
    return name, got, {q: np.round(v, 1).tolist() for q, v in tried.items()}, k, rows, time.time() - t


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    names, paths, t = [int(x) for x in sys.argv[1].split(",")], [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else (21, 22, 23, 24), time.time()
    OUT.mkdir(parents=True, exist_ok=True)
    l03.OUT = OUT
    l02.ready([0])
    fly = G["net"][0]
    G.update(fair=total(fly), ten=np.concatenate([c for s in ("left", "right") for c, _ in G["read"][s]]))
    with mp.get_context("fork").Pool(1) as pool:                # never draw in the parent before a fork
        like = pool.map(own, [0])[0]
    print("fly: |L-R|, L+R, brain, Hz", np.round(like, 1).tolist(), "mV + and -", [round(float(x[G["ten"]].mean())) for x in G["fair"]], flush=True)
    out = []
    with mp.get_context("fork").Pool(min(3, int(os.environ.get("WORKERS", 3))), maxtasksperchild=1) as pool:
        for name, got, tried, k, rows, s in pool.imap_unordered(go, [(n, paths, like[0]) for n in names], chunksize=1):
            out += rows
            front = [round(float(np.mean([r["front"] for r in rows if r["seed"] == p])), 2) for p in paths]
            print(name, "mV", np.round(got).tolist(), "by factor", tried, "| factor", k, "| in front", round(float(np.mean(front)), 2), front, round(s), "s", flush=True)
            (OUT / "rows.json").write_text(json.dumps(out))
    print(round(time.time() - t), "s, peak MB: parent", *[round(resource.getrusage(w).ru_maxrss / 1024) for w in (resource.RUSAGE_SELF, resource.RUSAGE_CHILDREN)][:1], "largest child", round(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1024))
