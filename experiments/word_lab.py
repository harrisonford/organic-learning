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


todo = life + [u for a, b_ in exam.values() for u in a + b_] + [c for cs in clips.values() for c in cs]
missing = [x for x in todo if not os.path.exists(key(x))]
codes_path = os.path.join(CACHE, f"sight_{hashlib.md5(','.join(str(u['image']) for u in life).encode()).hexdigest()}.npy")
if missing or not os.path.exists(codes_path):
    tmp = f"out/tmp/wordlab_{os.getpid()}"
    os.makedirs(tmp)
    for f in (f"brain_s{SEED}.pkl", "childhood.npz", f"hearing_s{SEED}.pkl"):
        shutil.copy(os.path.join(HOME, f), tmp)
    try:
        live = LiveBrain(seed=SEED, home=tmp, emit=lambda e: None)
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


def bag(x, learning):
    S = stretches_of(x).astype(np.float32)
    return layer.bag(S[~np.isnan(S[:, 0])], learning)


M, mean = np.zeros((N, V.shape[1]), np.float32), np.zeros(N, np.float32)
for c, u in enumerate(life):
    b = bag(u, True)
    mean += (b - mean) / (c + 1)
    M += unit(b - mean)[:, None] * V[c][None, :]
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
        tot["the word alone, strangers"] += [first_five(c, w) for c in clips[w]]
        tot.setdefault("chance for the single words", []).append(1 - (1 - p) ** 5)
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
