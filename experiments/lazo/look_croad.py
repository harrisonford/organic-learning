"""A probe, nothing learns: through which road does LC10c help? With LC10c driven beside LC10a the newborn robot leaves a dot 10 to 19 deg nearer under a pull (look_lc10which). In the map LC10c gives
AOTU025 (the coarse road) 0.248 of what it receives and AOTU019 (the fine road) 0.041 (look_hears), and the coarse road raised by hand did not help (look_gain). Here, the same look with:
a            the eye as it is                      ac            LC10a and LC10c
a -fine      AOTU019 silenced                      ac -fine      the same, with LC10a and LC10c
a -coarse    AOTU025 silenced                      ac -coarse    the same, with LC10a and LC10c
ac -both     LC10a and LC10c, and what LC10c says to AOTU019 and AOTU025 set to zero (the two roads still hear LC10a)
Silenced = everything the cell says is set to zero (look_roads).
python -m experiments.lazo.look_croad FOLDER_OF_F03_LIVES [cords]
python -m experiments.lazo.look_croad FOLDER_OF_F03_LIVES map        only a count in the map: whom LC10a and LC10c talk to, and how much of what those say goes to the steering cells"""
import gc
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from . import l02, l68, l88, l98, l123, l129, l132
from .l136 import steps
from .l138 import NEAR, SECONDS, START
from .l142 import PULL, Robot
from .look_lc10 import Whole, extra

G, OUT = l02.G, Path("out/lazo/look_croad")
C, ROADS = ("LC10c",), ("AOTU019", "AOTU025")
ARMS = [("a", (), (), False), ("ac", C, (), False), ("a -fine", (), ROADS[:1], False), ("ac -fine", C, ROADS[:1], False),
        ("a -coarse", (), ROADS[1:], False), ("ac -coarse", C, ROADS[1:], False), ("ac -both", C, (), True)]   # name, classes driven beside LC10a, cells silenced, LC10c cut from the two roads


def probe(seed):
    rider, pull = l123.Rider(seed, True), (1 if seed % 2 else -1) * PULL
    l129.awake(seed, l88.RATE)
    p = l132.rule("quick", seed)                                  # for its brain and its steering cells; it never learns here
    b, kept, kinds = p.b, {}, G["fly"].type.astype(str)
    rows = lambda cells: np.concatenate([np.arange(b.ptr[c], b.ptr[c + 1]) for c in cells]) if len(cells) else np.zeros(0, int)
    roads, n_cut = np.flatnonzero(np.isin(kinds, ROADS)), 0
    for arm, classes, silent, cut in ARMS:
        cells = extra(classes)
        i = rows(np.flatnonzero(np.isin(kinds, silent)))
        if cut:
            i = rows(cells)
            i = i[np.isin(b.dst[i], roads)]
            n_cut = len(i)
        old, out = b.w[i].copy(), []
        b.w[i] = 0
        for k in (1, 0):
            for s in (1, -1):
                r = Robot(b, rider, p.goal, k * pull)
                r.eye = Whole(r.eye, cells)
                b.rest()
                out.append([r.step(s * START) for _ in range(steps(SECONDS))])
        b.w[i] = old
        kept[arm] = np.reshape(out, (2, 2, -1))                   # pull (the cord's, none) x side x step
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(OUT / f"{seed}.npz", pull=pull, n_cut=n_cut, **kept)
    return seed, pull, n_cut, kept


def count():
    """in the map alone: whom the robot's eye and LC10c talk to"""
    f, b = G["fly"], G["net"][0]
    kinds = f.type.astype(str)
    goal = np.unique(np.concatenate([ix for k in G["map"].values() for ix, _ in k]))
    steer = np.zeros(b.n, bool)
    steer[goal] = True
    src, size = np.repeat(np.arange(b.n, dtype="i4"), np.diff(b.ptr)), np.abs(b.w)
    said, got = np.bincount(src, size, b.n), np.bincount(b.dst, size, b.n)
    to_steer = np.bincount(src, size * steer[b.dst], b.n)       # of what each cell says, what lands on the 45 steering cells
    for word, cells in (("LC10a, the robot's eye", G["lc"]), ("LC10c", extra(C))):
        m = np.zeros(b.n, bool)
        m[cells] = True
        says = m[src]
        to, sz, d = kinds[b.dst[says]], size[says], b.dst[says]
        total = sz.sum()
        print(f"\n{word}: {len(cells)} cells, {int(says.sum())} synapses | of all they say, straight to steering cells: {sz[steer[d]].sum() / total:.4f}")
        rows = sorted(((sz[to == t].sum() / total, t) for t in np.unique(to)), reverse=True)[:14]
        print("  by type: share of all they say | share of all that type receives | share of what that type says that lands on steering cells")
        for v, t in rows:
            k = kinds == t
            print(f"    {t or '(no type)':<12} {v:.3f} | {sz[to == t].sum() / max(got[k].sum(), 1e-12):.3f} | {to_steer[k].sum() / max(said[k].sum(), 1e-12):.3f}")
    print(flush=True)


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t0, G["folder"] = time.time(), sys.argv[1]
    word = sys.argv[2] if len(sys.argv) > 2 else "21,22,23"
    l68.ready()
    l98.setup("steady")
    G["map"] = {s: [(ix, 1)] for s, ix in l129.steers().items()}
    if word == "map":
        count()
        print(round(time.time() - t0), "s")
        sys.exit()
    gc.collect()
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 3)), maxtasksperchild=1) as pool:
        for seed, pull, n_cut, kept in pool.imap_unordered(probe, [int(x) for x in word.split(",")], chunksize=1):
            print(f"\ncord {seed} | pull {pull:+.0f} | synapses of LC10c onto the two roads: {n_cut} | left/right: held at deg (* = sd of 20 or more), share within {NEAR:.0f} deg, sd | {round(time.time() - t0)} s")
            for k, tag in enumerate(("pulled", "no pull")):
                row = []
                for name in kept:
                    t = kept[name][k][:, steps(2.):]
                    row.append(f"{name} {'/'.join(f'{np.median(x):+.0f}' + ('*' if x.std() >= 20 else '') for x in t)}, {'/'.join(f'{(np.abs(x) < NEAR).mean():.2f}' for x in t)}, {'/'.join(f'{x.std():.0f}' for x in t)}")
                print(f"  {tag} | " + " | ".join(row), flush=True)
    print(round(time.time() - t0), "s")
