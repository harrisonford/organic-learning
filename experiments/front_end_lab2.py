"""Untried biology for strangers' words, before anything is learned (2026-11-29 12:07; docs/VISION.md 12:07; Kris, about
12:00: "probar biological mechanisms que no hemos probado").

The measure of experiments/front_end_lab.py: 600 single words (ten words, sixty strangers each; Speech Commands, for
measuring only) through the cochlea; is the clip most like a clip, among all OTHER speakers', the same word? (chance
0.10; the bare pattern in time 0.54; each moment over its level and the bands smoothed over five: 0.75.) Tried here:

  adaptation      per-channel energy normalisation (PCEN; Wang et al. 2017; a stand-in for the adaptation of auditory
                  nerve and brainstem): each band's energy divided by a running average of itself (time constant TAU_A),
                  then root-compressed. The ear's gain set by what each band has just heard.
  onsets          the change from row to row, rectified into "rising" and "falling" channels (onset and offset cells).
  modulations     the spectro-temporal modulation content of the word (the Chi-Ru-Shamma cortical model's idea: cortex
                  cells tuned to how fast energy changes in time and across frequency): the magnitude of the 2D Fourier
                  transform of the word's cochleagram, low rates and scales only. It ignores where in time and in
                  frequency a pattern sits: a longer or shorter vocal tract, or a slower talker, moves the pattern and
                  not its magnitude spectrum.
  the talker      extrinsic normalisation (Ladefoged and Broadbent): the listener has heard this talker before; each band
                  less the talker's long-term average spectrum, taken from his OTHER words (never this clip).
  time            elastic alignment of two words (dynamic time warping) in place of eight equal spans: a slower talker's
                  word matched to a faster one's (a stand-in for the syllable-rate tracking of theta rhythms).
Each alone and with the best of front_end_lab (the moment over its level, five-band smoothing).

    python experiments/front_end_lab2.py
"""
import glob, os, sys, time, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from organic.live import LiveEar  # noqa: E402

D = os.path.expanduser("~/datasets/speech_commands/v2")
N, SPANS, SEED = int(os.environ.get("N", 60)), 8, 0
WORDS = "dog,cat,bird,bed,tree,house,happy,stop,seven,yes".split(",")
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
rng = np.random.default_rng(SEED)


def rows_of(path):
    with wave.open(path, "rb") as f:
        x = np.frombuffer(f.readframes(f.getnframes()), "<i2").astype(np.float32) / 32768
    return np.asarray(LiveEar().hear(np.concatenate([np.zeros(1600, np.float32), x, np.zeros(4800, np.float32)])))


def loud_part(R):
    loud = R.sum(1)
    on = loud > loud.min() + 0.3 * (loud.max() - loud.min())
    idx = np.nonzero(on)[0]
    return R[idx[0]: idx[-1] + 1] if len(idx) else R


def spans(X, k=SPANS):
    e = np.linspace(0, len(X), k + 1).astype(int)
    return np.stack([X[a: max(b, a + 1)].mean(0) for a, b in zip(e[:-1], e[1:])])


def smooth(X, k=5):
    pad = np.pad(X, ((0, 0), (k // 2, k // 2)), mode="edge")
    return np.mean([pad[:, i: i + X.shape[1]] for i in range(k)], axis=0)


def level(X):
    return X / (X.mean(1, keepdims=True) + X.mean())


def pcen(R, tau=0.4, alpha=0.98, delta=2.0, r=0.5):
    E = np.maximum(R, 0) ** (1 / 0.3)  # back to energy (the cochlea compresses by a power of 0.3)
    E = E / (E.mean() + 1e-8)
    s = 0.01 / tau
    M, out = E[0].copy(), []
    for e in E:
        M = (1 - s) * M + s * e
        out.append((e / (1e-6 + M) ** alpha + delta) ** r - delta ** r)
    return np.array(out)


def onsets(X):
    d = np.diff(smooth(X, 3), axis=0, prepend=X[:1])
    return np.concatenate([np.maximum(d, 0), np.maximum(-d, 0)], axis=1)


def modulations(X, rates=12, scales=16):
    """The magnitude of the 2D Fourier transform of the word's cochleagram (rows padded to one second), the lowest
    rates (up to about 12 Hz) and scales."""
    Y = np.zeros((100, X.shape[1]), np.float32)
    Y[: min(100, len(X))] = X[:100] - X.mean()
    F = np.abs(np.fft.rfft2(Y))
    return np.concatenate([F[:rates, :scales].ravel(), F[-rates + 1:, :scales].ravel()])


# --- the clips, and each speaker's other words (for the talker's long-term spectrum)
clips, labels, speakers, raw = [], [], [], {}
for i, w in enumerate(WORDS):
    files = sorted(glob.glob(os.path.join(D, w, "*_nohash_0.wav")))
    for j in rng.permutation(len(files))[:N]:
        R = rows_of(files[j])
        on = loud_part(R)
        if len(on) >= SPANS:
            clips.append(on)
            labels.append(i)
            speakers.append(os.path.basename(files[j]).split("_")[0])
labels = np.array(labels)
talker = {}
for sp in set(speakers):
    others = [f for f in glob.glob(os.path.join(D, "*", sp + "_nohash_*.wav")) if f.split(os.sep)[-2] not in WORDS][:6]
    if others:
        talker[sp] = np.concatenate([loud_part(rows_of(f)) for f in others]).mean(0)
say(f"{len(clips)} clips of {len(WORDS)} words, each a different speaker's; the talker's other words known for {sum(sp in talker for sp in speakers)} of them; chance {1 / len(WORDS):.2f}")


def same_word(F):
    F = np.stack(F).astype(np.float32)
    F = F - F.mean(0)
    F /= np.linalg.norm(F, axis=1, keepdims=True) + 1e-8
    S = F @ F.T
    np.fill_diagonal(S, -np.inf)
    return float(np.mean(labels[np.argmax(S, axis=1)] == labels))


def form(f):
    return [f(c, sp) for c, sp in zip(clips, speakers)]


off = lambda T: T - T.mean(0)  # noqa: E731  each band's mean over the clip taken off
best = lambda X: smooth(level(X), 5)  # noqa: E731  front_end_lab's best
rows = {
    "the pattern in time (front_end_lab: 0.54)": form(lambda X, sp: spans(X).ravel()),
    "the best of front_end_lab (level, smoothing; 0.75)": form(lambda X, sp: off(spans(best(X))).ravel()),
    "adaptation (PCEN), 400 ms": form(lambda X, sp: off(spans(pcen(X))).ravel()),
    "adaptation (PCEN), 400 ms, smoothed": form(lambda X, sp: off(spans(smooth(pcen(X), 5))).ravel()),
    "adaptation (PCEN), 100 ms, smoothed": form(lambda X, sp: off(spans(smooth(pcen(X, tau=0.1), 5))).ravel()),
    "onsets and offsets": form(lambda X, sp: spans(onsets(X)).ravel()),
    "the best, with onsets and offsets beside it": form(lambda X, sp: np.concatenate([off(spans(best(X))).ravel(), 0.5 * spans(onsets(best(X))).ravel()])),
    "modulations (2D spectrum magnitude)": form(lambda X, sp: modulations(X)),
    "modulations of the best": form(lambda X, sp: modulations(best(X))),
    "the best, with its modulations beside it": form(lambda X, sp: np.concatenate([off(spans(best(X))).ravel() / 1.0, modulations(best(X)) / (np.linalg.norm(modulations(best(X))) + 1e-8) * np.linalg.norm(off(spans(best(X))))])),
    "the talker's spectrum taken off": form(lambda X, sp: spans(X - talker.get(sp, X.mean(0))).ravel()),
    "the best, the talker's spectrum taken off": form(lambda X, sp: spans(best(X) - best(talker.get(sp, X.mean(0))[None])[0]).ravel()),
}
for name, F in rows.items():
    say(f"{name:56s} same word: {same_word(F):.2f}")


def dtw(A, B):
    """The cost of the best elastic alignment of two words (cosine distance row by row), over the length of the path."""
    A = A / (np.linalg.norm(A, axis=1, keepdims=True) + 1e-8)
    B = B / (np.linalg.norm(B, axis=1, keepdims=True) + 1e-8)
    C = 1 - A @ B.T
    n, m = C.shape
    acc = np.full((n + 1, m + 1), np.inf)
    acc[0, 0] = 0
    for i in range(1, n + 1):
        for j in range(max(1, i - 2 * max(n, m) // 3), min(m, i + 2 * max(n, m) // 3) + 1):
            acc[i, j] = C[i - 1, j - 1] + min(acc[i - 1, j], acc[i, j - 1], acc[i - 1, j - 1])
    return acc[n, m] / (n + m)


for name, f in (("time: elastic alignment of the best", lambda X: best(X) - best(X).mean(0)),):
    Z = [f(c)[::2] for c in clips]  # every other row (20 ms), for time
    hits = []
    for a in np.random.default_rng(1).permutation(len(Z))[:200]:  # 200 words asked against all, for time
        d = [dtw(Z[a], Z[b]) if b != a else np.inf for b in range(len(Z))]
        hits.append(labels[int(np.argmin(d))] == labels[a])
    say(f"{name:56s} same word: {np.mean(hits):.2f} (200 words asked)")
