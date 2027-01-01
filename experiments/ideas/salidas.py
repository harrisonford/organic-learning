"""H5: how many output cells must a nest light for the body to be known by senses it never used? Reads the firing the Fable line saved from its bench (sentidos.py visual):
1303 descending cells, 50 visual types, one side at 100 Hz. No map, no new firing.
A nest "reaches" an output cell if one of its types lights it over 5 Hz. What another type shares is the part of its output firing (over 5 Hz) that falls on reached cells.
  python experiments/ideas/salidas.py VISUAL.npz TACTO.npz"""
import itertools
import sys

import numpy as np

z = np.load(sys.argv[1], allow_pickle=True)
types, rate = list(z["types"]), z["rate"]                                       # type, side, cell
lit = np.where(rate > 5, rate, 0)
heavy = [k for k in range(len(types)) if (lit[k] > 0).any(0).sum() >= 3]        # types that light three output cells or more
print(f"{len(heavy)} of {len(types)} types light 3 or more output cells; together {(lit > 0).any((0, 1)).sum()} of {rate.shape[2]}")
touch = None
if len(sys.argv) > 2:
    touch = np.load(sys.argv[2], allow_pickle=True)["touch"] > 5


def share(nest, extra=None):
    """for each type outside the nest: part of its output firing on cells the nest reaches"""
    on = (lit[nest] > 0).any((0, 1)) if len(nest) else np.zeros(rate.shape[2], bool)
    if extra is not None:
        on = on | extra
    return on, {k: lit[k][:, on].sum() / lit[k].sum() for k in heavy if k not in nest}


def tell(name, nest, extra=None):
    on, s = share(nest, extra)
    v = np.array(list(s.values()))
    print(f"{name}: reaches {on.sum()} output cells | the other types share {np.median(v):.2f} (median), {np.mean(v >= .5):.2f} of them half or more")
    return s


ix = types.index
a = tell("LC10a", [ix("LC10a")])
b = tell("LC10a and LPLC2", [ix("LC10a"), ix("LPLC2")])
rows = [b]
if touch is not None:
    tell("touch alone", [], touch)
    rows.append(tell("LC10a and touch", [ix("LC10a")], touch))
    rows.append(tell("LC10a, touch and LPLC2", [ix("LC10a"), ix("LPLC2")], touch))
print("type: share with LC10a | LC10a+LPLC2" + (" | LC10a+touch | all three" if touch is not None else ""))
for k in sorted(heavy, key=lambda k: -rows[-1].get(k, 9)):
    print(f"  {types[k]:9}", " ".join(f"{r[k]:.2f}" if k in r else "nest" for r in [a] + rows))
med = lambda nest: np.median(list(share(list(nest))[1].values()))
for size in (1, 2):
    all_ = sorted(((med(c), [types[k] for k in c]) for c in itertools.combinations(heavy, size)), reverse=True)
    print(f"nests of {size}: median of all {np.median([q[0] for q in all_]):.2f} | best " + ", ".join(f"{'+'.join(q[1])} {q[0]:.2f}" for q in all_[:4]))
nest = []
while len(nest) < 6:
    k = max((k for k in heavy if k not in nest), key=lambda k: np.sum([lit[j][:, (lit[nest + [k]] > 0).any((0, 1))].sum() / lit[j].sum() for j in heavy]))
    nest.append(k)
    on = (lit[nest] > 0).any((0, 1))
    print("  greedy:", "+".join(types[j] for j in nest), f"reach {on.sum()}, mean share of all {np.mean([lit[j][:, on].sum() / lit[j].sum() for j in heavy]):.2f}")
