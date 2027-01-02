"""L135: what does this brain take as bad or as good? In the fly, what teaches its learning centre is dopamine: cells called PPL1 fire with what hurts and PAM with what rewards, and what was seen or smelled at that moment changes
its meaning (L134). Which senses fire them is in the wiring. Here every line that comes into the brain from the body (ascending cells, by type) and from the senses of the head other than the eyes (taste, smell by glomerulus, heat,
humidity, touch, hearing, wind) fires by programme, both sides, 100 Hz; brain alone, nothing learns. Read: every dopamine cell, the output cells of the learning centre and the 1303 output cells of the brain.
In the model dopamine is one more excitatory contact. Here it is only read.
python -m experiments.lazo.l135 [seconds read: .6]     python -m experiments.lazo.l135 table"""
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from .brain import DATA, Fly, Spikes

OUT, G, HZ, LEAST = Path("out/lazo/l135"), {}, 100., 10.


def lines(f):
    """(name, cells) of every line with two cells or more"""
    kinds, kind = f.type.astype(str), f.kind.astype(str)
    cls, sub = f.cells.cell_class.fillna("").to_numpy(str), f.cells.cell_sub_class.fillna("").to_numpy(str)
    body, out = np.isin(kind, ("ascending", "sensory_ascending")), []
    out += [(f"body: {t}", body & (kinds == t)) for t in sorted(set(kinds[body]) - {""})]
    out += [(f"body, no type: {s or 'no class'}", body & (kinds == "") & (sub == s)) for s in sorted(set(sub[body & (kinds == "")]))]
    head = (kind == "sensory") & ~np.isin(cls, ("visual", "optic_lobes", ""))
    for c in sorted(set(cls[head])):
        if c == "olfactory":
            out += [(f"smell: {t}", head & (cls == c) & (kinds == t)) for t in sorted(set(kinds[head & (cls == c)]) - {""})]
        else:
            out += [(f"{c}: {s or 'no sub-class'}", head & (cls == c) & (sub == s)) for s in sorted(set(sub[head & (cls == c)]))]
    return [(n, np.flatnonzero(c)) for n, c in out if c.sum() >= 2]


def read(f):
    kinds, kind = f.type.astype(str), f.kind.astype(str)
    dop = np.flatnonzero(np.char.startswith(kinds, "PAM") | np.char.startswith(kinds, "PPL") | np.char.startswith(kinds, "PPM") | np.char.startswith(kinds, "PAL"))
    return np.r_[dop, np.flatnonzero(np.char.startswith(kinds, "MBON")), np.flatnonzero(kind == "descending")]


def go(job):
    k, cells, seconds = job
    b = G["net"].twin(13500 + k)                                # its own noise, the same in every run
    b.run(200, cells, np.full(len(cells), HZ))
    n = b.run(seconds * 1e3, cells, np.full(len(cells), HZ)) / seconds
    return k, n[G["keep"]], float(n[G["central"]].mean()), int((n[G["kc"]] >= 5).sum())


def table(f):
    from scipy import sparse
    kinds = f.type.astype(str)
    with np.load(OUT / "lines.npz", allow_pickle=False) as z:
        names, size, keep, hz, all_, kc = z["names"], z["size"], z["keep"], z["hz"].astype(float), z["central"], z["kc"]
    t = kinds[keep]
    m = sparse.load_npz(DATA / "r01b/counts.npz").tocsr()
    mb = np.flatnonzero(np.char.startswith(kinds, "MBON"))
    kind = np.array([n.split(":")[0].replace(", no type", "") for n in names])
    print(f"{len(names)} lines: " + ", ".join(f"{k} {int((kind == k).sum())}" for k in sorted(set(kind))))
    print(f"lines that set the whole brain firing (central cells over 2 Hz on average): {int((all_ > 2).sum())}; they are left out below")
    calm = all_ <= 2
    groups = [(p, np.flatnonzero(t == p)) for p in sorted(set(t)) if p.startswith("PPL1")] + [("PAM, all", np.flatnonzero(np.char.startswith(t, "PAM")))]
    for p, ix in groups:
        r = hz[:, ix].mean(1) * calm
        to = np.asarray(m[keep[ix]][:, mb].sum(0)).ravel()
        o = np.argsort(-to)[:3]
        who = sorted(set(kinds[mb[o]]), key=lambda q: -to[kinds[mb] == q].sum())
        hit = np.flatnonzero(r >= LEAST)
        print(f"\n{p}: {len(ix)} cells; they touch most {', '.join(f'{q} ({int(to[kinds[mb] == q].sum())})' for q in who if to[kinds[mb] == q].sum() > 0)}"
              f"\n    fired at {LEAST:.0f} Hz or more by {len(hit)} of {int(calm.sum())} lines: " + ", ".join(f"{k} {int((kind[hit] == k).sum())}" for k in sorted(set(kind[hit]))))
        for k in np.argsort(-r)[:12]:
            if r[k] >= 2:
                print(f"    {r[k]:>5.0f} Hz  {names[k]} ({size[k]} cells; Kenyon cells firing {kc[k]})")
    pam = np.flatnonzero(np.char.startswith(t, "PAM"))
    share = (hz[:, pam] >= 5).mean(1) * calm
    print(f"\nlines that fire a tenth or more of the PAM cells at 5 Hz: {int((share >= .1).sum())}: " + ", ".join(f"{names[k]} {share[k]:.2f}" for k in np.argsort(-share)[:12] if share[k] >= .1))
    for q in ("MBON27", "MBON32", "MBON35"):
        r = hz[:, t == q].mean(1) * calm
        print(f"{q} over {LEAST:.0f} Hz by {int((r >= LEAST).sum())} lines: " + ", ".join(f"{names[k]} {r[k]:.0f}" for k in np.argsort(-r)[:8] if r[k] >= LEAST))


if __name__ == "__main__":
    f = Fly()
    if "table" in sys.argv:
        table(f)
        sys.exit()
    t, seconds = time.time(), float(sys.argv[1]) if len(sys.argv) > 1 else .6
    OUT = OUT if seconds == .6 else Path("out/tmp/l135")
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = lines(f)
    if seconds != .6:
        jobs = jobs[::40]
    kinds = f.type.astype(str)
    G.update(net=Spikes(f.graph(0), 1), keep=read(f), central=np.flatnonzero(f.kind.astype(str) == "central"), kc=np.flatnonzero(np.char.startswith(kinds, "KC")))
    hz, all_, kc = np.zeros((len(jobs), len(G["keep"])), "f4"), np.zeros(len(jobs)), np.zeros(len(jobs), int)
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 4))) as pool:
        for k, n, a, c in pool.imap_unordered(go, [(k, c, seconds) for k, (_, c) in enumerate(jobs)], chunksize=4):
            hz[k], all_[k], kc[k] = n, a, c
    np.savez(OUT / "lines", names=np.array([n for n, _ in jobs]), size=[len(c) for _, c in jobs], keep=G["keep"], hz=hz.astype("f2"), central=all_, kc=kc)
    print(len(jobs), "lines,", round(time.time() - t), "s")
    table(f)
