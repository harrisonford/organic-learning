"""H6: how much of the fly's brain can be cut away before the turns it never practised are lost? With spikes: the plasticity line's cells and engine, the Fable line's bench.
No robot, nothing learns. One side of an eye type fires at 100 Hz for 2 s, alone, and the turn is read through two cords that line finished with LC10a as the only sense,
in units of what LC10a of one side asks at 20 Hz through the WHOLE brain. A turn is kept if it goes the right way by more than .1 in both cords.
The eye cells and the output cells are never cut: they are the cables of the scrap. The inside of the optic lobes goes in every cut but "contacts".
Ways to cut (share kept): contacts by lot, cells by lot, a lump (the cells nearest to one drawn by lot, as a block of tissue), path: the cells that carry the
turns, and blocks: two lumps, one a side, where those cells are the densest. The last two look at the whole brain to choose: what a cell fired there x how much of the
turning cells' input it is, direct or through one cell.
"fed": every cell scales what it still gets back up to the contacts it was born with, ten times at most (synaptic scaling, one local rule).
"fedin": the same, without making up for what came from inside the optic lobes. "fedei": as fedin, excitation and brake each to its own count.
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB. "whole" goes first: it writes WHOLE.npz.
"contacts" takes "inside" (only contacts made by inside cells are lost) or "cable" (only those made by the eye cells and the output cells).
  recorte.py WHOLE.npz CORD.npz CORD.npz whole | whole2 | contacts .5 [fed] [seed] | cells .5 [fed] [seed] | lump .5 [fed] [seed] | path .03 [fed]"""
import sys
from concurrent.futures import ThreadPoolExecutor

import numpy as np

from experiments.lazo.brain import Fly, Spikes

AWAY, TOWARDS = ("LPLC2", "LPLC1", "LC4", "LC6", "LC16", "LC15", "LC22", "LC12"), ("LC10a", "LC10d")
WAY, THREADS = np.array([-1, 1, 1, -1]), 3


def fire(brain, drives, first=3001, ms=2000):
    """mean rate of every cell for each drive (cells, Hz). Worlds share the wiring and have their own state"""
    def one(k):
        b = brain.twin(first + k)
        b.run(ms / 4, *drives[k])
        return (b.run(ms, *drives[k]) * 1e3 / ms).astype("f4")
    with ThreadPoolExecutor(THREADS) as pool:
        return np.stack(list(pool.map(one, range(len(drives)))), 1)


def asks(r, pull):
    """r: output cell x (type, side). Turn towards the side that fires, mean of the two sides; one row a type, one column a cord"""
    t = np.stack([p @ r for p in pull], 1)
    return (t[0::2] - t[1::2]) / 2


if __name__ == "__main__":
    store, job = sys.argv[1], sys.argv[4:]
    what, fed, seed = job[0], next((a for a in job if a.startswith("fed")), ""), next((int(a) for a in job[2:] if a.isdigit()), 0)
    share = float(job[1]) if what in ("contacts", "cells", "lump", "path", "blocks") else 1.
    fly, rng = Fly(), np.random.default_rng(seed)
    m, dn, sign = fly.graph(), np.load(sys.argv[2])["dn"], fly.sign()
    dn = np.flatnonzero(np.isin(fly.ids, dn)) if dn.max() > fly.n else dn
    pull = [WAY @ np.maximum(np.load(p)["s"], 0) * sign[dn] / 100 for p in sys.argv[2:4]]
    m.data = m.data.astype("f4")
    types, n = AWAY + TOWARDS, fly.n
    drives = [(fly.pick(t, s), 100.) for t in types for s in ("left", "right")]
    full, row = m.data, np.repeat(np.arange(n), np.diff(m.indptr))
    heard = np.where((fly.kind == "optic")[row], 0, full) if fed in ("fedin", "fedei") else full      # these two do not make up for the optic lobes, silent in this bench
    born, born2 = np.bincount(m.indices, np.abs(heard), n), {s: np.bincount(m.indices, np.maximum(heard * s, 0), n) for s in (1, -1)}
    del row, heard, full
    keep, cable = np.ones(n, bool), np.isin(fly.kind, ("visual_projection", "descending"))
    inner = np.flatnonzero(~cable & (fly.kind != "optic"))
    if what in ("cells", "lump", "path", "blocks"):
        keep[~cable] = False
    if what == "cells":
        keep[rng.choice(inner, round(share * len(inner)), replace=False)] = True
    elif what == "lump":
        at = fly.cells[["pos_x", "pos_y", "pos_z"]].to_numpy(float) * [4, 4, 40]
        centre = at[rng.choice(inner[fly.kind[inner] == "central"])]
        keep[inner[np.argsort(np.linalg.norm(at[inner] - centre, axis=1))[:round(share * len(inner))]]] = True
    elif what in ("path", "blocks"):
        top, want = np.load(store)["top"], np.zeros(n, "f4")
        want[dn] = np.abs(pull[0]) + np.abs(pull[1])
        want /= np.maximum(1, born)
        size = abs(m)
        one = size @ want
        use = top * (one + size @ (one / np.maximum(1, born)))
        if what == "path":
            keep[inner[np.argsort(-use[inner])[:round(share * len(inner))]]] = True
            if "names" in job:
                count = {}
                for i in np.flatnonzero(keep & ~cable):
                    count.setdefault((fly.type[i] or f"(no type, {fly.kind[i]})", fly.tx[i]), []).append(fly.side[i][:1])
                print("  kept: " + ", ".join(f"{t} {tx[:4]} {''.join(sorted(v))}" for (t, tx), v in sorted(count.items(), key=lambda x: -len(x[1]))))
        else:                                                                       # one block a side, where the cells that carry the turns are the densest
            at, best = fly.cells[["pos_x", "pos_y", "pos_z"]].to_numpy(float) * [4, 4, 40], inner[np.argsort(-use[inner])[:1571]]
            for side in ("left", "right"):
                here, good = inner[fly.side[inner] == side], best[fly.side[best] == side]
                size_of = round(share * len(inner) / 2)
                near = [here[np.argpartition(((at[here] - at[c]) ** 2).sum(1), size_of)[:size_of]] for c in rng.choice(good, 150, replace=False)]
                block = max(near, key=lambda b: np.isin(b, good).sum())
                keep[block] = True
                print(f"  {side}: block of {len(block)} cells, {np.isin(block, good).sum()} of the {len(good)} that carry the turns; radius {np.sqrt(((at[block] - at[block].mean(0)) ** 2).sum(1).max()) / 1e3:.0f} um")
        del size
    elif what == "contacts":
        few = np.sign(m.data) * rng.binomial(np.abs(m.data).astype(int), share).astype("f4")
        if "inside" in job or "cable" in job:                                       # only the contacts the inside cells make, or only those the eye cells make
            few = np.where(np.repeat(cable == ("cable" in job), np.diff(m.indptr)), few, m.data)
        m.data = few
    m.data *= np.repeat(keep, np.diff(m.indptr))
    m.eliminate_zeros()
    if fed:
        if fed == "fedei":                                                          # excitation and brake each back to its own count
            for s in (1, -1):
                part = m.data * s > 0
                got = np.bincount(m.indices[part], np.abs(m.data[part]), n)
                m.data[part] *= np.clip(born2[s] / np.maximum(1, got), 1, 10).astype("f4")[m.indices[part]]
        else:
            m.data *= np.clip(born / np.maximum(1, np.asarray(abs(m).sum(0)).ravel()), 1, 10).astype("f4")[m.indices]
    brain = Spikes(m)
    if what == "whole":
        ref = fire(brain, [(fly.pick("LC10a", s), 20.) for s in ("left", "right")])
        unit = asks(ref[dn], pull)[0]
    else:
        unit = np.load(store)["unit"]
    wild = int((fire(brain, drives[:1], ms=400)[:, 0] > 5).sum())                   # a brain that seizes is slow to run: it is read for 0.5 s, not 2, and says so
    r = fire(brain, drives, ms=500 if wild > 5000 else 2000, first=3001 if what != "whole2" else 9001)                     # other throws of the eye cells' spikes
    t = asks(r[dn], pull) / unit
    if what == "whole":
        np.savez_compressed(store, top=r.max(1), unit=unit, turn=t)
    way = np.array([-1] * len(AWAY) + [1] * len(TOWARDS))[:, None]
    ok = (way * t > .1).all(1)
    print(f"{'SEIZURE, read 0.5 s: ' if wild > 5000 else ''}{' '.join(a for a in job if a in ('inside', 'cable'))}{' ' if {'inside', 'cable'} & set(job) else ''}{what} {share} {fed or 'not fed'} seed {seed} | inside cells kept {keep[inner].sum()} of {len(inner)} | cells firing over 5 Hz, median of the tests {np.median((r > 5).sum(0)):.0f}"
          f" | turns kept: away {ok[:8].sum()} of 8, towards {ok[8:].sum()} of 2 | " + " ".join(f"{a} {x[0]:+.2f} {x[1]:+.2f}" for a, x in zip(types, t)))
