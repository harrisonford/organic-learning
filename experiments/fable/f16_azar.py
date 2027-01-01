"""F16 and F16c, a control asked by the ideas line (no brain is run; reads the saved cords and benches): do the bench measures order the types by WHOM they share output cells with, or only by how much each fires?
The touch line's answer (and the cord's backing contact) is dealt at random among the output cells, 2000 times.
Then, cell by cell: does the backing that the touch added to the cord sit on the cells the touch line fires?

python -m experiments.fable.f16_azar"""
import json
import numpy as np
from experiments.lazo.brain import Fly
f = Fly()
z = np.load("out/fable/sentidos/tacto.npz"); u = np.load("out/fable/sentidos/suben.npz")
dn, types, rate = z["dn"], [str(t) for t in z["types"]], z["rate"]
sign = np.where(np.isin(f.tx[dn], ["acetylcholine", "dopamine", "serotonin", "octopamine"]), 1., -1.)
unames = [str(x) for x in u["names"]]
rank = lambda x: np.argsort(np.argsort(x))
rc = lambda a, b: float(np.corrcoef(rank(a), rank(b))[0, 1])
rng = np.random.default_rng(0)
ALL = ("LC16", "LC22", "LC6", "LC15", "LC11", "LC12", "LC10d", "LC10a", "LC21", "LC17", "LPLC1", "LC9", "LC4", "LPLC2", "LC25")
R = np.array([rate[types.index(t)] for t in ALL])
for folder, tag, line in (("f16", "sueno-corral-tacto_libre", "AN_LAL_1"), ("f16c", "sueno-corral-tacto-AN_multi_63_libre", "AN_multi_63")):
    t = u["rate"][unames.index(line)]
    extra, cordrc, cordsh, raw = [], [], [], []
    for seed in (1, 2, 3):
        a = json.load(open(f"out/fable/f11/{folder}/{tag}_{seed}.json")); b = json.load(open(f"out/fable/f11/f16/sueno-corral_libre_{seed}.json"))
        got = np.array([-100 * a["light"][f"{k} both"]["forward"] for k in ALL]); base = np.array([-100 * b["light"][f"{k} both"]["forward"] for k in ALL])
        extra.append(got - base); raw.append(got)
        w = np.maximum(np.load(f"out/fable/f11/{folder}/{tag}_{seed}.npz")["s"], 0)
        back = (w[1] + w[3]) - (w[0] + w[2])
        cordrc.append(rc((R * sign) @ back, got))
        cordsh.append(np.mean([rc((R * sign) @ rng.permutation(back), got) for _ in range(2000)]))
    more = np.mean(extra, 0)                                       # cm farther back than without touch, mean of the seeds
    share = R @ t / (t @ t)
    sh = [rc(R @ rng.permutation(t), more) for _ in range(2000)]
    total = R.sum(1)
    print(f"{line}: bench share against cm farther back: {rc(share, more):+.2f} | the line's answer dealt at random: mean {np.mean(sh):+.2f}, 95% of them under {np.percentile(sh, 95):+.2f} | how much each type fires in all: {rc(total, more):+.2f}")
    print(f"    cord x firing against cm measured, each seed: {[round(x, 2) for x in cordrc]} | the cord's backing dealt at random among the cells: {[round(x, 2) for x in cordsh]} | total firing against cm measured: {[round(rc(total, g), 2) for g in raw]}")

print()
for folder, tag, line in (("f16", "sueno-corral-tacto_libre", "AN_LAL_1"), ("f16c", "sueno-corral-tacto-AN_multi_63_libre", "AN_multi_63")):
    t = u["rate"][unames.index(line)]
    lc = rate[types.index("LC10a")]
    for seed in (1, 2, 3):
        w = np.maximum(np.load(f"out/fable/f11/{folder}/{tag}_{seed}.npz")["s"], 0)
        w0 = np.maximum(np.load(f"out/fable/f11/f16/sueno-corral_libre_{seed}.npz")["s"], 0)
        back, back0 = (w[1] + w[3]) - (w[0] + w[2]), (w0[1] + w0[3]) - (w0[0] + w0[2])
        gain = back - back0                                       # backing the touch added, cell by cell
        on = t > 5
        pos = np.maximum(gain, 0)
        print(f"{line} seed {seed}: cells the line fires over 5 Hz: {int(on.sum())}; of the backing the touch added, on those cells {pos[on].sum() / pos.sum():.2f}; "
              f"correlation, cell by cell, of that backing with the line's firing {np.corrcoef(gain, t)[0, 1]:+.2f}; on the cells LC10a also fires over 5 Hz: added {gain[on & (lc > 5)].sum():+.2f} of {gain[on].sum():+.2f}")
