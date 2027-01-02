"""H28: is the neck two-way in the fly's map? Where do the ascending cells (the ones that come up from the cord) land? Map only, no spikes.
Their share of contacts onto output (descending) cells against that of the brain's own cells; how many of the output cells the Fable line's cords read hear them;
and how much of what some paths receive comes from them: the entrance of the robot's eye (the 142 inside cells that LC10a contacts most), the wide-field cells (HS, VS),
the learning centre's outputs and dopamine cells. The map has no cord: it says where the return lands, not what it carries.
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.   retorno.py CORD.npz"""
import sys

import numpy as np

from experiments.lazo.brain import Fly

fly = Fly()
A = abs(fly.graph().tocsr()).astype("f4")                                    # rows send, columns receive
types, kind = fly.type.astype(str), fly.kind.astype(str)
dn = np.load(sys.argv[1])["dn"]
dn = np.flatnonzero(np.isin(fly.ids, dn)) if dn.max() > fly.n else dn
up, down, own = kind == "ascending", kind == "descending", kind == "central"
print("cells by class: " + ", ".join(f"{k or '?'} {int((kind == k).sum())}" for k in np.unique(kind)))
sent = lambda who: np.asarray(A[np.flatnonzero(who)].sum(0)).ravel()       # contacts each cell receives from that group
from_up, from_own, total = sent(up), sent(own), np.asarray(A.sum(0)).ravel()
share = lambda v, who: v[who].sum() / v.sum()
print(f"the {int(up.sum())} ascending cells make {from_up.sum():.0f} contacts: onto output cells {share(from_up, down):.3f}, onto other ascending {share(from_up, up):.3f}, "
      f"onto the brain's own cells {share(from_up, own):.3f}, onto visual projection {share(from_up, kind == 'visual_projection'):.3f}")
print(f"the {int(own.sum())} cells of the brain's own make {from_own.sum():.0f}: onto output cells {share(from_own, down):.3f}")
print(f"1. share of their contacts that go straight onto output cells, ascending over the brain's own: x{share(from_up, down) / share(from_own, down):.2f} (predicted 2 or more)")
heard = from_up[dn]
print(f"2. of the {len(dn)} output cells the cords read, {int((heard >= 10).sum())} hear ascending cells with 10 contacts or more ({(heard >= 10).mean():.2f}; predicted half or more); "
      f"of all {int(down.sum())} output cells, {(from_up[down] >= 10).mean():.2f}. Of what the read ones receive, {from_up[dn].sum() / total[dn].sum():.3f} comes from ascending cells "
      f"(all cells of the map receive {from_up.sum() / total.sum():.3f} from them)")
inner = ~np.isin(kind, ("optic", "visual_projection", "descending"))
got = np.asarray(A[fly.pick("LC10a")].sum(0)).ravel() * inner
entrance = np.argsort(-got)[:142]
part = lambda cells: from_up[cells].sum() / max(total[cells].sum(), 1)
named = lambda *names: np.flatnonzero(np.isin(types, names))
starts = lambda p: np.flatnonzero(np.char.startswith(types, p))
paths = [("the entrance of the robot's eye (142 cells)", entrance), ("LC10a themselves", fly.pick("LC10a")), ("HS cells", named("HSN", "HSE", "HSS")), ("VS cells", starts("VS")),
         ("the learning centre's outputs (MBON)", starts("MBON")), ("its reward dopamine cells (PAM)", starts("PAM")), ("its punishment dopamine cells (PPL1)", starts("PPL1")),
         ("the compass (EPG)", named("EPG")), ("hunger (CL210)", named("CL210")), ("the alert state (pC1d, pC1e)", named("pC1d", "pC1e"))]
print("3. part of what each path receives that comes from ascending cells:")
for label, cells in paths:
    print(f"      {label}: {len(cells)} cells, {part(cells):.4f}")
hs, en = part(named("HSN", "HSE", "HSS")), part(entrance)
print(f"   HS over the entrance of the eye: {hs:.4f} against {en:.4f} (predicted HS larger)")
for n in ("DNa02", "DNa01", "DNa03", "DNg13", "DNp15", "DNae002", "DNa16", "MDN", "DNp09", "DNg75"):
    c = named(n)
    if len(c):
        print(f"      {n}: {len(c)} cells, {from_up[c].sum():.0f} contacts from ascending cells, {part(c):.3f} of what it receives")
onto = np.asarray(A[:, dn].sum(1)).ravel() * up                             # contacts each ascending cell makes onto the read outputs
name, inv = np.unique(types[up], return_inverse=True)
by = np.bincount(inv, onto[up], len(name))
top = np.argsort(-by)[:12]
print("the ascending types with the most contacts onto the read output cells: " + ", ".join(f"{name[k] or '?'} {by[k]:.0f}" for k in top))
print(f"what kills it as a fact of the map: ratio 1 or less and under a tenth of the read outputs -> {'met' if share(from_up, down) / share(from_own, down) <= 1 and (heard >= 10).mean() < .1 else 'not met'}")
