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

# (2026-11-29 15:44) talker-relative normalisation before the units (docs/RESEARCH_VOICES.md 3.1 (iii)): each frame less
# its talker's mean frame, taken from that talker's OTHER words (never the ten), in place of the pool's one mean; the
# units' prototypes learned the same way on the pool (each pool frame less its speaker's mean over his pool clips)
if os.environ.get("TALKER", "1") != "0":
    def talker_mean(sp):
        others = [f for f in glob.glob(os.path.join(D, "*", sp + "_nohash_*.wav")) if f.split(os.sep)[-2] not in WORDS][:6]
        return np.concatenate([best(loud_part(rows_of(f))) for f in others]).mean(0) if others else None
    tm = {sp: talker_mean(sp) for sp in sorted(set(tspk))}
    have = np.array([tm[s] is not None for s in tspk])
    pm = {}
    for i, s in enumerate(pspk):
        pm.setdefault(s, []).append(P[i])
    pm = {s: np.concatenate(v).mean(0) for s, v in pm.items()}
    Fr2 = unit(np.concatenate([P[i] - pm[pspk[i]] for i in range(len(P))]))
    r2 = np.random.default_rng(256)
    U2 = Fr2[r2.choice(len(Fr2), 256, replace=False)].copy()
    wins = np.ones(256)
    for x in Fr2[r2.permutation(len(Fr2))]:
        c = int(np.argmax(U2 @ x - 0.3 * (wins / wins.mean() - 1)))
        wins[c] += 1
        U2[c] = unit(U2[c] + (1.0 / (1 + wins[c] / 5)) * (x - U2[c]))

    def graded_t(x, sp, tau=0.05):
        s = unit(x - (tm[sp] if tm[sp] is not None else mu)) @ U2.T
        p = np.exp((s - s.max(1, keepdims=True)) / tau)
        return spans(p / p.sum(1, keepdims=True)).ravel()

    def hard(x, sp, Uk, m):
        h = np.zeros((len(x), 256))
        h[np.arange(len(x)), np.argmax(unit(x - m) @ Uk.T, axis=1)] = 1
        return spans(h).ravel()

    say(f"the talker's mean known (from 1-6 of his other words) for {have.mean():.2f} of the test clips")
    more = {"graded frame units on the best (256, 0.05)": rows["graded frame units on the best (256, 0.05)"],
            "graded units, each frame less its talker's mean": [graded_t(x, sp) for x, sp in zip(T, tspk)],
            "one winner a frame (as the brain's units), the pool's mean": [hard(x, sp, U, mu) for x, sp in zip(T, tspk)],
            "one winner a frame, each frame less its talker's mean": [hard(x, sp, U2, tm[sp] if tm[sp] is not None else mu) for x, sp in zip(T, tspk)]}
    for name, F in more.items():
        r = ranks(F)
        Fn = unit(np.stack(F).astype(np.float32))
        Fn = unit(Fn - Fn.mean(0))
        S = Fn @ Fn.T
        np.fill_diagonal(S, -np.inf)
        same = np.mean(labels[np.argmax(S, axis=1)] == labels)
        say(f"{name:58s} same word {same:.2f}; the same speaker's other word ranks {r.mean():.3f}, among the nearest tenth {np.mean(r < 0.1):.2f}")
