"""Where hunger's hand lives in the map: a look, not an experiment. Nothing learns, nothing moves.

Fires hunger's cells (type CL210) by side with no eye and reads, through the seven cords of F22, which output cells carry the turn asked.
Then counts, in the wiring alone, the contacts each side's cells put on those output cells.

python -m experiments.fable.mano_mapa      prints; firing saved in out/fable/sentidos/mano_mapa.npz
"""
import numpy as np

from experiments.lazo.world import STEP

from .f01 import G, ready
from .f06 import own
from .f19 import OUT, WALK
from .sentidos import WAY

PER = .275                                                        # mV per contact


def fire(brain, cells, ms=2000, skip=500):
    n, hz = np.zeros(len(G["fly"].type)), np.full(len(cells), 100.)
    for i in range(round(ms / 1e3 / STEP)):
        s = brain.run(STEP * 1e3, cells, hz)
        if i * STEP * 1e3 >= skip:
            n += s
    return n / ((ms - skip) / 1e3)


if __name__ == "__main__":
    ready([0])
    f, dn, net = G["fly"], G["dn"], G["net"][0]
    walk = np.flatnonzero(f.type == WALK)
    L, R = walk[f.side[walk] == "left"], walk[f.side[walk] == "right"]
    turn = np.mean([WAY @ np.maximum(0, np.load(OUT / "f22" / f"azucar_libre_{k}.npz")["s"]).sum(0) for k in range(91, 98)], 0)   # per output cell, + left
    rate = {}
    for name, cells in (("all", walk), ("left", L), ("right", R)):
        rate[name] = np.mean([fire(own(net, 3000 + d), cells)[dn] for d in (1, 2)], 0)
    np.savez_compressed("out/fable/sentidos/mano_mapa", dn=dn, turn=turn, **rate)
    types, side = f.type[dn], f.side[dn]
    print("hunger cells: left", len(L), "right", len(R))
    for name in rate:
        ask = rate[name] * turn
        print(f"\n{name}: output cells firing over 1 Hz: left side {int(((rate[name] > 1) & (side == 'left')).sum())}, right side {int(((rate[name] > 1) & (side == 'right')).sum())}; "
              f"turn asked {ask.sum():+.2f} (from left-side cells {ask[side == 'left'].sum():+.2f}, right-side {ask[side == 'right'].sum():+.2f})")
        tot = {}
        for t in np.unique(types[np.abs(ask) > 0]):
            m = types == t
            tot[t] = (ask[m].sum(), ask[m & (side == "left")].sum(), ask[m & (side == "right")].sum(), rate[name][m & (side == "left")].sum(), rate[name][m & (side == "right")].sum(), int((m & (side == "left")).sum()), int((m & (side == "right")).sum()))
        for t, v in sorted(tot.items(), key=lambda kv: -abs(kv[1][0]))[:14]:
            print(f"  {t:12s} net {v[0]:+.3f} | left cells ask {v[1]:+.3f}, right cells ask {v[2]:+.3f} | Hz summed left {v[3]:6.1f}, right {v[4]:6.1f} | cells {v[5]}+{v[6]}")
    # the wiring alone: contacts from each side's hunger cells onto output cells, by the output cell's side
    where = {int(c): i for i, c in enumerate(dn)}
    print("\ndirect contacts of hunger's cells on output cells (count = mV / 0.275)")
    for name, cells in (("left", L), ("right", R)):
        for c in cells:
            d, w = net.dst[net.ptr[c]:net.ptr[c + 1]], net.w[net.ptr[c]:net.ptr[c + 1]] / PER
            on = np.array([int(x) in where for x in d])
            sd = f.side[d]
            print(f"  {name} cell {int(c)}: all contacts {np.abs(w).sum():6.0f} | on output cells {np.abs(w[on]).sum():5.0f} (left side {np.abs(w[on & (sd == 'left')]).sum():5.0f}, right side {np.abs(w[on & (sd == 'right')]).sum():5.0f}) | output cells touched {int(on.sum())}")
