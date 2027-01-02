"""L08: can the wiring itself make the turns that were given so far? Uncoordinated background spikes in the central cells that
reach the ten steering cells directly, and what comes out: do left and right take turns, how strongly, for how long."""
import sys
import time

import numpy as np

from .brain import Fly, Spikes

READ = dict(DNa01=1, DNa02=1, DNb05=1, DNg13=1, DNb06=-1)
STEP = 20.                                                      # ms


def inputs(fly, graph, least=5):
    """central cells with at least `least` contacts onto a steering cell"""
    d = fly.pick(list(READ))
    c = np.asarray(abs(graph[:, d]).max(1).todense()).ravel()
    return np.flatnonzero((c >= least) & (fly.kind == "central"))


def turns(net, fly, cells, hz, seed, seconds=20):
    w = net.twin(seed)
    w.run(500, cells, hz)
    r = np.zeros((round(seconds * 1e3 / STEP), 2))
    read = [[(k, fly.pick(c, s)) for c, k in READ.items()] for s in ("left", "right")]
    total = np.zeros(fly.n)
    for t in range(len(r)):
        n = w.run(STEP, cells, hz)
        total += n
        r[t] = [sum(k * n[i].mean() for k, i in side) / STEP * 1e3 for side in read]
    a = np.exp(-STEP / 50.)                                     # the 50 ms filter of the readout
    for t in range(1, len(r)):
        r[t] = a * r[t - 1] + (1 - a) * r[t]
    d = r[:, 0] - r[:, 1]
    x = d - d.mean()
    ac = np.array([1.] + [(x[k:] * x[:-k]).mean() / max(x.var(), 1e-9) for k in range(1, 60)])
    last = np.flatnonzero(ac < 1 / np.e)
    return dict(both=round(float(r.mean()), 1), lean=round(float(d.mean()), 1), swing=round(float(d.std()), 1),
                sides=round(float(np.corrcoef(r.T)[0, 1]), 2) if r.std(0).min() > 0 else float("nan"),
                lasts=round(float(last[0] * STEP / 1e3), 2) if len(last) else 9.99, brain=round(float(total.sum() / fly.n / seconds), 2))


if __name__ == "__main__":
    t0, f = time.time(), Fly()
    for wiring in [int(a) for a in sys.argv[1].split(",")]:
        g = f.graph(wiring)
        net, cells = Spikes(g), inputs(f, g)
        print("wiring", wiring, "| cells given background", len(cells), flush=True)
        for hz in [float(a) for a in sys.argv[2].split(",")]:
            for seed in (1, 2):
                print("  ", hz, "Hz seed", seed, turns(net, f, cells, hz, seed), flush=True)
    print(round(time.time() - t0), "s")
