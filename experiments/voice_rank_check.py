"""Is the voice in the code? The check of 12:06-12:42 done properly (2026-11-29 15:40; docs/VISION.md 15:40).

voices_lab.py reported that when a stranger's clip's nearest clip is the wrong word, it is almost never the same speaker
(0.00-0.03). That says little: of the 600 test clips only 22% have another clip by the same speaker at all, and if the
speaker did not matter the same speaker would be 0.05% of wrong neighbours. Here, for each clip that has a clip of
ANOTHER word by the SAME speaker: where does that clip rank among all clips of other words (0 the nearest, 1 the
farthest)? If the code held nothing of the voice, 0.5 on average; the nearer to 0, the more of the voice it holds.
Read for the cochlea's pattern, the best front end (level, smoothing), and graded frame units on it.

    python experiments/voice_rank_check.py
"""
import glob, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
src = open(os.path.join(os.path.dirname(__file__), "voices_lab.py")).read()
exec(src.split("# --- fronts")[0])  # the same clips, pool and helpers as voices_lab.py (its own seed)


def ranks(F):
    F = unit(np.stack(F).astype(np.float32))
    F = unit(F - F.mean(0))
    S = F @ F.T
    out = []
    for a in range(len(F)):
        other = np.nonzero(labels != labels[a])[0]
        mine = other[tspk[other] == tspk[a]]
        if not len(mine):
            continue
        order = other[np.argsort(-S[a, other])]
        pos = {k: r for r, k in enumerate(order)}
        out.extend(pos[m] / (len(order) - 1) for m in mine)
    return np.array(out)


T = [best(c) for c in test]
rows = {"the cochlea's pattern (spans, band means off)": [(spans(x) - spans(x).mean(0)).ravel() for x in test],
        "the best front end (level, smoothing)": [(spans(x) - spans(x).mean(0)).ravel() for x in T]}
P = [best(c) for c in pool]
allf = np.concatenate(P)
mu = allf.mean(0)
r_ = np.random.default_rng(256)
Fr = unit(allf - mu)
U = Fr[r_.choice(len(Fr), 256, replace=False)].copy()
wins = np.ones(256)
for x in Fr[r_.permutation(len(Fr))]:
    c = int(np.argmax(U @ x - 0.3 * (wins / wins.mean() - 1)))
    wins[c] += 1
    U[c] = unit(U[c] + (1.0 / (1 + wins[c] / 5)) * (x - U[c]))


def graded(x, tau=0.05):
    s = unit(x - mu) @ U.T
    p = np.exp((s - s.max(1, keepdims=True)) / tau)
    return spans(p / p.sum(1, keepdims=True)).ravel()


rows["graded frame units on the best (256, 0.05)"] = [graded(x) for x in T]
for name, F in rows.items():
    r = ranks(F)
    say(f"{name:52s} the same speaker's other word ranks {r.mean():.3f} on average (0.5 if the voice were not in the code; median {np.median(r):.3f}; {len(r)} such pairs); among its nearest tenth {np.mean(r < 0.1):.2f}")
