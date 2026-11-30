"""A bench that examines a sound-unit layer as Kris uses the page (2026-11-28 23:09; docs/VISION.md 23:11; rule 12).

The page exam (experiments/page_exam.py) needs a brain raised for hours. This is its bench: the raised brain's ear
up to the sound units is taken as it is (nothing in it learning; it keeps a stranger's word at 0.47, VISION.md
22:53), and what is tried is the layer after it and how it is read. Single stretches (not the runs of two and three)
go to a layer wired by use (organic/grown.py); a caption's summed unit activity is tied to its photograph by Hebb's
rule, one pass, in the order heard.

    RAISE=one    the layer and link are raised on CAPS captions of the ear's own reader
    RAISE=many   on CAPS captions shared among VOICES readers, in turns of 20 captions a voice

Read at the end, nothing learning, the page exam's way (of the five raising photographs a recall brings up first,
is one a photograph of the thing named?) for: unheard captions of a raising voice; captions of voices never heard;
the word alone by strangers (Speech Commands). And, for the single words, whether the clip most like a clip among
all other speakers' is the same word, on the layer's activity. Transcripts and the single words measure only.

    GAIN=5000 (about 3 units answer) | 500 | 50   LINKS=0.25   N=1024
    RAISE=many VOICES=10 CAPS=3000 python experiments/word_lab.py
"""
import glob, hashlib, json, os, shutil, sys, time, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from organic.grown import GrownLayer  # noqa: E402
from organic.hear_stream import StreamEar, unit  # noqa: E402
from organic.live import LiveBrain, LiveEar  # noqa: E402

DIR, WORDS_DIR, CACHE = os.path.expanduser("~/datasets/spokencoco"), os.path.expanduser("~/datasets/speech_commands/v2"), "out/bench/word_lab_cache"
HOME, SEED = os.environ.get("HOME_DIR", "out/live_raised"), int(os.environ.get("SEED", 0))
RAISE, VOICES, CAPS, PER = os.environ.get("RAISE", "one"), int(os.environ.get("VOICES", 10)), int(os.environ.get("CAPS", 3000)), int(os.environ.get("PER", 40))
N, GAIN, LINKS = int(os.environ.get("N", 1024)), float(os.environ.get("GAIN", 5000)), float(os.environ.get("LINKS", 0.25))
WORDS = "pizza,dog,cat,horse,bird,bed,tree,house,train,giraffe".split(",")
SINGLE = "dog,cat,bird,bed,tree,house,happy,stop,seven,yes".split(",")
# (2026-11-29 00:11) DIET=<words>: the infant's diet (docs/RESEARCH_PAGE_GAP.md B): after a caption whose photograph holds
# one of these things, the word is said once more ALONE, the photograph still in view ("See the doggie? Doggie!"), by
# a stranger who is not one of the exam's (Speech Commands; on this bench only: no brain is raised on it). DIET_EVERY:
# after one such caption in so many.
DIET, DIET_EVERY = [w for w in os.environ.get("DIET", "").split(",") if w], int(os.environ.get("DIET_EVERY", 1))
# (2026-11-29 00:50) TEACH=k: what the page could be (docs/VISION.md 00:38, 00:50): ONE person teaches each word of the
# diet, saying it alone k times in the whole life, each time after a caption whose photograph holds the thing; and is
# examined on other clips of the same word in the same person's voice, never heard. TSEED: which person.
TEACH, TSEED = int(os.environ.get("TEACH", 0)), int(os.environ.get("TSEED", 0))
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
os.makedirs(CACHE, exist_ok=True)

utts = [u for u in map(json.loads, open(os.path.join(DIR, "cochlea.jsonl"))) if u["split"] == "train" and u["rows"] >= 50]
count, words_of, by_speaker = {}, {}, {}
for u in utts:
    count[u["speaker"]] = count.get(u["speaker"], 0) + 1
    words_of.setdefault(u["image"], set()).update(u["text"].lower().split())
    by_speaker.setdefault(u["speaker"], []).append(u)
order = sorted(count, key=count.get, reverse=True)
rng = np.random.default_rng(SEED)
own = order[1]  # the reader that raised the ear
voices = [own] if RAISE == "one" else [own] + order[3: 3 + VOICES - 1]
strangers = set(order[40:140])
taken, life = set(), []
shares = {sp: [] for sp in voices}
for sp in voices:  # a photograph once
    for i in rng.permutation(len(by_speaker[sp])):
        u = by_speaker[sp][i]
        if u["image"] not in taken and len(shares[sp]) < CAPS // len(voices):
            taken.add(u["image"])
            shares[sp].append(u)
for r in range(0, CAPS // len(voices), 20):
    for sp in voices:
        life += shares[sp][r: r + 20]
has = lambda w: np.array([bool({w, w + "s"} & words_of[u["image"]]) for u in life])  # noqa: E731


def with_word(w, speakers, n):
    us = [u for u in utts if u["speaker"] in speakers and u["image"] not in taken and w in u["text"].lower().split()]
    return [us[i] for i in rng.permutation(len(us))[:n]]


exam = {w: (with_word(w, set(voices), PER), with_word(w, strangers, PER)) for w in WORDS}
clips = {w: [sorted(glob.glob(os.path.join(WORDS_DIR, w, "*_nohash_0.wav")))[i] for i in rng.permutation(len(glob.glob(os.path.join(WORDS_DIR, w, "*_nohash_0.wav"))))[:PER]] for w in SINGLE}
# (2026-11-29 23:10) words cut out of SpokenCOCO's captions by many voices (experiments/world/cut_words.py; LIVE.md
# decision 35). CUT_EXAM=w1,w2: the exam's single words also from the cut words of the speakers kept apart as strangers
# (role "stranger"; never in any raising); DIET_SRC=cut: the diet's words from the cut words of raising speakers
# (role "train"), never the raising voice's own
CUT_DIR = os.path.join(DIR, "words")
CUT = [json.loads(l) for l in open(os.path.join(CUT_DIR, "index.jsonl"))] if os.path.exists(os.path.join(CUT_DIR, "index.jsonl")) else []
cut_path = lambda r: os.path.join(CUT_DIR, r["word"], r["uttid"] + ".wav")  # noqa: E731
for w in [w for w in os.environ.get("CUT_EXAM", "").split(",") if w]:
    cs = [cut_path(r) for r in CUT if r["word"] == w and r["role"] == "stranger"]
    clips["cut:" + w] = [cs[i] for i in rng.permutation(len(cs))[:PER]]
DIET_SRC = os.environ.get("DIET_SRC", "commands")

# --- the ear as it is: every utterance's single stretches, worked out once and kept
grams = np.memmap(os.path.join(DIR, "cochlea_64.f16"), np.float16, "r").reshape(-1, 64)
row_of = {i: r for r, i in enumerate(json.load(open(os.path.expanduser("~/datasets/coco_thumbs/train2017_ids.json"))))}
thumbs = np.load(os.path.expanduser("~/datasets/coco_thumbs/train2017_64.npy"), mmap_mode="r")
key = lambda x: os.path.join(CACHE, hashlib.md5((x["uttid"] if isinstance(x, dict) else x).encode()).hexdigest() + ".npy")  # noqa: E731
log = []


class RecEar(StreamEar):
    """The ear, keeping each stretch it closes (and a mark where a run of stretches breaks)."""

    @property
    def chain(self):
        return self.__dict__.get("_chain", [])

    @chain.setter
    def chain(self, v):
        log.append(v[-1] if v else None)
        self.__dict__["_chain"] = v


def stretches_of(x):
    """An utterance's (or a clip's) stretches as the ear cuts them; NaN rows where a run breaks."""
    if os.path.exists(key(x)):
        return np.load(key(x))
    if isinstance(x, dict):
        rows = np.asarray(grams[x["start"]: x["start"] + x["rows"]], np.float32)
    else:
        with wave.open(x, "rb") as f:
            pcm = np.frombuffer(f.readframes(f.getnframes()), "<i2").astype(np.float32) / 32768
        rows = LiveEar().hear(np.concatenate([np.zeros(1600, np.float32), pcm, np.zeros(4800, np.float32)]))
    ear.mu, ear.var, ear.top = state[0].copy(), state[1].copy(), state[2]
    log.clear()
    for row in rows:
        ear.step(row, quiet=False)
    ear.pause()
    D = 2 * ear.n_kinds * ear.bands
    out = np.stack([np.full(D, np.nan, np.float32) if s is None else s for s in log]).astype(np.float16) if log else np.zeros((0, D), np.float16)
    np.save(key(x), out)
    return out


said_alone = {}  # the place in the life -> the clip of the word said alone after it
if DIET:
    # (2026-11-29 00:38) no speaker of the exam's clips, of any word, says a word of the diet (before: only not the same clip)
    examined = {os.path.basename(f).split("_")[0] for cs in clips.values() for f in cs}
    pool = {w: [f for f in sorted(glob.glob(os.path.join(WORDS_DIR, w, "*_nohash_0.wav"))) if os.path.basename(f).split("_")[0] not in examined] for w in DIET}
    if DIET_SRC == "cut":
        pool = {w: [cut_path(r) for r in CUT if r["word"] == w and r["role"] == "train" and r["speaker"] not in set(voices)] for w in DIET}
        say(f"the diet's words cut from captions: " + ", ".join(f"{w} {len(pool[w])}" for w in DIET))
    k, taught = 0, {}
    if TEACH:
        rt = np.random.default_rng(1000 + TSEED)
        for w in DIET:
            by = {}
            for f in sorted(glob.glob(os.path.join(WORDS_DIR, w, "*.wav"))):
                if os.path.basename(f).split("_")[0] not in examined:
                    by.setdefault(os.path.basename(f).split("_")[0], []).append(f)
            able = sorted(sp for sp, fs in by.items() if len(fs) >= TEACH + 2)
            fs = by[able[int(rt.integers(len(able)))]]
            where = [c for c, u in enumerate(life) if {w, w + "s"} & words_of[u["image"]] and c not in said_alone]
            for f, c in zip(fs[:TEACH], rt.permutation(where)[:TEACH]):
                said_alone[int(c)] = f
            taught[w] = fs[TEACH: TEACH + 3]
    for c, u in enumerate(life):
        ws = [w for w in DIET if {w, w + "s"} & words_of[u["image"]]]
        if ws and not TEACH:
            k += 1
            if k % DIET_EVERY == 0:
                w = ws[int(rng.integers(len(ws)))]
                said_alone[c] = pool[w][int(rng.integers(len(pool[w])))]
todo = life + [u for a, b_ in exam.values() for u in a + b_] + [c for cs in clips.values() for c in cs] + list(said_alone.values()) + ([f for fs in taught.values() for f in fs] if DIET else [])
missing = [x for x in todo if not os.path.exists(key(x))]
codes_path = os.path.join(CACHE, f"sight_{hashlib.md5(','.join(str(u['image']) for u in life).encode()).hexdigest()}.npy")
if missing or not os.path.exists(codes_path):
    tmp = f"out/tmp/wordlab_{os.getpid()}"
    os.makedirs(tmp)
    for f in ("brain_s0.pkl", "childhood.npz", "hearing_s0.pkl"):
        shutil.copy(os.path.join(HOME, f), tmp)
    try:
        live = LiveBrain(seed=0, home=tmp, emit=lambda e: None)  # the raised brain is the one there is; SEED is the bench's (which captions, the layer's birth)
    finally:
        shutil.rmtree(tmp)
    live.sight.stop = True
    ear = live.brain.kinds_ear
    ear.pause()
    ear.learning = False
    ear.__class__ = RecEar
    ear.chain = []
    state = (ear.mu.copy(), ear.var.copy(), ear.top)
    if not os.path.exists(codes_path):
        np.save(codes_path, np.stack([live.cortex.whole(np.asarray(thumbs[row_of[u["image"]]]).astype(np.float32) / 255, 4) for u in life]).astype(np.float16))
        say("the photographs' codes")
    if missing:
        say(f"{len(missing)} utterances and clips go through the ear (kept in {CACHE})")
        for i, x in enumerate(missing):  # (several of these runs at once share the work: each skips what is kept)
            if not os.path.exists(key(x)):
                stretches_of(x)
            if (i + 1) % 500 == 0:
                say(f"   {i + 1} of {len(missing)}")
V = np.load(codes_path).astype(np.float32)
say(f"raised on {len(life)} captions of {len(voices)} voice(s); {N} units, gain {GAIN:g}, a unit keeps {LINKS:g} of the lines")

# --- the layer and its link to sight, one pass
D = stretches_of(life[0]).shape[1]
layer = GrownLayer(N, D, SEED, fan=LINKS, gain=GAIN)
UNITS_KIND, TAU_F = os.environ.get("UNITS", "stretches"), float(os.environ.get("TAU_F", 0.05))
# (2026-11-29 12:40) UNITS=frames: graded units over every 10 ms frame (docs/VISION.md 12:40; docs/RESEARCH_VOICES.md 2):
# the front end (each moment over its own level and the usual level, smoothed over five bands), N prototypes learned
# by competitive learning with a conscience as the frames are heard (the winner moves, its step falling with its use),
# and each frame answering as a soft set (softmax at temperature TAU_F over its likeness to each); an utterance is the
# sum of its frames' answers (no order, as the brain's traces sum). The raised ear is not used at all.
if UNITS_KIND == "frames":
    from organic.live import LiveEar as _LE
    fcache = os.path.join(CACHE, "frames")
    os.makedirs(fcache, exist_ok=True)

    def frames_of(x):
        k_ = os.path.join(fcache, os.path.basename(key(x)))
        if os.path.exists(k_):
            return np.load(k_)
        if isinstance(x, dict):
            R = np.asarray(grams[x["start"]: x["start"] + x["rows"]], np.float32)
        else:
            with wave.open(x, "rb") as f:
                pcm = np.frombuffer(f.readframes(f.getnframes()), "<i2").astype(np.float32) / 32768
            R = np.asarray(_LE().hear(np.concatenate([np.zeros(1600, np.float32), pcm, np.zeros(4800, np.float32)])))
        loud = R.sum(1)
        R = R[loud > loud.min() + 0.3 * (loud.max() - loud.min())] if len(R) else R  # what is loud (sound, not silence)
        X = R / (R.mean(1, keepdims=True) + R.mean() + 1e-8)
        X = np.mean([np.pad(X, ((0, 0), (2, 2)), mode="edge")[:, i: i + X.shape[1]] for i in range(5)], axis=0)
        np.save(k_, X.astype(np.float16))
        return X.astype(np.float16)

    class Frames:
        def __init__(self, n, seed):
            self.U, self.wins, self.mu, self.seen, self.r = None, np.ones(n), None, 0, np.random.default_rng(seed)
            self.n = n

        def bag(self, X, learning):
            X = np.asarray(X, np.float32)
            if not len(X):
                return np.zeros(self.n, np.float32)
            if self.U is None:  # born: prototypes at the first frames heard
                self.mu = X.mean(0)
                self.U = unit(X[self.r.integers(len(X), size=self.n)] - self.mu + 0.01 * self.r.standard_normal((self.n, X.shape[1])))
            if learning:
                for x in X:
                    self.seen += 1
                    self.mu += (x - self.mu) / min(self.seen, 20000)
                    v = unit(x - self.mu)
                    c = int(np.argmax(self.U @ v - 0.3 * (self.wins / self.wins.mean() - 1)))
                    self.wins[c] += 1
                    self.U[c] = unit(self.U[c] + (1.0 / (1 + self.wins[c] / 5)) * (v - self.U[c]))
            Sm = unit(X - self.mu) @ self.U.T
            P = np.exp((Sm - Sm.max(1, keepdims=True)) / TAU_F)
            return (P / P.sum(1, keepdims=True)).sum(0).astype(np.float32)

        def state(self):
            u = np.sort(self.wins)[::-1]
            return {"share active": 1.0, "units carrying half of all activity": int(np.searchsorted(np.cumsum(u) / u.sum(), 0.5)) + 1, "never active": int((self.wins <= 1).sum()), "furthest from rest": 0.0}

    layer = Frames(N, SEED)


def bag(x, learning):
    if UNITS_KIND == "frames":
        return layer.bag(frames_of(x), learning)
    S = stretches_of(x).astype(np.float32)
    return layer.bag(S[~np.isnan(S[:, 0])], learning)


M, mean = np.zeros((N, V.shape[1]), np.float32), np.zeros(N, np.float32)
heard = 0
for c, u in enumerate(life):
    for x in [u] + ([said_alone[c]] if c in said_alone else []):  # the caption; then, on the diet, the word alone, the same photograph in view
        b = bag(x, True)
        heard += 1
        mean += (b - mean) / heard
        M += unit(b - mean)[:, None] * V[c][None, :]
if DIET:
    say(f"the diet: {len(said_alone)} words said alone after their captions ({', '.join(DIET)}), {len(said_alone) / len(life):.3f} of the captions")
st = layer.state()
say(f"the layer: share active {st['share active']:.4f}; half of all activity on {st['units carrying half of all activity']} of {N} units; never active {st['never active']}; furthest from rest {st['furthest from rest']:.1e}")

# --- read the page exam's way
Vn = unit(V - V.mean(0))


def first_five(x, w):
    b = bag(x, False)
    if not b.any():
        return None
    return bool(has(w)[np.argsort(-(Vn @ unit(unit(b - mean) @ M)))[:5]].any())


tot = {"chance": [], "captions, a raising voice": [], "captions, voices never heard": [], "the word alone, strangers": []}
for w in WORDS:
    p = float(has(w).mean())
    tot["chance"].append(1 - (1 - p) ** 5)
    tot["captions, a raising voice"] += [first_five(u, w) for u in exam[w][0]]
    tot["captions, voices never heard"] += [first_five(u, w) for u in exam[w][1]]
    if w in clips:
        got = [first_five(c, w) for c in clips[w]]
        tot["the word alone, strangers"] += got
        tot.setdefault("chance for the single words", []).append(1 - (1 - p) ** 5)
        say(f"   the word alone, strangers: {w:6s} {np.mean([x for x in got if x is not None]):.2f} (five at chance {1 - (1 - p) ** 5:.2f}; in {int(has(w).sum())} of the raising photographs" + (f"; said alone {sum(1 for f in said_alone.values() if os.sep + w + os.sep in f)} times" if DIET else "") + ")")
for ck in [k for k in clips if k.startswith("cut:")]:
    # (2026-11-29 23:10) words cut from captions by speakers kept apart (strangers), each word's own chance
    # (2026-11-30 00:13: the loop's name had shadowed the cache's `key` and the first runs failed there)
    w = ck[4:]
    p = float(has(w).mean())
    got = [first_five(c, w) for c in clips[ck]]
    tot.setdefault("a cut word, strangers", []).extend(got)
    tot.setdefault("chance for the cut words", []).append(1 - (1 - p) ** 5)
    say(f"   a cut word, strangers: {w:8s} {np.mean([x for x in got if x is not None]):.2f} (five at chance {1 - (1 - p) ** 5:.2f}; n={len(got)})")
if DIET and TEACH:
    tot["the word alone, the one who taught it"] = [first_five(f, w) for w, fs in taught.items() for f in fs]
share = lambda v: f"{np.mean([x for x in v if x is not None]):.2f} (n={len(v)}" + (f", {sum(x is None for x in v)} called up nothing)" if any(x is None for x in v) else ")")  # noqa: E731
say("THE EXAM, first five photographs hold the thing named: " + "; ".join(f"{k}: {share(v)}" for k, v in tot.items()))
B, lab = [], []
for i, w in enumerate(SINGLE):
    for c in clips[w]:
        B.append(bag(c, False))
        lab.append(i)
B, lab = np.stack(B), np.asarray(lab)
X = unit(B - B.mean(0))
S = X @ X.T
np.fill_diagonal(S, -np.inf)
say(f"SINGLE WORDS by strangers ({len(lab)} clips, {len(SINGLE)} words; chance {1 / len(SINGLE):.2f}): the clip most like it is the same word: {np.mean(lab[np.argmax(S, axis=1)] == lab):.2f}; nothing answered for {np.mean(~B.any(1)):.2f}; stretches a clip {np.mean([(~np.isnan(stretches_of(c)[:, 0])).sum() for cs in clips.values() for c in cs]):.1f}")
