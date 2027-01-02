"""H8: does the fly's own map say which dopamine is the prize? Bench with spikes: nothing learns, no robot, no cord.
Each class of taste cell (both sides, 100 Hz, 1 s) fires alone, and then over the walking command the Fable line uses as hunger (CL210).
Read: how much of that command is left on the output cells it fires (the brake, that line's measure); which dopamine cells of the learning centre fire; and on which of
its output cells that dopamine lands. Two groups, as the plasticity line named them in L134 before this count: AWAY, the types that push a robot away (weaken them and it
comes near), and NEAR, the types that pull it near (weaken them and it goes away). Landing on a group = mean Hz of the dopamine cells, weighted by their contacts on it.
Controls: five groups of 30 sensory cells that are not taste, drawn by lot; and the contacts dealt by lot among the dopamine cells (1000 deals).
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB.   premio.py [senses]
"senses": every other sense (not taste, not the eye), one type at a time, both sides: which of them reach the dopamine cells, and on which group it lands."""
import sys

import numpy as np
from scipy.stats import spearmanr

from recorte import fire

from experiments.lazo.brain import Fly, Spikes

AWAY, NEAR, LEAST = ("MBON27", "MBON26"), ("MBON32", "MBON35", "MBON20", "MBON33"), 5.

fly = Fly()
m = fly.graph()
m.data = m.data.astype("f4")
cls, sub = (fly.cells[c].fillna("").to_numpy(str) for c in ("cell_class", "cell_sub_class"))
names = [k for k in sorted(set(sub[cls == "gustatory"])) if ((cls == "gustatory") & (sub == k)).sum() >= 10]
taste = [np.flatnonzero((cls == "gustatory") & (sub == k)) for k in names]
walk, out, dan = fly.pick("CL210"), np.flatnonzero(fly.kind == "descending"), np.flatnonzero(cls == "DAN")
size = abs(m[dan]).tocsc()
on = np.stack([np.asarray(size[:, fly.pick(g)].sum(1)).ravel() for g in (AWAY, NEAR)])     # group x dopamine cell: contacts
if "senses" in sys.argv:                                                                    # every other sense, one type at a time: which of them reach the dopamine cells?
    ok = (fly.kind == "sensory") & ~np.isin(cls, ("gustatory", "visual", "optic_lobes")) & (fly.type != "")
    kinds = [k for k in sorted(set(fly.type[ok])) if (ok & (fly.type == k)).sum() >= 5]
    groups = [np.flatnonzero(ok & (fly.type == k)) for k in kinds]
    r = fire(Spikes(m), [(g, 100.) for g in groups], ms=1000)
    land = on @ r[dan] / on.sum(1, keepdims=True)
    pam, ppl = (np.char.startswith(fly.type[dan], q) for q in ("PAM", "PPL1"))
    print(f"{len(kinds)} sensory types of 5 cells or more, not taste, not the eye. Those that land 1 Hz or more on a group, the largest first:")
    print("type | class | cells | PAM, PPL1 cells over 5 Hz | lands on AWAY, on NEAR (Hz)")
    for i in np.argsort(-land.sum(0)):
        if land[:, i].max() >= 1 or kinds[i] in ("ORN_DM1", "ORN_VA2", "ORN_V"):
            print(f"{kinds[i]:16} {cls[groups[i][0]][:14]:14} {len(groups[i]):4} | {int((r[dan, i][pam] > LEAST).sum()):3} {int((r[dan, i][ppl] > LEAST).sum()):2} | {land[0, i]:6.1f} {land[1, i]:6.1f}")
    reach = land.max(0) >= 1
    print(f"reach: {int(reach.sum())} of {len(kinds)}; more on AWAY {int((reach & (land[0] > land[1])).sum())}, more on NEAR {int((reach & (land[1] > land[0])).sum())}; "
          f"over twice on AWAY {int((reach & (land[0] > 2 * land[1])).sum())}, over twice on NEAR {int((reach & (land[1] > 2 * land[0])).sum())}")
    for c in sorted(set(cls[ok])):
        j = [i for i in range(len(kinds)) if cls[groups[i][0]] == c]
        print(f"  {c}: {len(j)} types, {int(reach[j].sum())} reach")
    sys.exit()
if "more" in sys.argv:                                                                      # looks after H8 died, no prediction
    eye = ("LPLC2", "LPLC1", "LC4", "LC6", "LC16", "LC15", "LC22", "LC12", "LC10a", "LC10d")
    label = [n[:14] for n in names] + ["CL210", "CL210+sugar", "ORN_DM1"] + [e + " left" for e in eye]
    drives = [(g, 100.) for g in taste] + [(walk, 100.), (np.r_[walk, taste[names.index("sugar")]], 100.), (fly.pick("ORN_DM1"), 100.)] + [(fly.pick(e, "left"), 100.) for e in eye]
    r = fire(Spikes(m), drives, ms=1000)
    land = on @ r[dan] / on.sum(1, keepdims=True)
    oa, kc, apl = np.flatnonzero(np.char.startswith(fly.type, "OA-")), np.flatnonzero(cls == "Kenyon_Cell"), fly.pick("APL")
    pam, ppl = dan[np.char.startswith(fly.type[dan], "PAM")], dan[np.char.startswith(fly.type[dan], "PPL1")]
    M = m.tocsc()
    gain = np.asarray(M[:, pam].T @ r).T if False else (M[:, pam].T @ r)                    # PAM cell x drive: signed contacts x Hz it receives
    gain = np.asarray(gain).mean(0)
    print(f"{len(oa)} octopamine cells with an OA name, {len(kc)} Kenyon cells, APL {len(apl)}")
    print("drive | octopamine cells over 5 Hz (types) | Kenyon cells over 5 Hz | APL Hz | what a PAM cell receives, mean (contacts x Hz, signed) | PAM, PPL1 over 5 Hz | lands AWAY, NEAR | MBON27, MBON32, MBON35 Hz (max)")
    for i, n in enumerate(label):
        hot = oa[r[oa, i] > LEAST]
        print(f"{n:14} | {len(hot):2} ({', '.join(sorted(set(fly.type[hot])))[:70]}) | {int((r[kc, i] > LEAST).sum()):4} | {r[apl, i].mean() if len(apl) else 0:5.0f} | {gain[i]:9.0f} | "
              f"{int((r[pam, i] > LEAST).sum()):3} {int((r[ppl, i] > LEAST).sum()):2} | {land[0, i]:5.1f} {land[1, i]:5.1f} | "
              + " ".join(f"{r[fly.pick(q), i].max():4.0f}" for q in ("MBON27", "MBON32", "MBON35")), flush=True)
    A = abs(m).tocsr()
    print("contacts each octopamine type makes on PAM cells | on PPL1 | on all cells (types with 20 or more on dopamine cells)")
    for q in sorted(set(fly.type[oa])):
        c = fly.pick(q)
        a, b, all_ = A[c][:, pam].sum(), A[c][:, ppl].sum(), A[c].sum()
        if a + b >= 20:
            print(f"  {q:10} {len(c)} cells | {a:5.0f} | {b:5.0f} | {all_:6.0f}")
    by = {}
    kt = fly.type[kc]
    for q in sorted(set(kt)):
        by[q] = [int((r[kc[kt == q], i] > LEAST).sum()) for i in (label.index("ORN_DM1"), label.index("LC10a left"), label.index("LPLC2 left"))] + [int((kt == q).sum())]
    print("Kenyon cells over 5 Hz by type, for ORN_DM1 | LC10a left | LPLC2 left | of: " + "; ".join(f"{q} {v[0]} {v[1]} {v[2]} /{v[3]}" for q, v in by.items()))
    sys.exit()
other = np.flatnonzero((fly.kind == "sensory") & (cls != "gustatory"))
lots = [np.random.default_rng(s).choice(other, 30, replace=False) for s in range(5)]
drives = [(g, 100.) for g in taste + lots] + [(walk, 100.)] + [(np.r_[walk, g], 100.) for g in taste]
brain = Spikes(m)
r = fire(brain, drives, ms=1000)                                                            # cells x drives
k, alone = len(taste), r[:, len(taste) + len(lots)]
W = out[alone[out] > LEAST]
land = on @ r[dan] / on.sum(1, keepdims=True)                                               # group x drive, Hz
pam, ppl = (np.char.startswith(fly.type[dan], p) for p in ("PAM", "PPL1"))
print(f"CL210: {len(walk)} cells fire {len(W)} output cells over {LEAST:.0f} Hz. Dopamine cells: {pam.sum()} PAM, {ppl.sum()} PPL1, {len(dan)} in all. Contacts on AWAY "
      f"{on[0].sum():.0f} (PAM {on[0][pam].sum():.0f}, PPL1 {on[0][ppl].sum():.0f}), on NEAR {on[1].sum():.0f} (PAM {on[1][pam].sum():.0f}, PPL1 {on[1][ppl].sum():.0f})")
print(f"CL210 alone lands {land[0, k + 5]:.1f} Hz on AWAY and {land[1, k + 5]:.1f} on NEAR; at rest the model is silent")
hun = {}
for t_, x in zip(fly.type[dan], alone[dan]):
    hun[t_] = hun.get(t_, 0) + x
print("dopamine types CL210 alone fires most: " + (", ".join(f"{a} {x:.0f}" for a, x in sorted(hun.items(), key=lambda q: -q[1])[:6] if x >= LEAST) or "none over 5 Hz"))
print("class | cells | left of the walking command | PAM, PPL1 cells over 5 Hz | lands on AWAY, on NEAR (Hz) | the same with hunger on | dopamine types that fire most")
cut, lean = [], []
for i, name in enumerate(names):
    j = k + 6 + i
    left = r[W, j].sum() / alone[W].sum()
    top = {}
    for t, x in zip(fly.type[dan], r[dan, i]):
        top[t] = top.get(t, 0) + x
    best = ", ".join(f"{t} {x:.0f}" for t, x in sorted(top.items(), key=lambda p: -p[1])[:4] if x >= LEAST)
    print(f"{name[:26]:26} {len(taste[i]):3} | {left:4.2f} | {int((r[dan, i][pam] > LEAST).sum()):3} {int((r[dan, i][ppl] > LEAST).sum()):2} | {land[0, i]:5.1f} {land[1, i]:5.1f} | "
          f"{land[0, j]:5.1f} {land[1, j]:5.1f} | {best}", flush=True)
    cut.append(1 - left)
    lean.append(land[0, i] - land[1, i])
for s in range(5):
    i = k + s
    print(f"lot {s}: 30 sensory cells, not taste | PAM, PPL1 over 5 Hz: {int((r[dan, i][pam] > LEAST).sum())} {int((r[dan, i][ppl] > LEAST).sum())} | lands {land[0, i]:5.1f} {land[1, i]:5.1f}")
rho, p = spearmanr(cut, lean)
print(f"\n11 classes: rank correlation of the brake (1 - left) with AWAY minus NEAR: {rho:+.2f} (p {p:.2g})")
rng, deal = np.random.default_rng(1), []
for _ in range(1000):
    d = on[:, rng.permutation(len(dan))]
    deal.append((d @ r[dan] / d.sum(1, keepdims=True))[0] - (d @ r[dan] / d.sum(1, keepdims=True))[1])
deal = np.array(deal)
for name in ("sugar", "bitter"):
    i = names.index(name)
    print(f"{name}: AWAY minus NEAR {lean[i]:+.2f} Hz; with the contacts dealt by lot among the dopamine cells, mean {deal[:, i].mean():+.2f}, "
          f"share of deals below it {float((deal[:, i] < lean[i]).mean()):.3f}")
print(f"sugar minus bitter: {lean[names.index('sugar')] - lean[names.index('bitter')]:+.2f} Hz; share of deals below it "
      f"{float(((deal[:, names.index('sugar')] - deal[:, names.index('bitter')]) < lean[names.index('sugar')] - lean[names.index('bitter')]).mean()):.3f}")
mb = np.flatnonzero(np.char.startswith(fly.type, "MBON"))
for name in ("sugar", "bitter"):
    i, top = names.index(name), {}
    for t, x in zip(fly.type[mb], r[mb, i]):
        top[t] = max(top.get(t, 0), x)
    print(f"{name} fires these output cells of the learning centre (Hz of the most active cell): " + ", ".join(f"{t} {x:.0f}" for t, x in sorted(top.items(), key=lambda p: -p[1])[:8] if x >= LEAST))
