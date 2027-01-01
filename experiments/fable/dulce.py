"""What the fly's brain does when it tastes sugar (bench, no cord, no robot).

The fly stops walking when it feeds: inhibitory cells fed by the sugar receptors switch off, in the brain, walking commands on their way
down (Sapkal et al. 2024, doi 10.1038/s41586-024-07854-7, found with the same kind of model). For a robot that should go and get its prey
this matters: a walking command that fires while the robot is hungry and falls silent at the first taste is a complaint that the fly's own
wiring quiets, and the cord's rule keeps a contact on the unit that quiets a cell.

python -m experiments.fable.dulce              the sugar receptors alone (the 32 cells of sub-class `sugar`, both sides, 100 Hz, 2 s)
python -m experiments.fable.dulce con TYPE...  each named type fired alone at 100 Hz, then with the sugar receptors: which output cells fall silent
python -m experiments.fable.dulce con TYPE... sin TYPE...   the same with the cells of the types after `sin` silenced (what they send is set to zero)
python -m experiments.fable.dulce otros TYPE   the type fired alone, then with each sub-class of taste cell of ten cells or more: is the cut sugar's alone?
python -m experiments.fable.dulce corte TYPE   how fast the cut is (sugar, then bitter, on for one second over the type firing), and keeps the
                                               two sets of output cells that F19 names: W, cut to under half by sugar; T, fired by sugar alone
"""
import sys

import numpy as np

from experiments.lazo.world import STEP

from .f01 import G, ready
from .f06 import own

LEAST = 5.


def fire(brain, cells, hz, seconds=2., skip=.5):
    """Hz of every cell of the brain"""
    brain.rest()
    n = np.zeros(brain.n)
    for t in range(round((seconds + skip) / STEP)):
        c = brain.run(STEP * 1e3, cells, hz)
        if t >= round(skip / STEP):
            n += c
    return n / seconds


if __name__ == "__main__":
    ready([0])
    f, dn = G["fly"], G["dn"]
    brain = own(G["net"][0], 3001)
    sub = f.cells.cell_sub_class.fillna("").to_numpy(str)
    sugar = np.flatnonzero(sub == "sugar")
    print(f"sugar receptors: {len(sugar)} cells, sides {dict(zip(*np.unique(f.side[sugar], return_counts=True)))}")
    if "corte" in sys.argv:
        t = sys.argv[sys.argv.index("corte") + 1]
        walk, bitter, sign = np.flatnonzero(f.type == t), np.flatnonzero(sub == "bitter"), G["sign"][dn]
        alone, taste = fire(brain, walk, np.full(len(walk), 100.))[dn], fire(brain, sugar, np.full(len(sugar), 100.))[dn]
        both = fire(brain, np.r_[walk, sugar], np.full(len(walk) + len(sugar), 100.))[dn]
        W = np.flatnonzero((alone > LEAST) & (both < alone / 2))
        T = np.flatnonzero((taste > LEAST) & ~np.isin(np.arange(len(dn)), W))
        print(f"W (cut to under half by sugar): {len(W)} cells, excitatory {int((sign[W] > 0).sum())}; T (fired by sugar alone, not in W): {len(T)} cells, "
              f"excitatory {int((sign[T] > 0).sum())}, inhibitory {int((sign[T] < 0).sum())}")
        print("W types:", ", ".join(sorted(set(f.type[dn][W]))))
        print("T types:", ", ".join(f"{k}{'(-)' if sign[T][f.type[dn][T] == k][0] < 0 else ''}" for k in sorted(set(f.type[dn][T]))))
        np.savez_compressed(f"out/fable/sentidos/dulce_{t}.npz", W=W, T=T, alone=alone.astype("f4"), both=both.astype("f4"), taste=taste.astype("f4"), dn=dn)
        for name, g in (("sugar", sugar), ("bitter", bitter)):
            tr = []
            for rep in range(5):
                brain.rest()
                tr.append([[c[W].sum(), c[T].sum()] for c in (brain.run(STEP * 1e3, np.r_[walk, g], np.r_[np.full(len(walk), 100.), np.full(len(g), 100. * (50 <= i < 100))])[dn]
                                                              for i in range(150))])
            tr = np.mean(tr, 0) / STEP
            print(f"\n{name} on at 1.00 s, off at 2.00 s (mean of 5 runs). Sum of Hz over W | over T, in 20 ms steps:")
            for a, b in ((40, 50), (50, 60), (60, 70), (95, 100), (100, 110), (110, 120)):
                print(f"  {a * STEP:.2f}-{b * STEP:.2f} s: W " + " ".join(f"{x:5.0f}" for x in tr[a:b, 0]) + "   | T " + " ".join(f"{x:5.0f}" for x in tr[a:b, 1]))
        sys.exit()
    if "otros" in sys.argv:
        t = sys.argv[sys.argv.index("otros") + 1]
        cells, cls = np.flatnonzero(f.type == t), f.cells.cell_class.fillna("").to_numpy(str)
        alone = fire(brain, cells, np.full(len(cells), 100.))[dn]
        print(f"{t} ({len(cells)} cells) alone: {int((alone > LEAST).sum())} output cells answer, {alone.sum():.0f} Hz in all")
        for k in sorted(set(sub[cls == "gustatory"])):
            g = np.flatnonzero((cls == "gustatory") & (sub == k))
            if len(g) < 10:
                continue
            both, own_ = fire(brain, np.r_[cells, g], np.full(len(cells) + len(g), 100.))[dn], fire(brain, g, np.full(len(g), 100.))[dn]
            quiet = (alone > LEAST) & (both < alone / 2)
            print(f"  with {k or '(no sub-class)':18s} {len(g):4d} cells: cut to under half {int(quiet.sum()):3d} of {int((alone > LEAST).sum())} | what is left of their firing {both[alone > LEAST].sum() / alone[alone > LEAST].sum():.2f} "
                  f"| the taste alone fires {int((own_ > LEAST).sum())} output cells, {own_.sum():.0f} Hz | DNg100 {alone[f.type[dn] == 'DNg100'].mean():.0f}->{both[f.type[dn] == 'DNg100'].mean():.0f}", flush=True)
        sys.exit()
    if "con" not in sys.argv:
        r = fire(brain, sugar, np.full(len(sugar), 100.))
        r[sugar] = 0
        on = np.flatnonzero(r > LEAST)
        print(f"cells that answer (over {LEAST:.0f} Hz): {len(on)}; by kind {dict(zip(*np.unique(f.kind[on], return_counts=True)))}; by transmitter {dict(zip(*np.unique(f.tx[on], return_counts=True)))}")
        print("the forty that fire most | Hz | kind | type | transmitter | side")
        for i in on[np.argsort(-r[on])][:40]:
            print(f"  {f.ids[i]} {r[i]:6.1f} | {f.kind[i]:10s} | {f.type[i]:16s} | {f.tx[i]:13s} | {f.side[i]}")
        d = r[dn]
        print(f"output cells answering: {int((d > LEAST).sum())} of {len(dn)}: " + ", ".join(f"{t} {d[f.type[dn] == t].mean():.0f}" for t in sorted(set(f.type[dn][d > LEAST]))))
        gaba = on[f.tx[on] == "gaba"]
        print("inhibitory (GABA) cells that answer, by type: " + ", ".join(f"{t or '?'} x{int((f.type[gaba] == t).sum())} {r[gaba][f.type[gaba] == t].mean():.0f} Hz" for t in sorted(set(f.type[gaba]), key=lambda t: -r[gaba][f.type[gaba] == t].mean())[:30]))
        np.savez_compressed("out/fable/sentidos/dulce.npz", rate=r.astype("f4"), sugar=sugar)
    else:
        args = sys.argv[sys.argv.index("con") + 1:]
        if "sin" in args:
            off = np.flatnonzero(np.isin(f.type, args[args.index("sin") + 1:]))
            for c in off:
                brain.w[brain.ptr[c]:brain.ptr[c + 1]] = 0
            print(f"silenced: {len(off)} cells of {args[args.index('sin') + 1:]}")
            args = args[:args.index("sin")]
        for t in args:
            cells = np.flatnonzero(f.type == t) if not t.isdigit() else np.flatnonzero(f.ids == int(t))
            alone = fire(brain, cells, np.full(len(cells), 100.))[dn]
            both = fire(brain, np.r_[cells, sugar], np.full(len(cells) + len(sugar), 100.))[dn]
            taste = fire(brain, sugar, np.full(len(sugar), 100.))[dn]
            quiet = np.flatnonzero((alone > LEAST) & (both < alone / 2))
            print(f"{t} ({len(cells)} cells): output cells answering alone {int((alone > LEAST).sum())}, with sugar {int((both > LEAST).sum())}; cut to under half by sugar: {len(quiet)}: "
                  + ", ".join(f"{f.type[dn][i]} {f.side[dn][i][0]} {alone[i]:.0f}->{both[i]:.0f}" for i in quiet[np.argsort(-alone[quiet])][:20]))
            print(f"    sum of Hz over the output cells: alone {alone.sum():.0f}, with sugar {both.sum():.0f}, sugar alone {taste.sum():.0f}")
