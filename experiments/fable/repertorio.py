"""F13, many cords: the turn each cord would ask for when one side of each visual type fires, from the firing that `sentidos visual` kept.
No brain runs here. Groups are what the fly does when the type is lit (Wu et al. 2016).

python -m experiments.fable.repertorio CORD.npz [CORD.npz ...]"""
import sys

import numpy as np

from .cordon import FULL

WAY = np.array([-1, 1, 1, -1])
FLEES = ("LC6", "LC4", "LPLC1", "LPLC2", "LC16", "LC15", "LC22", "LC12", "LC9")
REACHES = ("LC10a", "LC10b", "LC10c-1", "LC10c-2", "LC10d", "LC10e")
NOTHING = ("LC11", "LC13", "LC18", "LC20a", "LC20b", "LC21", "LC25", "LC26")


def asks(s, z, edge=.1):
    """for one cord: towards (+) or away (-) for each type, mean of the two sides, in units of what LC10a of one side ask at 20 Hz"""
    w = np.maximum(s, 0)
    w = w.sum(0) if w.ndim == 3 else w                           # a contact with several branches sends their sum
    pull = WAY @ w * z["sign"] / FULL
    unit = (z["unit"][0] @ pull - z["unit"][1] @ pull) / 2
    return (z["rate"][:, 0] @ pull - z["rate"][:, 1] @ pull) / 2 / unit


if __name__ == "__main__":
    z = np.load("out/fable/sentidos/visual.npz")
    types = [str(t) for t in z["types"]]
    rest = [t for t in types if t not in FLEES + REACHES + NOTHING]
    print("cord | of 9 that flee: away | of 6 LC10: towards | of 8 with nothing in the fly: no side | of the other 27: away, towards")
    rows = []
    for p in sys.argv[1:]:
        a = dict(zip(types, asks(np.load(p)["s"], z)))
        row = (sum(a[t] < -.1 for t in FLEES), sum(a[t] > .1 for t in REACHES), sum(abs(a[t]) <= .1 for t in NOTHING), sum(a[t] < -.1 for t in rest), sum(a[t] > .1 for t in rest))
        rows.append(row)
        print(f"{p.split('/')[-2]}/{p.split('/')[-1][:-4]:18s} | {row[0]} | {row[1]} | {row[2]} | {row[3]}, {row[4]}" + " | not away: " + " ".join(t for t in FLEES if a[t] >= -.1))
    rows = np.array(rows)
    print(f"{len(rows)} cords | 7 or more of the 9 away and 4 or more of the 6 towards: {int(((rows[:, 0] >= 7) & (rows[:, 1] >= 4)).sum())} | medians {np.median(rows, 0).tolist()}")
