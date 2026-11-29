"""The voices survey's cheap tests (2026-11-29 12:38; docs/RESEARCH_VOICES.md; docs/VISION.md 12:38).

The measure of experiments/front_end_lab.py: single words by strangers (ten test words, Speech Commands, for measuring
only); is the clip most like a clip, among all other speakers', the same word? (chance 0.10; the best front end so far,
each moment over its own level and five-band smoothing: 0.75; the ear's learned code 0.47-0.53; one-winner units 0.19.)
Whatever is learned here is learned from OTHER words of the collection (never the ten) by speakers who are never asked.

  log           the cochlea's power law (0.3) replaced by a logarithm, so that a fixed colouring of a band (a voice's
                or a microphone's) is a constant to subtract, not a factor (the survey's second check)
  units         graded units: K prototypes learned by competitive learning (winner moves, the conscience the ear's
                units have) from frames of the other words; each frame then answers as a soft set (softmax at
                temperature TAU over its likeness to every prototype), the answers pooled into the eight spans
                (the survey's 2: in place of one winner per stretch); beside it, one winner per frame
  talker        a "talker space" learned without words: the averages of each training speaker's frames, less the
                average of all, and their strongest directions taken out of every frame (the survey's 4; in the
                animal: adaptation to the variation between voices met so far)
  pairs         what to ignore, learned from pairs of the same word by two voices (the referent tells the brain
                they are one word): the strongest directions in which such pairs differ, taken out (the survey's 3)
And the check: when the nearest clip is the wrong word, how often is it the same speaker (voice still in the code).

    python experiments/voices_lab.py
"""
import glob, os, sys, time, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from organic.live import LiveEar  # noqa: E402

D = os.path.expanduser("~/datasets/speech_commands/v2")
N, SPANS = 60, 8
WORDS = "dog,cat,bird,bed,tree,house,happy,stop,seven,yes".split(",")
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
rng = np.random.default_rng(0)
unit = lambda X: X / (np.linalg.norm(X, axis=-1, keepdims=True) + 1e-8)  # noqa: E731


def rows_of(path):
    with wave.open(path, "rb") as f:
        x = np.frombuffer(f.readframes(f.getnframes()), "<i2").astype(np.float32) / 32768
    return np.asarray(LiveEar().hear(np.concatenate([np.zeros(1600, np.float32), x, np.zeros(4800, np.float32)])))


def loud_part(R):
    loud = R.sum(1)
    idx = np.nonzero(loud > loud.min() + 0.3 * (loud.max() - loud.min()))[0]
    return R[idx[0]: idx[-1] + 1] if len(idx) else R


def smooth(X, k=5):
    pad = np.pad(X, ((0, 0), (k // 2, k // 2)), mode="edge")
    return np.mean([pad[:, i: i + X.shape[1]] for i in range(k)], axis=0)


def best(X):
    """front_end_lab's best: each moment over its own level and the usual level, smoothed over five bands."""
    return smooth(X / (X.mean(1, keepdims=True) + X.mean()), 5)


def logf(X):
    return smooth(np.log(np.maximum(X, 1e-4) ** (1 / 0.3)), 5)


def spans(X, k=SPANS):
    e = np.linspace(0, len(X), k + 1).astype(int)
    return np.stack([X[a: max(b, a + 1)].mean(0) for a, b in zip(e[:-1], e[1:])])


# --- the test clips (each its speaker's) and a training pool: other words, speakers never asked
test, labels, tspk = [], [], []
for i, w in enumerate(WORDS):
    files = sorted(glob.glob(os.path.join(D, w, "*_nohash_0.wav")))
    for j in rng.permutation(len(files))[:N]:
        on = loud_part(rows_of(files[j]))
        if len(on) >= SPANS:
            test.append(on)
            labels.append(i)
            tspk.append(os.path.basename(files[j]).split("_")[0])
labels, tspk = np.array(labels), np.array(tspk)
others = sorted(d for d in os.listdir(D) if os.path.isdir(os.path.join(D, d)) and not d.startswith("_") and d not in WORDS)
pool, pwords, pspk = [], [], []
for w in others:
    files = [f for f in sorted(glob.glob(os.path.join(D, w, "*.wav"))) if os.path.basename(f).split("_")[0] not in set(tspk)]
    for j in rng.permutation(len(files))[:120]:
        on = loud_part(rows_of(files[j]))
        if len(on) >= SPANS:
            pool.append(on)
            pwords.append(w)
            pspk.append(os.path.basename(files[j]).split("_")[0])
pwords, pspk = np.array(pwords), np.array(pspk)
say(f"{len(test)} test clips of {len(WORDS)} words; a training pool of {len(pool)} clips of {len(others)} other words by {len(set(pspk))} other speakers")


def nearest(F):
    F = unit(np.stack(F).astype(np.float32))
    F = unit(F - F.mean(0))
    S = F @ F.T
    np.fill_diagonal(S, -np.inf)
    j = np.argmax(S, axis=1)
    right = labels[j] == labels
    same_spk = np.mean(tspk[j][~right] == tspk[~right]) if (~right).any() else 0.0
    return float(right.mean()), float(same_spk)


def report(name, F):
    r, s = nearest(F)
    say(f"{name:62s} same word {r:.2f} | of the wrong ones, the same speaker {s:.2f}")


# --- fronts
for fname, front in (("best (level, smoothing)", best), ("log, smoothing", logf)):
    T = [front(c) for c in test]
    P = [front(c) for c in pool]
    report(f"{fname}: spans, band means off", [(spans(x) - spans(x).mean(0)).ravel() for x in T])
    # the talker space: the training speakers' average frames, their strongest directions out of every frame
    allf = np.concatenate(P)
    mu = allf.mean(0)
    spk_means = np.stack([np.concatenate([P[i] for i in np.nonzero(pspk == s)[0]]).mean(0) - mu for s in sorted(set(pspk)) if (pspk == s).sum() >= 3])
    _, _, Vt = np.linalg.svd(spk_means - spk_means.mean(0), full_matrices=False)
    for k in (3, 8, 16):
        Q = Vt[:k]
        out = lambda x: x - (x - mu) @ Q.T @ Q  # noqa: E731
        report(f"{fname}: the talker space out ({k} directions)", [(spans(out(x)) - spans(out(x)).mean(0)).ravel() for x in T])
    # pairs of the same word by two voices: their differences' strongest directions out (on the clips' spans)
    S_ = {i: (spans(x) - spans(x).mean(0)).ravel() for i, x in enumerate(P)}
    diffs = []
    for w in others:
        idx = np.nonzero(pwords == w)[0]
        for a in range(0, len(idx) - 1, 2):
            if pspk[idx[a]] != pspk[idx[a + 1]]:
                diffs.append(S_[idx[a]] - S_[idx[a + 1]])
    _, _, Vd = np.linalg.svd(np.stack(diffs), full_matrices=False)
    for k in (8, 32, 96):
        Q = Vd[:k]
        report(f"{fname}: what differs between voices of one word out ({k}; {len(diffs)} pairs)", [(lambda z: z - z @ Q.T @ Q)((spans(x) - spans(x).mean(0)).ravel()) for x in T])
    # graded units on frames: prototypes by competitive learning on the pool's frames
    for K in (64, 256):
        r_ = np.random.default_rng(K)
        Fr = unit(allf - mu)
        U = Fr[r_.choice(len(Fr), K, replace=False)].copy()
        wins = np.ones(K)
        for n, x in enumerate(Fr[r_.permutation(len(Fr))]):
            c = int(np.argmax(U @ x - 0.3 * (wins / wins.mean() - 1)))
            wins[c] += 1
            U[c] = unit(U[c] + (1.0 / (1 + wins[c] / 5)) * (x - U[c]))
        for tau in (0.05, 0.02):
            def graded(x):
                s = unit(x - mu) @ U.T
                p = np.exp((s - s.max(1, keepdims=True)) / tau)
                return spans(p / p.sum(1, keepdims=True)).ravel()
            report(f"{fname}: graded units, {K} prototypes, temperature {tau}", [graded(x) for x in T])
        def hard(x):
            h = np.zeros((len(x), K))
            h[np.arange(len(x)), np.argmax(unit(x - mu) @ U.T, axis=1)] = 1
            return spans(h).ravel()
        report(f"{fname}: one winner a frame, {K} prototypes", [hard(x) for x in T])
