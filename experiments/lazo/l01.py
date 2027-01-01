"""L01: does a signal cross the brain? Six known pathways, two substrates, real and rewired. Nothing learns."""
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

from .brain import Fly, Rates, Spikes

OUT = Path("out/lazo/l01")
OTHER = {"left": "right", "right": "left"}


def pathways(f):
    sub = f.cells.cell_sub_class.fillna("").to_numpy(str)
    dn, mot = np.flatnonzero(f.kind == "descending"), np.flatnonzero(f.kind == "motor")
    for s in OTHER:
        yield "LC10a", s, f.pick("LC10a", s), f.pick("DNa02", s), dn
        yield "LC4+LPLC2", s, f.pick(["LC4", "LPLC2"], s), f.pick("DNp01", s), dn
        yield "LC16", s, f.pick("LC16", s), f.pick("MDN"), dn
        yield "HS", s, f.pick(["HSN", "HSE", "HSS"], s), f.pick("DNp15", s), dn
        yield "PFL3", s, f.pick("PFL3", s), f.pick("DNa02", OTHER[s]), dn
    yield "sugar", "both", np.flatnonzero(sub == "sugar"), f.pick("CB0701"), mot


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    f = Fly()
    rows = []
    for wiring in (0, 4901, 4902, 4903):
        g = f.graph(wiring)
        first, slow = Spikes(g), Rates(g)

        def one(job):
            name, side, src, goal, pool, seed = job
            if seed:
                w = first.twin(seed)
                w.run(200, src, 100.)
                y = w.run(1000, src, 100.) / 200.          # fraction of 200 Hz
            else:
                r = object.__new__(Rates)
                r.w, r.h = slow.w, np.zeros_like(slow.h)
                r.run(200, src)
                y = r.run(1000, src)
            mag = np.abs(y[pool])
            top = float(np.mean(mag >= np.abs(y[goal]).max())) if np.abs(y[goal]).max() > 0 else 1.
            mirror = f.pick(f.type[goal[0]], OTHER[f.side[goal[0]]]) if len(set(f.side[goal])) == 1 else []
            return dict(wiring=wiring, model="B" if seed else "A", seed=seed, path=name, side=side, n=len(src),
                        goal=float(y[goal].mean()), other=float(y[mirror].mean()) if len(mirror) else None,
                        top=top, active=int((np.abs(y) > .005).sum()), dn_active=int((mag > .005).sum()))
        jobs = [(*p, s) for p in pathways(f) for s in (0, 1, 2, 3)]
        with ThreadPoolExecutor(5) as pool:
            rows += list(pool.map(one, jobs))
        print("wiring", wiring, "done", flush=True)
    (OUT / "rows.json").write_text(json.dumps(rows))
    import pandas as pd
    t = pd.DataFrame(rows)
    t["other"] = t.other.astype(float)
    pd.set_option("display.width", 200)
    print(t.groupby(["path", "side", "model", "wiring"])[["goal", "other", "top", "active", "dn_active"]].mean().round(4).to_string())


if __name__ == "__main__":
    main()
