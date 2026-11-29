"""What, done to the cochlea's rows before anything is learned, makes a stranger's word more the same word?
(2026-11-28 23:22; docs/VISION.md 23:22; docs/RESEARCH_PAGE_GAP.md A and C; rule 12.)

600 single words (ten words, sixty strangers each; Speech Commands, for measuring only) through the cochlea alone.
A clip is its loud part cut into SPANS equal spans, the 64 bands' mean in each; the question, as in
experiments/voice_gap_lab.py: is the clip most like a clip, among all other speakers', the same word? (Chance 0.10;
the bare pattern gave 0.54, and 0.59 with each band's own mean over the clip taken off.) Tried on top of that:

    smooth k        the bands smoothed over k neighbours (the envelope, not the harmonics of the voice)
    shift s         two clips are compared at the best of the shifts of -s..s bands along the frequency axis
                    (a longer or shorter vocal tract moves the whole pattern along it)
    level           each span's bands divided by that span's own overall level (how loud is not what the word is)
    contrast        each band less its mean over the clip, over its spread over the clip (both, per band)
    change          the difference between neighbouring spans (what changes, not what stays: the voice stays)

Nothing here learns; it says what an ear's front end could hand its learners. What biology does of these is the
survey's question; which of them matter for strangers' words is this lab's.

    python experiments/front_end_lab.py
"""
import glob, os, sys, time, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from organic.live import LiveEar  # noqa: E402

WORDS_DIR, SEED, N, SPANS = os.path.expanduser("~/datasets/speech_commands/v2"), int(os.environ.get("SEED", 0)), int(os.environ.get("N", 60)), int(os.environ.get("SPANS", 8))
WORDS = os.environ.get("WORDS", "dog,cat,bird,bed,tree,house,happy,stop,seven,yes").split(",")
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
pick = np.random.default_rng(SEED)


def spans(X, k):
    edges = np.linspace(0, len(X), k + 1).astype(int)
    return np.stack([X[a: max(e, a + 1)].mean(0) for a, e in zip(edges[:-1], edges[1:])])


clips, labels = [], []
for i, w in enumerate(WORDS):
    files = sorted(glob.glob(os.path.join(WORDS_DIR, w, "*_nohash_0.wav")))
    for j in pick.permutation(len(files))[:N]:
        with wave.open(files[j], "rb") as f:
            x = np.frombuffer(f.readframes(f.getnframes()), "<i2").astype(np.float32) / 32768
        rows = np.asarray(LiveEar().hear(np.concatenate([np.zeros(1600, np.float32), x, np.zeros(4800, np.float32)])))
        loud = rows.sum(1)
        on = rows[loud > loud.min() + 0.3 * (loud.max() - loud.min())]
        if len(on) >= SPANS:
            clips.append(spans(on, SPANS))
            labels.append(i)
T, labels = np.stack(clips), np.asarray(labels)  # clips x spans x bands
say(f"{len(T)} clips of {len(WORDS)} words, each a different speaker's; {SPANS} spans of 64 bands; chance {1 / len(WORDS):.2f}")


def smooth(X, k):
    if k <= 1:
        return X
    pad = np.pad(X, ((0, 0), (0, 0), (k // 2, k // 2)), mode="edge")
    return np.mean([pad[:, :, i: i + X.shape[2]] for i in range(k)], axis=0)


def same_word(X, shift=0):
    """The share of clips whose most similar other clip is the same word; with `shift`, at the best shift of bands."""
    best = np.full((len(X), len(X)), -np.inf, np.float32)
    for s in range(-shift, shift + 1):
        A = X[:, :, max(0, s): X.shape[2] + min(0, s)].reshape(len(X), -1)   # this clip, moved by s bands
        B = X[:, :, max(0, -s): X.shape[2] + min(0, -s)].reshape(len(X), -1)  # against the other, where they overlap
        A = A - A.mean(0)
        B = B - B.mean(0)
        A /= np.linalg.norm(A, axis=1, keepdims=True) + 1e-8
        B /= np.linalg.norm(B, axis=1, keepdims=True) + 1e-8
        best = np.maximum(best, A @ B.T)
    np.fill_diagonal(best, -np.inf)
    return float(np.mean(labels[np.argmax(best, axis=1)] == labels))


off = lambda X: X - X.mean(1, keepdims=True)  # noqa: E731  each band's own mean over the clip taken off
forms = {
    "the bare pattern": T,
    "each band's mean over the clip off": off(T),
    "level: each span over its own level": off(T / (T.sum(2, keepdims=True) + 1e-8)),
    "contrast: each band less its mean over its spread": off(T) / (T.std(1, keepdims=True) + 1e-3),
    # (2026-11-28 23:23) as an ear on a clock can do it: each moment's bands over that moment's level plus the usual level
    "level, held by the usual level (divisive)": off(T / (T.mean(2, keepdims=True) + T.mean())),
    "the same, then each band over its spread": off(T / (T.mean(2, keepdims=True) + T.mean())) / ((T / (T.mean(2, keepdims=True) + T.mean())).std(1, keepdims=True) + 1e-3),
    "change between neighbouring spans": np.diff(T, axis=1),
}
for name, X in forms.items():
    say(f"{name:52s} " + "  ".join(f"smooth {k}: {same_word(smooth(X, k)):.2f}" for k in (1, 3, 5, 9)))
for k in (1, 5):
    X = smooth(off(T), k)
    say(f"band means off, smooth {k}, compared at the best shift:   " + "  ".join(f"shift {s}: {same_word(X, s):.2f}" for s in (0, 1, 2, 3, 5)))
