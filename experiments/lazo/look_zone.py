"""A look, and a control by hand: is one zone of the learning centre short in the map, and not two cells?
Counts, no spikes: the contacts the Kenyon cells that see (KCg-d) of each side make on each type of cell, right beside left.
zoned(b, kinds, side) is a repair by hand, not the fly: for every type that KCg-d of either side reach with FLOOR contacts or more, what the right ones say to it is scaled to the left ones' sum.
python -m experiments.lazo.look_zone"""
import numpy as np

FLOOR, UNIT = 100, .275                                           # contacts; mV a contact (lif.cpp)


def zoned(b, kinds, side, floor=FLOOR):
    """changes the synapses of b; returns type -> what the right side's were multiplied by"""
    kc, by = np.flatnonzero(kinds == "KCg-d"), {}
    slots = {s: np.concatenate([np.arange(b.ptr[c], b.ptr[c + 1]) for c in kc[side[kc] == s]]) for s in ("left", "right")}
    to = {s: kinds[b.dst[i]] for s, i in slots.items()}
    for t in sorted(set(to["left"]) | set(to["right"])):
        l, r = (np.abs(b.w[slots[s][to[s] == t]]).sum() / UNIT for s in ("left", "right"))
        if max(l, r) >= floor and min(l, r) > 0:
            by[t] = round(float(l / r), 2)
            b.w[slots["right"][to["right"] == t]] *= l / r
    return by


if __name__ == "__main__":
    from scipy import sparse

    from .brain import DATA, Fly

    f = Fly()
    kinds, side = f.type.astype(str), f.side.astype(str)
    m = sparse.load_npz(DATA / "r01b/counts.npz").tocsr()
    kc = np.flatnonzero(kinds == "KCg-d")
    n = {s: np.asarray(m[kc[side[kc] == s]].sum(0)).ravel() for s in ("left", "right")}
    rows = []
    for t in sorted(set(kinds)):
        i = kinds == t
        l, r = n["left"][i].sum(), n["right"][i].sum()
        if max(l, r) >= FLOOR:
            rows.append((r / max(l, 1), t, int(l), int(r)))
    print("cells of KCg-d, left and right:", int((side[kc] == "left").sum()), int((side[kc] == "right").sum()), "| all their contacts:", int(n["left"].sum()), int(n["right"].sum()))
    print("type | contacts from the left KCg-d, from the right | right / left")
    for q, t, l, r in sorted(rows):
        print(f"{t:<12} {l:>6} {r:>6}  {q:.2f}")
