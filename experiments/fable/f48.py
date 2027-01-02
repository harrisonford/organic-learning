"""F48 · Who turns the fly's arousal state on in this model, and does it hold by itself? Bench, nothing learns, nothing moves.

1. Holding: pC1d and pC1e are fired at 100 Hz for 1 s and then left alone for 3 s.
2. Who lights it: each group of sensory cells, of cells that carry vision into the brain and of ascending cells is fired at 100 Hz for 0.5 s,
   both sides at once, and pC1d and pC1e are read in the last 0.3 s. Also the eye given to the robot (LC10a), taste, hunger and the sibling cells.
3. From the map alone: the types with most direct contacts on pC1d and pC1e.

python -m experiments.fable.f48      prints; rates saved in out/fable/sentidos/f48.npz
"""
import numpy as np

from experiments.lazo.world import STEP

from .f01 import G, ready
from .f06 import own
from .f19 import WALK, plugs

LEAST = 5.                                                         # Hz that count as firing


def fire(brain, cells, seconds, hz=100.):
    tot = np.zeros(brain.n)
    for _ in range(round(seconds / STEP)):
        tot += brain.run(STEP * 1e3, cells, np.full(len(cells), hz))
    return tot / seconds


if __name__ == "__main__":
    ready([0])
    f, net = G["fly"], G["net"][0]
    c, types = f.cells, f.type
    state = np.flatnonzero(np.isin(types, ("pC1d", "pC1e")))
    hemi = c["hemibrain_type"].fillna("").to_numpy().astype(str)
    aipg = np.flatnonzero(np.char.startswith(hemi, "aIPg"))
    central = np.flatnonzero(f.kind == "central")
    print(f"pC1d and pC1e: {len(state)} cells; cells the older map calls aIPg: {len(aipg)} ({', '.join(sorted(set(hemi[aipg])))})")

    print("\n1. holding: Hz per cell of pC1d, pC1e | aIPg | central cells over 5 Hz; fired for 1 s, then left alone")
    saved = {}
    for draw in (1, 2):
        b = own(net, 3000 + draw)
        row = []
        for label, cells, seconds in (("fired 0.5-1 s", state, .5), ("", state, .5), ("0-0.2 s after", state[:0], .2), ("0.2-0.5", state[:0], .3), ("0.5-1", state[:0], .5), ("1-3", state[:0], 2.)):
            r = fire(b, cells, seconds)
            if label:
                row.append(f"{label}: {r[state].mean():5.1f} | {r[aipg].mean() if len(aipg) else float('nan'):5.1f} | {int((r[central] > LEAST).sum()):5d}")
                saved[f"hold_{draw}_{label}"] = r.astype("f4")
        print(f"  draw {draw}  " + "   ".join(row), flush=True)

    print("\n2. who lights it: group fired at 100 Hz for 0.5 s, both sides | cells | Hz of pC1d, pC1e in the last 0.3 s (each cell)")
    groups = {"LC10a (the robot's eye)": np.flatnonzero(types == "LC10a"), "sugar taste (the plug)": plugs("azucar")[1], "bitter taste (the plug)": plugs("amargo")[1],
              "CL210 (hunger)": np.flatnonzero(types == WALK), "pC1a": np.flatnonzero(types == "pC1a"), "pC1b": np.flatnonzero(types == "pC1b"), "pC1c": np.flatnonzero(types == "pC1c"),
              "vpoEN": np.flatnonzero(types == "vpoEN"), "aIPg": aipg}
    sup, cls, sub = (c[k].fillna("").to_numpy().astype(str) for k in ("super_class", "cell_class", "cell_sub_class"))
    for kind in ("sensory", "sensory_ascending", "ascending", "visual_projection"):
        mine = np.flatnonzero(sup == kind)
        key = np.char.add(np.char.add(cls[mine], ":"), np.where(types[mine] != "", types[mine], sub[mine]))
        for k in np.unique(key):
            cells = mine[key == k]
            if len(cells) >= 4:
                groups[f"{kind} {k}"] = cells
    print(f"  {len(groups)} groups", flush=True)
    b, got = own(net, 3001), {}
    for k, cells in groups.items():
        fire(b, cells[:0], .2)                                     # silence between groups
        fire(b, cells, .2)
        got[k] = fire(b, cells, .3)[state]
    for k in list(groups)[:9]:
        print(f"  {k:26s} | {len(groups[k]):5d} | " + " ".join(f"{x:5.1f}" for x in got[k]))
    top = sorted(got, key=lambda k: -got[k].mean())
    print(f"  groups that fire pC1d or pC1e at {LEAST:.0f} Hz or more (mean of the four cells): {sum(got[k].mean() >= LEAST for k in got)} of {len(got)}; any one cell: {sum(got[k].max() >= LEAST for k in got)}")
    for k in top[:20]:
        print(f"  {k:44s} | {len(groups[k]):5d} | " + " ".join(f"{x:5.1f}" for x in got[k]))
    saved["light_names"], saved["light_hz"] = np.array(list(got)), np.array([got[k] for k in got], "f4")

    print("\n3. from the map: types with most direct contacts on pC1d and pC1e | kind | contacts (signed: minus is inhibitory) | cells")
    hit = np.flatnonzero(np.isin(net.dst, state))
    src = np.repeat(np.arange(f.n, dtype="i4"), np.diff(net.ptr))[hit]
    w = net.w[hit] / .275
    name = np.where(types[src] != "", types[src], np.char.add("(", np.char.add(hemi[src], ")")))
    tot = {}
    for n_, k_, w_ in zip(name, f.kind[src], w):
        a = tot.setdefault((n_, k_), [0., set()])
        a[0] += w_
    for (n_, k_), (w_, _) in sorted(tot.items(), key=lambda x: -abs(x[1][0]))[:25]:
        print(f"  {n_:22s} | {k_:18s} | {w_:+6.0f} | {int((types == n_).sum()) if not n_.startswith('(') else 0}")
    by_kind = {}
    for (n_, k_), (w_, _) in tot.items():
        by_kind[k_] = by_kind.get(k_, 0) + abs(w_)
    print("  by kind of cell:", ", ".join(f"{k} {v:.0f}" for k, v in sorted(by_kind.items(), key=lambda x: -x[1])))
    np.savez_compressed("out/fable/sentidos/f48", **saved)
