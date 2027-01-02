"""L124: does it matter that every contact counts the same, wherever it sits? The model adds up all the contacts a cell gets. L119 found that for the compass this hides how it turns. Here the same rule goes to the
whole map: a contact counts only if it sits in a region where the cell that gets it listens (more contacts in than out; a cell with less than a tenth of its contacts in such regions, where it gets the most).
Nothing is fitted. The contacts on the terminals of a cell, which here are silent, in the fly turn down what it says; that is left out.
build: the share of each connection that stays, out/lazo/listen_share.npy (two passes over the table of contacts, 900 MB).
bench: what the senses ask for, as in L120, born and with the synapses of the lives of L99.
exam: the lives of L99 as they were, in this map, without learning again: the clean minute of L73.
life: the life of L99 from birth in this map.
python -m experiments.lazo.l124 build | bench|exam|life|examlife SEEDS [seconds per stage]"""
import functools
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np

from .brain import DATA, TABLE, Fly

OUT, SHARE, FEW = Path("out/lazo/l124"), Path("out/lazo/listen_share.npy"), .1


def build():
    import pyarrow as pa
    import pyarrow.ipc as ipc
    ids = np.load(DATA / "r01b/ids.npy")
    order = np.argsort(ids)
    ranked = ids[order]
    r = ipc.open_file(pa.memory_map(str(TABLE.parent / "proofread_connections_783.feather")))
    names = {}

    def rows():
        for i in range(r.num_record_batches):
            b = r.get_batch(i)
            for k in range(0, b.num_rows, 1 << 20):
                x = b.slice(k, 1 << 20)
                at = [np.minimum(np.searchsorted(ranked, x[c].to_numpy()), len(ids) - 1) for c in ("pre_pt_root_id", "post_pt_root_id")]
                ok = (ranked[at[0]] == x["pre_pt_root_id"].to_numpy()) & (ranked[at[1]] == x["post_pt_root_id"].to_numpy())
                d = x["neuropil"].dictionary_encode()
                code = np.array([names.setdefault(q, len(names)) for q in d.dictionary.to_pylist()] + [-1])
                yield order[at[0]][ok], order[at[1]][ok], code[d.indices.fill_null(-1).to_numpy()][ok], x["syn_count"].to_numpy()[ok].astype("f4")

    inout = np.zeros((2, len(ids), 100), "f4")
    for a, z, q, n in rows():
        use = q >= 0
        np.add.at(inout[0], (z[use], q[use]), n[use])
        np.add.at(inout[1], (a[use], q[use]), n[use])
    ok = (inout[0] >= inout[1]) & (inout[0] > 0)
    mixed = (inout[0] * ok).sum(1) < FEW * inout[0].sum(1)
    ok[mixed] = False
    ok[mixed, inout[0][mixed].argmax(1)] = True
    print(len(names), "regions;", f"{(inout[0] * ok).sum() / inout[0].sum():.3f} of the contacts stay; {mixed.sum()} cells live mixed", flush=True)
    del inout
    m = Fly().graph()
    key = np.repeat(np.arange(len(ids), dtype="i8"), np.diff(m.indptr)) * len(ids) + m.indices
    assert (np.diff(key) > 0).all(), "the graph is not in order"
    kept, total = np.zeros(len(key), "f4"), np.zeros(len(key), "f4")
    for a, z, q, n in rows():
        k = a * len(ids) + z
        at = np.minimum(np.searchsorted(key, k), len(key) - 1)
        use = key[at] == k
        np.add.at(total, at[use], n[use])
        np.add.at(kept, at[use], (n * np.where(q >= 0, ok[z, q], True))[use])
    share = np.where(total > 0, kept / np.maximum(total, 1), 1).astype("f4")
    np.save(SHARE, share)
    w = np.abs(m.data)
    print(f"{(total == 0).sum()} of {len(key)} connections are not in the table and stay whole; the table has {total.sum() / w.sum():.3f} of their contacts; weighted share that stays {(share * w).sum() / w.sum():.3f};",
          f"connections gone {(share == 0).mean():.3f}", flush=True)


def ready():
    from . import l02, l68, l98, learn
    l68.ready()
    b = l02.G["net"][0]
    b.w = (b.w * np.load(SHARE)).astype("f4")
    learn.own = functools.partial(learn.own, file=Path("out/lazo/synapses_l124.f4"))
    learn.own(b.w)
    l98.setup("steady")


if __name__ == "__main__":
    os.environ.setdefault("MUJOCO_GL", "egl")
    t, arm = time.time(), sys.argv[1]
    OUT.mkdir(parents=True, exist_ok=True)
    if arm == "build":
        build()
        print(round(time.time() - t), "s")
        sys.exit()
    from . import l73, l120
    ready()
    seeds, seconds = [int(s) for s in sys.argv[2].split(",")], float(sys.argv[3]) if len(sys.argv) > 3 else 600
    old, l73.OUT = l73.OUT, OUT / "moved" if arm == "exam" else OUT          # before the fork: nothing is written over the lives of L99
    l73.OUT.mkdir(exist_ok=True)
    if arm == "exam":                                            # the lives of L99, looked at from this map
        for s in seeds:
            if not (l73.OUT / f"six_own_{s}.npz").exists():
                (l73.OUT / f"six_own_{s}.npz").symlink_to((old / f"six_own_{s}.npz").resolve())
    with mp.get_context("fork").Pool(int(os.environ.get("WORKERS", 7)), maxtasksperchild=1) as pool:
        if arm == "bench":
            R = dict(pool.imap_unordered(l120.job, [(s, "l99") for s in seeds]))
            R = np.array([R[s] for s in seeds])
            np.savez(OUT / "bench", asked=R)
            T = (R[..., 0] - R[..., 1]) / 2
            with np.load("out/lazo/l120/l99_exam_41_42_43_44_45_46_47.npz") as z:
                W = (z["asked"][..., 0] - z["asked"][..., 1]) / 2
            for p, (name, hz) in enumerate(l120.POPS):
                for k, brain in enumerate(("born", "inverted", "end")):
                    print(f"{name:>6} {hz:>3} Hz {brain:<8} {T[:, k, p].mean():6.0f} (all contacts {W[:, k, p].mean():6.0f}) | " + " ".join(f"{x:5.0f}" for x in T[:, k, p]) + f" | same sign as with all in {(np.sign(T[:, k, p]) == np.sign(W[:len(T), k, p])).sum()}")
        else:
            jobs = [("exam" if arm.startswith("exam") else "own", s, "six", seconds) for s in seeds]
            for _, seed, *r in pool.imap_unordered(l73.life if arm == "life" else l73.exam, jobs, chunksize=1):
                print(f"{arm} {seed}" + (f"  without pull, first, second: born {r[0][0]}" if arm.startswith("exam") else ""))
                for k, name in enumerate(l73.STAGES):
                    print(f"    {name:<10} " + (f"exam {r[0][k + 1]}" if arm.startswith("exam") else f"in front by fifths {r[0][k]}"), flush=True)
    print(round(time.time() - t), "s")
