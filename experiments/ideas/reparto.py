"""After the Fable line's F52: when a cord grows with more eye, where does hunger's push go? Reads what that line kept; fires nothing, loads no map.
Output cells by who fires them on its bench, over 5 Hz: hunger alone (CL210 at 100 Hz, dulce_CL210.npz), the eye of either side (LC10a at 100 Hz, visual.npz).
Hunger's push is what hunger alone fires times the saved cord, forward minus back units (as its f19_empuje.py), here split by class of output cell,
for the cords raised with half the eye, the usual eye and twice the eye (seeds 91 to 97). Also what each life's record keeps of the nest (meals begun, time tasting).
python reparto.py FABLE_OUT [f53 [order] | f54]      python reparto.py fake"""
import json
import sys
from pathlib import Path

import numpy as np

FB = np.array([1, -1, 1, -1.])                                   # units of the free rover: left forward, left back, right forward, right back
REARED = (("half", "f52_mitad"), ("usual", "f22"), ("twice", "f52_doble"))
F53 = (("shut, then open", "f53_ciego_ve"), ("open, then shut", "f53_ve_ciego"))
F54 = (("half", "f54_mitad"), ("usual", "f54_uno"), ("twice", "f54_doble"))            # the Fable line's repeat of F52 on seeds never run (101 to 107)
HALF, USUAL = 2.91, 1.44                                          # the shared cells' sums in the cords raised with half and with the usual eye (this script, 05:16)
SEEDS = range(91, 98)


def classes(alone, eye):
    h, e = alone > 5, (eye > 5).any(0)
    return {"only hunger": h & ~e, "hunger and the eye": h & e, "only the eye": e & ~h, "neither": ~h & ~e}


def push(s, alone, sign, who):
    w = np.maximum(s, 0)
    w = w.sum(0) if w.ndim == 3 else w
    return float(FB @ (w[:, who] @ (alone[who] * sign[who] / 100)))


def halves(s, alone, sign, who):
    """what hunger alone asks of the forward units and of the back units through these output cells (the push is the first minus the second)"""
    w = np.maximum(s, 0)
    w = w.sum(0) if w.ndim == 3 else w
    u = w[:, who] @ (alone[who] * sign[who] / 100)
    return float(u[0] + u[2]), float(u[1] + u[3])


def order(alone, eye, sign, cords, fresh=False):
    """H30: between the two orders of F53, in the cells hunger shares with the eye: is the missing push forward contact gone or back contact added?"""
    who = classes(alone, eye)["hunger and the eye"]
    part = {r: np.array([halves(s, alone, sign, who) for s in cs]) for r, cs in cords.items()}        # reared -> seed x (forward, back)
    for r, v in part.items():
        print(f"   {r:15s} | forward " + " · ".join(f"{x:+.2f}" for x in v[:, 0]) + f" (sum {v[:, 0].sum():+.2f}) | back " + " · ".join(f"{x:+.2f}" for x in v[:, 1]) + f" (sum {v[:, 1].sum():+.2f})")
    last, first = part["shut, then open"], part["open, then shut"]                                   # the eye comes last; hunger alone comes last
    gone, added = first[:, 0].sum() - last[:, 0].sum(), last[:, 1].sum() - first[:, 1].sum()
    share = gone / (gone + added)
    print(f"with the eye last, against hunger last: forward push missing {gone:+.2f}, back push added {added:+.2f}; share that is forward push missing {share:.2f}")
    print(f"1. more than half is forward push missing: {share:.2f} -> {'met' if share > .5 else 'failed'}")
    b, f = int((last[:, 1] > first[:, 1]).sum()), int((last[:, 0] < first[:, 0]).sum())
    print(f"2. the back part is larger with the eye last, in 6 seeds of 7: {b} -> {'met' if b >= 6 else 'failed'}")
    print(f"3. the forward part is smaller with the eye last, in 6 of 7: {f} -> {'met' if f >= 6 else 'failed'}")
    if fresh:                                                                                         # the bets written before the Fable line's F56 (the same two orders, seeds 101 to 107)
        print(f"F56, 1. hunger last sums 1.0 or more over the eye last: {gone + added:+.2f} -> {'met' if gone + added >= 1 else 'failed'}")
        print(f"F56, 2. the share that is forward push missing is between 0.35 and 0.65: {share:.2f} -> {'met' if .35 <= share <= .65 else 'failed'}")
        print(f"F56, 3. the forward part is smaller with the eye last, in 6 seeds of 7: {f} -> {'met' if f >= 6 else 'failed'}")
        print(f"what kills 'half and half': the share under 0.2 or over 0.8 -> {'met' if not .2 <= share <= .8 else 'not met'}")
    return part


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
            print(f"   raised with {r:15s} | " + " · ".join(f"{x:+.2f}" for x in p) + f" | sum {sum(p):+.2f}, over zero in {sum(x > 0 for x in p)} of {len(p)}")
    whole = {r: sum(push(s, alone, sign, np.ones(len(alone), bool)) for s in cs) for r, cs in cords.items()}
    print("all cells, sum of the seven: " + ", ".join(f"{r} {v:+.2f}" for r, v in whole.items()))
    if "half" not in cords:                                      # the Fable line's F53: the eye shut for one half of the nest, in both orders
        a, b = tot["hunger and the eye", "shut, then open"], tot["hunger and the eye", "open, then shut"]
        print(f"the cells hunger shares with the eye, sum of the seven: shut then open {a:+.2f}, open then shut {b:+.2f} (raised with half the eye {HALF:+.2f}, the usual {USUAL:+.2f})")
        print(f"1. both orders within 0.8 of {HALF:+.2f}: {abs(a - HALF):.2f} and {abs(b - HALF):.2f} -> {'met' if max(abs(a - HALF), abs(b - HALF)) <= .8 else 'failed'}")
        print(f"2. the two orders differ by less than 0.8: {abs(a - b):.2f} -> {'met' if abs(a - b) < .8 else 'failed'}")
        print(f"what kills 'the lessons add up': shut then open ends at {USUAL:+.2f} or below -> {'met' if a <= USUAL else 'not met'}")
        return tot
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
    h, u, w = (tot["hunger and the eye", r] for r in ("half", "usual", "twice"))
    line = h + (w - h) / 3                                        # a straight line in the amount of eye (0.5, 1, 2) gives this at the usual eye
    below = sum(push(s, alone, sign, cl["hunger and the eye"]) < 0 for s in cords["twice"])
    print(f"the shared cells against the amount of eye: half {h:+.2f}, usual {u:+.2f}, twice {w:+.2f}; a straight line gives {line:+.2f} at the usual eye, off by {abs(u - line):.2f} -> {'within 0.5' if abs(u - line) <= .5 else 'not within 0.5'}")
    print(f"the shared cells raised with twice the eye are below zero in {below} of {len(cords['twice'])}")
    return kept


if __name__ == "__main__":
    if "fake" in sys.argv:                                       # four output cells: only hunger, shared, only the eye, neither
        alone, eye, sign = np.array([50., 50, 0, 0]), np.array([[0., 50, 50, 0], [0., 0, 0, 0]]), np.ones(4)
        fwd = lambda a, b: np.array([[a, b, 0, 0], [0, 0, 0, 0], [a, b, 0, 0], [0, 0, 0, 0.]])      # forward contact on cells 0 and 1
        back = np.array([[0, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0], [0, 1, 0, 0.]])                  # back contact on cell 1
        cords = {"half": [fwd(1, 1)] * 2, "usual": [fwd(1, .5)] * 2, "twice": [fwd(1, 0) + back] * 2}
        kept = report(alone, eye, sign, cords)
        assert abs(kept["only hunger"] - 1) < 1e-9 and abs(kept["hunger and the eye"] + 1) < 1e-9, kept
        got = order(alone, eye, sign, {"shut, then open": cords["twice"], "open, then shut": cords["half"]})
        assert np.allclose(got["open, then shut"].sum(0), [2, 0]) and np.allclose(got["shut, then open"].sum(0), [0, 2]), got
        sys.exit(print("fake: as expected"))
    out = Path(sys.argv[1])
    z, v = np.load(out / "sentidos/dulce_CL210.npz"), np.load(out / "sentidos/visual.npz")
    assert (z["dn"] == v["dn"]).all()
    cords, nest = {}, {}
    new = "f54" in sys.argv or "f56" in sys.argv                 # the Fable line's repeats on seeds never run (101 to 107): F54 of F52, F56 of F53
    for r, folder in (F53 if "f53" in sys.argv or "f56" in sys.argv else F54 if "f54" in sys.argv else REARED):
        cords[r], nest[r] = [], []
        for seed in (range(101, 108) if new else SEEDS):
            c, j = np.load(out / "f19" / folder / f"azucar_libre_{seed}.npz"), json.load(open(out / "f19" / folder / f"azucar_libre_{seed}.json"))
            assert (c["dn"] == z["dn"]).all()
            got = push(c["s"], z["alone"], v["sign"], np.ones(len(z["alone"]), bool))
            assert abs(got - j["push"]["net"]) < .02, (r, seed, got, j["push"]["net"])                  # the same number that line reports
            cords[r].append(c["s"]), nest[r].append(j["nest"])
    eye = v["rate"][[str(t) for t in v["types"]].index("LC10a")]
    if "order" in sys.argv:
        sys.exit(order(z["alone"], eye, v["sign"], cords, "f56" in sys.argv) and None)
    report(z["alone"], eye, v["sign"], cords, nest)
