"""A count, no spikes: what do the cells of a state say to the learning centre and to the path of the robot's eye? For the hunger cells (CL210) and the fly's arousal cells (pC1d, pC1e) with their
siblings (pC1a, pC1c): the types they make most contacts on; their contacts on the output cells, Kenyon cells and dopamine cells of the learning centre and on descending cells; and how many cells
hear both that state and the robot's eye (LC10a), by type.
python -m experiments.lazo.look_state"""
import numpy as np
from scipy import sparse

from .brain import DATA, Fly

f = Fly()
k, s, sup = f.type.astype(str), f.side.astype(str), f.kind
m = sparse.load_npz(DATA / "r01b/counts.npz").tocsr()
mt = m.T.tocsr()
def out(name, top=14):
    i = np.flatnonzero(k == name)
    n = np.asarray(m[i].sum(0)).ravel()
    t = {}
    for j in np.flatnonzero(n):
        t[k[j] or sup[j]] = t.get(k[j] or sup[j], 0) + n[j]
    tot = n.sum()
    print(f"{name} ({len(i)} cells) makes {int(tot)} contacts; to:", ", ".join(f"{a} {int(b)}" for a, b in sorted(t.items(), key=lambda x: -x[1])[:top]))
    grp = lambda pre: int(sum(b for a, b in t.items() if a.startswith(pre)))
    print("    on the learning centre: MBON", grp("MBON"), "| KC", grp("KC"), "| PAM", grp("PAM"), "| PPL", grp("PPL"), "| LC10", grp("LC10"), "| DN (descending)", int(n[sup == "descending"].sum()), "| visual projection", int(n[sup == "visual_projection"].sum()), "| central", int(n[sup == "central"].sum()))
    return n
for name in ("CL210", "pC1d", "pC1e", "pC1a", "pC1c"):
    n = out(name)
# two steps: what the cells CL210 talks to most say to the eye's path (LC10a targets) and to the learning centre's outputs
lc = np.flatnonzero(k == "LC10a")
after = np.asarray(m[lc].sum(0)).ravel()                      # what LC10a talks to
for name in ("CL210", "pC1d", "pC1e", "pC1a", "pC1c"):
    i = np.flatnonzero(k == name)
    n = np.asarray(m[i].sum(0)).ravel()
    both = (n > 0) & (after > 0)
    t = {}
    for j in np.flatnonzero(both):
        t[k[j] or sup[j]] = t.get(k[j] or sup[j], 0) + min(n[j], after[j])
    print(f"{name}: cells that hear both it and the robot's eye (LC10a): {int(both.sum())}; by type (the smaller of the two counts):", ", ".join(f"{a} {int(b)}" for a, b in sorted(t.items(), key=lambda x: -x[1])[:10]))
for name in ("MBON27", "MBON32", "MBON35", "PAM01"):
    j = np.flatnonzero(k == name)
    print(name, "hears from CL210:", int(m[np.flatnonzero(k == "CL210")][:, j].sum()), "| from pC1d+pC1e:", int(m[np.flatnonzero(np.isin(k, ("pC1d", "pC1e")))][:, j].sum()))
