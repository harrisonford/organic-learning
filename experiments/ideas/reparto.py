"""After the Fable line's F52: when a cord grows with more eye, where does hunger's push go? Reads what that line kept; fires nothing, loads no map.
Output cells by who fires them on its bench, over 5 Hz: hunger alone (CL210 at 100 Hz, dulce_CL210.npz), the eye of either side (LC10a at 100 Hz, visual.npz).
Hunger's push is what hunger alone fires times the saved cord, forward minus back units (as its f19_empuje.py), here split by class of output cell,
for the cords raised with half the eye, the usual eye and twice the eye (seeds 91 to 97). Also what each life's record keeps of the nest (meals begun, time tasting).
python reparto.py FABLE_OUT      python reparto.py fake"""
import json
import sys
from pathlib import Path

import numpy as np

FB = np.array([1, -1, 1, -1.])                                   # units of the free rover: left forward, left back, right forward, right back
REARED = (("half", "f52_mitad"), ("usual", "f22"), ("twice", "f52_doble"))
SEEDS = range(91, 98)


def classes(alone, eye):
    h, e = alone > 5, (eye > 5).any(0)
    return {"only hunger": h & ~e, "hunger and the eye": h & e, "only the eye": e & ~h, "neither": ~h & ~e}


def push(s, alone, sign, who):
    w = np.maximum(s, 0)
    w = w.sum(0) if w.ndim == 3 else w
    return float(FB @ (w[:, who] @ (alone[who] * sign[who] / 100)))


def report(alone, eye, sign, cords, nest=None):
    """cords: reared -> list of saved cords (one per seed)"""
    cl = classes(alone, eye)
    print("output cells: " + ", ".join(f"{k} {int(v.sum())} (hunger's Hz summed {alone[v].sum():.0f})" for k, v in cl.items()))
    tot = {}
    for k, who in cl.items():
        print(f"{k}:")
        for r, cs in cords.items():
            p = [push(s, alone, sign, who) for s in cs]
            tot[k, r] = sum(p)
            print(f"   raised with {r:5s} | " + " · ".join(f"{x:+.2f}" for x in p) + f" | sum {sum(p):+.2f}, over zero in {sum(x > 0 for x in p)} of {len(p)}")
    whole = {r: sum(push(s, alone, sign, np.ones(len(alone), bool)) for s in cs) for r, cs in cords.items()}
    print("all cells, sum of the seven: " + ", ".join(f"{r} {v:+.2f}" for r, v in whole.items()))
    kept = {k: tot[k, "twice"] / tot[k, "half"] for k in ("only hunger", "hunger and the eye")}
    print(f"kept from half to twice: only hunger {kept['only hunger']:.2f}, hunger and the eye {kept['hunger and the eye']:.2f}")
    print(f"1. the cells only hunger fires keep two thirds or more: {kept['only hunger']:.2f} -> {'met' if kept['only hunger'] >= 2 / 3 else 'failed'}")
    print(f"2. the cells hunger shares with the eye keep a third or less: {kept['hunger and the eye']:.2f} -> {'met' if kept['hunger and the eye'] <= 1 / 3 else 'failed'}")
    if nest:
        for r, rows in nest.items():
            print(f"   nest, raised with {r:5s} | meals begun " + " · ".join(str(x["begins"]) for x in rows) + f" (sum {sum(x['begins'] for x in rows)}) | share of the time tasting "
                  + " · ".join(f"{x['taste']:.3f}" for x in rows) + " | walked " + " · ".join(f"{x['walked']:.0f}" for x in rows))
        m = sum(x["begins"] for x in nest["twice"]) / max(sum(x["begins"] for x in nest["half"]), 1)
        print(f"3. the nest's meals do not explain it (twice ate two thirds or more of half): {m:.2f} -> {'met' if m >= 2 / 3 else 'failed'}")
    print(f"what kills 'the fight is inside the shared cells': the cells only hunger fires keep no more than 0.15 above the shared ones -> {'met' if kept['only hunger'] <= kept['hunger and the eye'] + .15 else 'not met'}")
    return kept


if __name__ == "__main__":
    if "fake" in sys.argv:                                       # four output cells: only hunger, shared, only the eye, neither
        alone, eye, sign = np.array([50., 50, 0, 0]), np.array([[0., 50, 50, 0], [0., 0, 0, 0]]), np.ones(4)
        fwd = lambda a, b: np.array([[a, b, 0, 0], [0, 0, 0, 0], [a, b, 0, 0], [0, 0, 0, 0.]])      # forward contact on cells 0 and 1
        back = np.array([[0, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0], [0, 1, 0, 0.]])                  # back contact on cell 1
        cords = {"half": [fwd(1, 1)] * 2, "usual": [fwd(1, .5)] * 2, "twice": [fwd(1, 0) + back] * 2}
        kept = report(alone, eye, sign, cords)
        assert abs(kept["only hunger"] - 1) < 1e-9 and abs(kept["hunger and the eye"] + 1) < 1e-9, kept
        sys.exit(print("fake: as expected"))
    out = Path(sys.argv[1])
    z, v = np.load(out / "sentidos/dulce_CL210.npz"), np.load(out / "sentidos/visual.npz")
    assert (z["dn"] == v["dn"]).all()
    cords, nest = {}, {}
    for r, folder in REARED:
        cords[r], nest[r] = [], []
        for seed in SEEDS:
            c, j = np.load(out / "f19" / folder / f"azucar_libre_{seed}.npz"), json.load(open(out / "f19" / folder / f"azucar_libre_{seed}.json"))
            assert (c["dn"] == z["dn"]).all()
            got = push(c["s"], z["alone"], v["sign"], np.ones(len(z["alone"]), bool))
            assert abs(got - j["push"]["net"]) < .02, (r, seed, got, j["push"]["net"])                  # the same number that line reports
            cords[r].append(c["s"]), nest[r].append(j["nest"])
    report(z["alone"], v["rate"][[str(t) for t in v["types"]].index("LC10a")], v["sign"], cords, nest)
