"""F35 · Bench: the fly's compass steering cells, through cords that never lived a compass. No robot, nothing learns; programmed firing
is a bench control.

The cords were wired in an empty grey room with the eye's LC10a as the only sense. A fly holds a course with PFL3 cells: those that project
to one side compare the heading with a goal and their firing turns the fly to that side (Westeinde et al. 2024, doi 10.1038/s41586-024-07039-2;
Mussells Pires et al. 2024, doi 10.1038/s41586-023-07006-3). DNa02, which those papers and Rayshubskiy et al. 2025 give as their way out, is the
output cell every cord of this line took first.

Each PFL3 is put in the group of the side where it makes more contacts on output (descending) cells. Fired for 3 s, one group alone, at 30 and
100 Hz: the output cells fired, and the turn asked through each cord in units of what the LC10a of one side ask at 20 Hz (+ = towards the side
the group projects to). Then PFL2 (all), and as controls EPG and FC2 of one side of the brain, and PFL1 by projection side.

python -m experiments.fable.f35_banco CORD.npz,...
"""
import sys

import numpy as np

from .cordon import FULL
from .dulce import fire
from .f01 import G, ready
from .f06 import own
from .f19 import WALK
from .sentidos import WAY, verdict

if __name__ == "__main__":
    ready([0])
    f, dn, net = G["fly"], G["dn"], G["net"][0]
    sign, brain = G["sign"][dn], own(net, 3001)
    out = np.zeros(f.n, bool)
    out[dn] = True

    def sides(i):
        t, w = net.dst[net.ptr[i]:net.ptr[i + 1]], np.abs(net.w[net.ptr[i]:net.ptr[i + 1]])
        return np.array([w[out[t] & (f.side[t] == s)].sum() for s in ("left", "right")]) / .275

    def project(types):
        """cells of these types by the side where they make more contacts on output cells"""
        c = np.flatnonzero(np.isin(f.type, types))
        n = np.array([sides(i) for i in c])
        print(f"{types[0][:4]}: {len(c)} cells; contacts on output cells, more on the left in {int((n[:, 0] > n[:, 1]).sum())}, on the right in {int((n[:, 1] > n[:, 0]).sum())}, "
              f"none or equal in {int((n[:, 0] == n[:, 1]).sum())}; of those to the left, soma on the left in {int((f.side[c[n[:, 0] > n[:, 1]]] == 'left').sum())}; contacts {n.sum(0).round()}")
        return {"left": c[n[:, 0] > n[:, 1]], "right": c[n[:, 1] > n[:, 0]]}

    halves = lambda types: {s: np.flatnonzero(np.isin(f.type, types) & (f.side == s)) for s in ("left", "right")}
    groups = dict(PFL3=project(["PFL3"]), PFL1=project(["PFL1"]), EPG=halves(["EPG"]), FC2=halves(["FC2A", "FC2B", "FC2C"]), LC10a=halves(["LC10a"]))
    go = lambda *g: fire(brain, np.concatenate([c for c, _ in g]), np.concatenate([np.full(len(c), r) for c, r in g]), 3.)[dn]
    rate = {("LC10a", 20, s): go((groups["LC10a"][s], 20.)) for s in ("left", "right")}
    for k in ("PFL3", "PFL1", "EPG", "FC2"):
        for hz in ((30, 100) if k == "PFL3" else (100,)):
            for s in ("left", "right"):
                rate[k, hz, s] = go((groups[k][s], float(hz)))
    typ, side = f.type[dn], f.side[dn]
    for (k, hz, s), r in rate.items():
        top = np.argsort(-r)[:6]
        a02 = {x: float(r[(typ == "DNa02") & (side == x)].sum()) for x in ("left", "right")}
        print(f"{k} {s:5s} {hz:3d} Hz ({len(groups[k][s])} cells): output cells over 5 Hz {int((r > 5).sum())}, summed {r.sum():.0f} Hz; DNa02 left {a02['left']:.0f} right {a02['right']:.0f}; "
              "most fired " + ", ".join(f"{typ[i] or '?'}-{side[i][:1]} {r[i]:.0f}" for i in top), flush=True)
    pfl2 = np.flatnonzero(f.type == "PFL2")
    walk = np.flatnonzero(f.type == WALK)
    rest = dict(pfl2=go((pfl2, 100.)), hungry=go((walk, 100.)), hungry_pfl2=go((walk, 100.), (pfl2, 100.)),
                hungry_pfl3=go((walk, 100.), (np.r_[groups["PFL3"]["left"], groups["PFL3"]["right"]], 100.)))
    np.savez_compressed("out/fable/sentidos/f35.npz", dn=dn, **{k: v.astype("f4") for k, v in rest.items()}, **{f"{k}_{hz}_{s}": v.astype("f4") for (k, hz, s), v in rate.items()},
                        **{f"cells_{k}_{s}": c for k, g in groups.items() for s, c in g.items()})
    paths = sys.argv[1].split(",")
    ws = [(lambda w: w.sum(0) if w.ndim == 3 else w)(np.maximum(0, np.load(p)["s"])) for p in paths]
    turn = lambda w, hz: float(WAY @ (w @ (hz * sign / FULL)))
    fwd = lambda w, hz: float(np.array([1, -1, 1, -1]) @ (w @ (hz * sign / FULL)))
    print("turn towards the side of the group, each cord (left group fires / right group fires), in units of LC10a at 20 Hz")
    for k, hz in (("PFL3", 30), ("PFL3", 100), ("PFL1", 100), ("EPG", 100), ("FC2", 100)):
        row = []
        for w in ws:
            unit = (turn(w, rate["LC10a", 20, "left"]) - turn(w, rate["LC10a", 20, "right"])) / 2
            row.append((turn(w, rate[k, hz, "left"]) / unit, -turn(w, rate[k, hz, "right"]) / unit))
        print(f"{k:4s} {hz:3d} Hz | " + " ".join(f"{a:+.2f}/{b:+.2f}" for a, b in row) + f" | {verdict(np.array(row).T)} | towards with 0.3 or more on both sides in "
              f"{sum(a >= .3 and b >= .3 for a, b in row)} of {len(row)}, under 0.1 in size on both in {sum(abs(a) < .1 and abs(b) < .1 for a, b in row)}")
    units = [(turn(w, rate["LC10a", 20, "left"]) - turn(w, rate["LC10a", 20, "right"])) / 2 for w in ws]
    print("PFL2, all, 100 Hz: turn asked (+ left), same units: " + " ".join(f"{turn(w, rest['pfl2']) / u:+.2f}" for w, u in zip(ws, units)) + f"; output cells over 5 Hz {int((rest['pfl2'] > 5).sum())}")
    print("push forward minus back, hunger alone -> with PFL2 -> with PFL3 of both sides: " + " ".join(f"{fwd(w, rest['hungry']):+.2f}->{fwd(w, rest['hungry_pfl2']):+.2f}->{fwd(w, rest['hungry_pfl3']):+.2f}" for w in ws))
