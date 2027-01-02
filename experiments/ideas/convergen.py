"""H5: which inputs that are not visual end on the same output cells that touch uses to teach backing up? Reads the firing the Fable line saved from its bench (suben.py):
649 types of ascending and mechanosensory cells, both sides at 100 Hz, and what the 1303 descending cells answer. No map, no new firing.
For each type: how much it lights the four cells of walking backward (MDN), which is what ordered the backing up in F16, and which part of its output falls on cells the
touch pair AN_multi_63 lights over 5 Hz.        python experiments/ideas/convergen.py SUBEN.npz IDS.npy ANNOTATIONS.tsv"""
import csv
import sys

import numpy as np

z, ids = np.load(sys.argv[1], allow_pickle=True), np.load(sys.argv[2])
types, rate, dn = [str(t) for t in z["names"]], z["rate"], z["dn"]
who = {int(i): k for k, i in enumerate(ids[dn])}
name, kind = np.array(["?"] * len(dn), object), {}
for r in csv.DictReader(open(sys.argv[3]), delimiter="\t"):
    if int(r["root_id"]) in who:
        name[who[int(r["root_id"])]] = r["cell_type"]
    kind.setdefault(r["cell_type"], (r["super_class"], r["cell_class"], r["cell_sub_class"], r["top_nt"]))
mdn = np.flatnonzero(name == "MDN")
lit = np.where(rate > 5, rate, 0)
touch = lit[types.index("AN_multi_63")] > 0
back, share = rate[:, mdn].mean(1), lit[:, touch].sum(1) / np.maximum(lit.sum(1), 1e-9)
live = lit.sum(1) > 0
print(f"{len(mdn)} MDN | AN_multi_63 lights {touch.sum()} output cells | {live.sum()} of {len(types)} types light some output cell | {np.sum(back > 5)} light the MDN over 5 Hz on average")
rank = lambda v: np.argsort(np.argsort(v))
print(f"share of output with touch against MDN rate, types that light something: rank correlation {np.corrcoef(rank(share[live]), rank(back[live]))[0, 1]:+.2f}")
show = lambda k: f"  {types[k]:16} MDN {back[k]:5.1f} Hz ({' '.join(f'{x:.0f}' for x in rate[k, mdn])}) | lights {int((lit[k] > 0).sum()):3d}, {share[k]:.2f} of it shared with touch | {' '.join(x for x in kind.get(types[k], ('?',)) if x)}"
print("\nmost MDN: candidates to inherit backing up\n" + "\n".join(show(k) for k in np.argsort(-back)[:22]))
dark = np.flatnonzero((back < 1) & live & ((lit > 0).sum(1) >= 8))
print("\nshare the most with touch and leave the MDN silent: should NOT back up\n" + "\n".join(show(k) for k in dark[np.argsort(-share[dark])][:12]))
