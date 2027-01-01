"""Which synapses carry what the L06 lives learned? Lives that learned against lives that did not and yoked ones. Reads files, runs nothing."""
import sys

import numpy as np
import pandas as pd

from .brain import Fly, Spikes
from .learn import Plastic

READ = dict(DNa01=1, DNa02=1, DNb05=1, DNg13=1, DNb06=-1)
LEARNED = ["constant_0_21", "constant_0_22", "constant_0_23", "constant_0_26", "constant_0_27", "constant_0_1", "constant_0_2", "constant_0_3"]
FAILED = ["constant_0_24", "constant_0_25", "yoked_0_22", "yoked_0_23", "yoked_0_24", "yoked_0_25", "yoked_0_26", "yoked_0_27"]


def table():
    f = Fly()
    net = Spikes(f.graph())
    read = {k: [(f.pick(c, k), s) for c, s in READ.items()] for k in ("left", "right")}
    p = Plastic(net, read, f.pick("LC10a"), 0., 1, learn=False)
    load = lambda names: np.array([np.log2(np.load(f"out/lazo/l06/{n}.npz")["m"]) for n in names])
    good, bad = load(LEARNED), load(FAILED)
    d = pd.DataFrame(dict(pre=p.pre, type=f.type[p.pre], kind=f.kind[p.pre], side=f.side[p.pre], post=f.type[p.goal[p.post]], pside=f.side[p.goal[p.post]],
                          mv=p.w0, good=good.mean(0), bad=bad.mean(0), same=np.abs(np.sign(good).sum(0)) / len(good),
                          t=(good.mean(0) - bad.mean(0)) / np.sqrt(good.var(0, ddof=1) / len(good) + bad.var(0, ddof=1) / len(bad) + 1e-4)))
    return d, good, bad


if __name__ == "__main__":
    d, good, bad = table()
    print("synapses", len(d), "| changed by more than a quarter in every learned life, same direction:", int(((np.abs(good) > .32).all(0) & (d.same == 1)).sum()),
          "| the same count in the failed ones:", int(((np.abs(bad) > .32).all(0) & (np.abs(np.sign(bad).sum(0)) == len(bad))).sum()))
    d["shift"] = d.mv * (2 ** d.good - 1)                       # mV per spike that learning added or took
    d["cross"] = np.where(d.side == d.pside, "same side", "other side")
    k = d[(d.same == 1) & (d.good.abs() > .3)]
    g = k.groupby(["type", "cross", "post"]).agg(n=("mv", "size"), mv=("mv", "sum"), shift=("shift", "sum"), good=("good", "mean"), bad=("bad", "mean"))
    print(g.reindex(g["shift"].abs().sort_values(ascending=False).index).head(24).round(2).to_string())
    c = np.corrcoef(np.r_[good, bad])
    n = len(good)
    print("likeness of the changes: between learned lives", round(float(c[:n, :n][np.triu_indices(n, 1)].mean()), 2), "| learned with failed", round(float(c[:n, n:].mean()), 2),
          "| between failed", round(float(c[n:, n:][np.triu_indices(len(bad), 1)].mean()), 2))
