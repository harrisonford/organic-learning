"""What does the wiring do with activity of its own, no stimulus? Same small random rate in every cell."""
import sys
from concurrent.futures import ThreadPoolExecutor

import numpy as np

from . import l02
from .brain import Spikes

if __name__ == "__main__":
    l02.ready([0])
    G, rates = l02.G, [float(a) for a in sys.argv[1:]] or [.25, .5, 1., 2.]
    alt = Spikes(G["fly"].graph(4901))

    def one(job):
        wiring, own, seed = job
        w = (alt if wiring else G["net"][0]).twin(seed)
        w.run(300, own=own)
        out, tot = [], 0
        for _ in range(200):
            n = w.run(50, own=own)
            out.append([sum(s * n[ix].mean() for ix, s in G["read"][k]) / .05 for k in ("left", "right")])
            tot += n.sum()
        o = np.array(out)
        d = np.convolve(o[:, 0] - o[:, 1], np.ones(4) / 4, "same")
        return job, tot / G["fly"].n / 10, o.mean(0), d.std(), (d > 20).mean(), (d < -20).mean()
    with ThreadPoolExecutor(7) as p:
        for j, m, lr, sd, a, b in p.map(one, [(w, r, s) for w in (0, 1) for r in rates for s in (1, 2, 3)]):
            print(f"{'rewired' if j[0] else 'real   '} own {j[1]:.2f} Hz seed {j[2]}: brain {m:5.2f} Hz, steering L {lr[0]:5.1f} R {lr[1]:5.1f} Hz, sd of L-R {sd:5.1f}, time turning left {a:.2f} right {b:.2f}")
