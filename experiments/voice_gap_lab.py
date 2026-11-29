"""Where in the ear is another voice lost? (2026-11-28 22:48; docs/VISION.md 22:47, 22:48; rule 12.)

The page exam says the raised brain's ear is an ear for one voice. Before anything is mended: at which stage does a
word stop being the same word when another person says it? Single words by many speakers (Speech Commands, for
measuring only) go through the raised brain's ear, nothing learning, and at each stage a clip is described and
asked: is the clip most like it, among all the other clips (other speakers), the same word?

    the cochlea, averaged          the 64 bands' mean over the clip's loud part (what a voice's colour alone gives)
    the cochlea, in time           the loud part cut into 8 equal spans, the bands' mean in each (8 x 64)
      ... the same with each band's own mean over the clip taken off (the colour of a voice and a microphone removed)
      ... the same as differences between neighbouring bands (the shape of the spectrum, not its level)
    the ear's code, averaged       what the hearing cortex and relay give for each frame, averaged over the clip
    the ear's code, in time        the same in 4 equal spans
    the sound units                the units that answered, summed (what the link to sight reads)

Chance is one in the number of words. Each stage also for the childhood's own reader? No single words of that
reader exist; this lab is about what is the same across strangers.

    HOME_DIR=out/live_raised python experiments/voice_gap_lab.py
"""
import glob, os, shutil, sys, time, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from organic.hear_stream import unit  # noqa: E402
from organic.live import LiveBrain, LiveEar  # noqa: E402

WORDS_DIR = os.path.expanduser("~/datasets/speech_commands/v2")
HOME, SEED, N = os.environ.get("HOME_DIR", "out/live_raised"), int(os.environ.get("SEED", 0)), int(os.environ.get("N", 60))
WORDS = os.environ.get("WORDS", "dog,cat,bird,bed,tree,house,happy,stop,seven,yes").split(",")
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731

tmp = f"out/tmp/gap_{os.getpid()}"
os.makedirs(tmp)
for f in (f"brain_s{SEED}.pkl", "childhood.npz", f"hearing_s{SEED}.pkl"):
    shutil.copy(os.path.join(HOME, f), tmp)
try:
    live = LiveBrain(seed=SEED, home=tmp, emit=lambda e: None)
finally:
    shutil.rmtree(tmp)
live.sight.stop = True
b, ear = live.brain, live.brain.kinds_ear
ear.pause()
ear.learning = b.kind_learn = False
state = (ear.mu.copy(), ear.var.copy(), ear.top)
pick = np.random.default_rng(SEED)


class Seen:
    """(2026-11-28 22:54) What the sound units are given is kept, so that the same prototypes can be read in other
    ways than "the one that wins": the SETS most like a stretch, each to its degree."""

    def __init__(self, inner):
        self.inner, self.seen = inner, []

    def __call__(self, x, learning):
        self.seen.append(np.asarray(x, np.float32))
        return self.inner(x, learning)

    def __getattr__(self, k):
        return getattr(self.inner, k)


ear.pairs, ear.triples = Seen(ear.pairs), Seen(ear.triples)


def sets(units, S, k):
    """The k prototypes most like each stretch, each by how far it stands above the next one down; summed."""
    out = np.zeros(len(units.U), np.float32)
    for x in S:
        a = units.U[: units.founded] @ x
        cut = np.sort(a)[-(k + 1)]
        act = np.maximum(a - cut, 0)
        out[: units.founded] += act / (np.linalg.norm(act) + 1e-8)
    return out


def spans(X, k):
    """A clip's frames cut into k equal spans, the mean of each, end to end."""
    edges = np.linspace(0, len(X), k + 1).astype(int)
    return np.concatenate([X[a: max(e, a + 1)].mean(0) for a, e in zip(edges[:-1], edges[1:])])


def describe(path):
    with wave.open(path, "rb") as f:
        x = np.frombuffer(f.readframes(f.getnframes()), "<i2").astype(np.float32) / 32768
    rows = np.asarray(LiveEar().hear(np.concatenate([np.zeros(1600, np.float32), x, np.zeros(4800, np.float32)])))
    loud = rows.sum(1)
    on = rows[loud > loud.min() + 0.3 * (loud.max() - loud.min())]  # the clip's loud part
    if len(on) < 8:
        return None
    ear.mu, ear.var, ear.top = state[0].copy(), state[1].copy(), state[2]
    events, ear.pairs.seen, ear.triples.seen = [], [], []
    for row in rows:
        events += ear.step(row, quiet=False)
    C = np.asarray(ear.C) if len(ear.C) else np.zeros((1, 1024), np.float32)
    events += ear.pause()
    bag = np.zeros(2 * ear.k23, np.float32)
    for what, k, *w in events:
        bag[k + (ear.k23 if what == "triple" else 0)] += w[0] if w else 1.0
    T = spans(on, 8).reshape(8, 64)
    P, T3 = ear.pairs.seen, ear.triples.seen
    more = {"what the sound units are given, averaged": np.concatenate([np.mean(P, axis=0) if P else np.zeros(ear.pairs.U.shape[1], np.float32), np.mean(T3, axis=0) if T3 else np.zeros(ear.triples.U.shape[1], np.float32)])}
    for k in (1, 3, 10, 30, 100):
        more[f"the sound units, the {k} most like a stretch"] = np.concatenate([sets(ear.pairs, P, k), sets(ear.triples, T3, k)])
    return more | {"the cochlea, averaged": on.mean(0), "the cochlea, in time": T.ravel(), "  each band's own mean taken off": (T - T.mean(0)).ravel(),
            "  differences between neighbouring bands": np.diff(T, axis=1).ravel(), "  both": np.diff(T - T.mean(0), axis=1).ravel(),
            "the ear's code, averaged": C.mean(0), "the ear's code, in time": spans(C, 4), "the sound units": bag}


clips, labels = [], []
for i, w in enumerate(WORDS):
    files = sorted(glob.glob(os.path.join(WORDS_DIR, w, "*_nohash_0.wav")))
    for j in pick.permutation(len(files))[:N]:
        d = describe(files[j])
        if d is not None:
            clips.append(d)
            labels.append(i)
labels = np.asarray(labels)
say(f"{len(clips)} clips, each a different speaker's, of {len(WORDS)} words ({', '.join(WORDS)}); the brain of {HOME}; chance {1 / len(WORDS):.2f}")
for stage in clips[0]:
    X = np.stack([c[stage] for c in clips]).astype(np.float32)
    X = unit(X - X.mean(0))
    S = X @ X.T
    np.fill_diagonal(S, -np.inf)
    near = labels[np.argmax(S, axis=1)]
    empty = float((np.abs(np.stack([c[stage] for c in clips])).sum(1) == 0).mean())
    say(f"{stage:42s} the clip most like it is the same word: {np.mean(near == labels):.2f}" + (f"   (nothing answered for {empty:.2f} of the clips)" if empty else ""))
