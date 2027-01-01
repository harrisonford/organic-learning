"""The lines by which a body reports to the fly's brain, and what each would lend (bench, no cord, no robot).

F16 gave the robot one sense of its own body (touch at the front, through the ascending pair `AN_LAL_1`) and the cord learned to back up
with it; the visual types that fire the same output cells then backed the robot up without ever being lived. Here every such line of the
map is fired by programme, both sides at 100 Hz: each type of ascending cell (they come up from the body's cord) and of mechanosensory
cell of the head. For each, which of the 1,303 output cells answer. Kept in out/fable/sentidos/suben.npz for `python -m ... suben read`.

python -m experiments.fable.suben            fire them all (some 20 minutes on one core)
python -m experiments.fable.suben read       the tables
python -m experiments.fable.suben lado       the same lines with the left side alone, then the right alone: out/fable/sentidos/suben_lado.npz
                                             (rate[line, side, output cell]; asked for by the ideas line, to test a prediction of theirs)
"""
import sys

import numpy as np
import pandas as pd

from experiments.lazo.brain import TABLE

OUT = "out/fable/sentidos/suben.npz"
LEAST = 5.                                       # Hz from which an output cell counts as answering


def lines(f):
    """name -> cells, for every type of ascending cell and of mechanosensory cell that has cells on both sides"""
    cls = pd.read_csv(TABLE, sep="\t", usecols=["root_id", "cell_class"], low_memory=False).set_index("root_id").reindex(f.ids).cell_class.fillna("").to_numpy(str)
    ok = np.isin(f.side, ("left", "right")) & (f.type != "") & (np.isin(f.kind, ("ascending", "sensory_ascending")) | ((f.kind == "sensory") & (cls == "mechanosensory")))
    out = {}
    for t in np.unique(f.type[ok]):
        c = np.flatnonzero(ok & (f.type == t))
        if len(set(f.side[c])) == 2:
            out[str(t)] = c
    return out


if __name__ == "__main__":
    if "lado" in sys.argv:
        from .f01 import G, ready
        from .f06 import own
        from .sentidos import fire
        ready([0])
        f, dn = G["fly"], G["dn"]
        brain, todo = own(G["net"][0], 3001), lines(f)
        rate = np.array([[fire(brain, c[f.side[c] == s], 100., dn, seconds=2.) for s in ("left", "right")] for c in todo.values()], "f4")
        np.savez_compressed(OUT.replace("suben", "suben_lado"), names=np.array(list(todo)), cells=np.array([[int((f.side[c] == s).sum()) for s in ("left", "right")] for c in todo.values()]),
                            kind=np.array([f.kind[c[0]] for c in todo.values()]), rate=rate, dn=dn, side=f.side[dn])
        sys.exit(print("kept", rate.shape))
    if "read" not in sys.argv:
        from .f01 import G, ready
        from .f06 import own
        from .sentidos import fire
        ready([0])
        f, dn = G["fly"], G["dn"]
        brain, todo = own(G["net"][0], 3001), lines(f)
        print(len(todo), "lines,", sum(len(c) for c in todo.values()), "cells", flush=True)
        rate = np.array([fire(brain, c, 100., dn, seconds=2.) for c in todo.values()], "f4")
        np.savez_compressed(OUT, names=np.array(list(todo)), cells=np.array([len(c) for c in todo.values()]), kind=np.array([f.kind[c[0]] for c in todo.values()]), rate=rate, dn=dn)
    z, v = np.load(OUT), np.load("out/fable/sentidos/tacto.npz")
    names, rate, cells, kind = [str(x) for x in z["names"]], z["rate"], z["cells"], z["kind"]
    from experiments.lazo.brain import Fly
    f = Fly(); dnames = f.type[z["dn"]]
    on = rate > LEAST
    print(f"{len(names)} lines fired. Lines that make at least one output cell answer: {int(on.any(1).sum())}; at least ten: {int((on.sum(1) >= 10).sum())}")
    print(f"output cells that answer to at least one line: {int(on.any(0).sum())} of {rate.shape[1]}; to lines of at most ten cells: {int(on[cells <= 10].any(0).sum())}")
    vis = dict(zip([str(x) for x in v["types"]], v["rate"]))
    lived = vis["LC10a"] > LEAST
    print(f"for comparison: LC10a (both sides) makes {int(lived.sum())} answer; the touch pair {int((v['touch'] > LEAST).sum())}; the fifteen visual types together {int((np.array(list(vis.values())) > LEAST).any(0).sum())}")
    # what each line would lend: the share of its own answer that each visual type also fires
    share = {k: rate @ r / np.maximum((rate * rate).sum(1), 1e-9) for k, r in vis.items()}
    order = np.argsort(-on.sum(1))
    print("\nthe thirty lines with the widest answer | cells | output cells answering | MDN Hz | giant fibre Hz | visual types that fire half or more of its answer")
    for i in order[:30]:
        lends = sorted(((share[k][i], k) for k in vis if share[k][i] >= .5), reverse=True)
        print(f"  {names[i]:22s} {kind[i][:9]:9s} {cells[i]:4d} | {int(on[i].sum()):3d} | {rate[i][dnames == 'MDN'].mean():5.1f} | {rate[i][dnames == 'DNp01'].mean():5.1f} | " + ", ".join(f"{k} {s:.2f}" for s, k in lends))
    print("\nfor each visual type: the lines whose answer it fires most (share of the line's answer; lines with ten or more output cells answering)")
    wide = on.sum(1) >= 10
    for k in vis:
        best = sorted(((share[k][i], names[i], int(on[i].sum())) for i in np.flatnonzero(wide)), reverse=True)[:4]
        print(f"  {k:6s} " + ", ".join(f"{n} {s:.2f} ({c})" for s, n, c in best))
