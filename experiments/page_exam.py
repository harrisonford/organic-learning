"""The page exam: a brain is asked what Kris asks it on the live page (2026-11-28 22:46; docs/VISION.md 22:47; Kris,
22:40: "validation through the kid a app is failing immensely how can we make it so training and then experience
on kid a app is more aligned").

What was measured while a brain was raised: a whole caption, in the voice that raised it, finds its photograph among
a thousand. What Kris does on the page: says ONE word in HIS voice, or types a word or a question, and looks at
what comes up. This exam asks the raised brain those things through the code the page runs (organic/live.py
LiveBrain, its ear, its letters, its recall among the photographs of its childhood), nothing learning, and scores
them one way: of the five childhood photographs a recall brings up first, is one a photograph of the thing named
(the word is in one of that photograph's captions)? Beside each, what five photographs at chance would give.

A ladder, so that the place where it breaks can be seen:
  1. the word typed alone                               (the page's text box; the one thing that works for Kris)
  2. the word typed in a question ("do you like pizza")
  3. a whole caption with the word, the childhood's voice, never heard
  4. a whole caption with the word, voices never heard
  5. the word alone, voices never heard                 (Speech Commands, CC BY 4.0: one-second single words by
                                                         thousands of speakers; only the words it has)
Transcripts and the single-word set are for measuring only; nothing here teaches the brain anything.

    HOME_DIR=out/live_raised python experiments/page_exam.py
"""
import glob, json, os, shutil, sys, time, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from organic.hear_stream import unit  # noqa: E402
from organic.live import LiveBrain, LiveEar  # noqa: E402

DIR, WORDS_DIR = os.path.expanduser("~/datasets/spokencoco"), os.path.expanduser("~/datasets/speech_commands/v2")
HOME, READER, SEED, TEST, N = os.environ.get("HOME_DIR", "out/live_raised"), os.environ.get("READER", "top2"), int(os.environ.get("SEED", 0)), 1000, int(os.environ.get("N", 40))
WORDS = os.environ.get("WORDS", "pizza,dog,cat,horse,bird,bed,tree,house,train,giraffe").split(",")
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731

# the childhood's photographs in its own order (as experiments/live_childhood.py chose them), and every caption of each
rng = np.random.default_rng(SEED)
utts = [u for u in map(json.loads, open(os.path.join(DIR, "cochlea.jsonl"))) if u["split"] == "train" and u["rows"] >= 50]
count, words_of = {}, {}
for u in utts:
    count[u["speaker"]] = count.get(u["speaker"], 0) + 1
    words_of.setdefault(u["image"], set()).update(u["text"].lower().split())
order = sorted(count, key=count.get, reverse=True)
if READER == "house":  # (2026-11-28 22:58) a brain raised by a household of voices: its childhood as live_childhood.py chose it
    HOUSE, EACH, BLOCK = int(os.environ.get("HOUSE", 30)), int(os.environ.get("EACH", 300)), int(os.environ.get("BLOCK", 20))
    by_speaker, taken = {}, set()
    for u in utts:
        by_speaker.setdefault(u["speaker"], []).append(u)

    def pick_(speaker, n):
        out = []
        for i in rng.permutation(len(by_speaker[speaker])):
            u = by_speaker[speaker][i]
            if u["image"] not in taken:
                taken.add(u["image"])
                out.append(u)
                if len(out) == n:
                    break
        return out

    house, strangers = order[3: 3 + HOUSE], order[3 + HOUSE: 3 + 2 * HOUSE]
    per = -(-TEST // HOUSE)
    test_u = [u for sp in house for u in pick_(sp, per)][:TEST]
    test_strange = [u for sp in strangers for u in pick_(sp, per)][:TEST]
    lives = {sp: pick_(sp, EACH) for sp in house}
    life_u = [u for r in range(EACH // BLOCK) for sp in rng.permutation(house) for u in lives[sp][r * BLOCK: (r + 1) * BLOCK]]
    who = set(house)
else:
    who = {order[int(READER[3:] or 1) - 1]}
    by_image = {}
    for u in utts:
        if u["speaker"] in who:
            by_image.setdefault(u["image"], []).append(u)
    images = sorted(by_image)
    images = [images[i] for i in rng.permutation(len(images))]
    test_u = [by_image[i][int(rng.integers(len(by_image[i])))] for i in images[:TEST]]
    life_u = [by_image[i][int(rng.integers(len(by_image[i])))] for i in images[TEST:]]
grams = np.memmap(os.path.join(DIR, "cochlea_64.f16"), np.float16, "r").reshape(-1, 64)
raw = lambda u: np.asarray(grams[u["start"]: u["start"] + u["rows"]], np.float32)  # noqa: E731

tmp = f"out/tmp/exam_{os.getpid()}"  # the brain is read from a copy: the exam leaves nothing behind
os.makedirs(tmp)
for f in (f"brain_s{SEED}.pkl", "childhood.npz", f"hearing_s{SEED}.pkl"):
    shutil.copy(os.path.join(HOME, f), tmp)
try:
    live = LiveBrain(seed=SEED, home=tmp, emit=lambda e: None)
finally:
    shutil.rmtree(tmp)
live.sight.stop = True
b, ear, C = live.brain, live.brain.kinds_ear, live.childhood[0]
if os.environ.get("GRAFT", "0") != "0":  # (2026-11-29 02:58) the ear given a layer for single stretches, as experiments/teach_exam.py shaped it
    import pickle
    ear.add_singles(pickle.load(open(os.environ.get("SINGLES", "out/bench/singles_shaped_top2_n1500.pkl"), "rb")))
    ear.singles_learn = False
    b.grow_kinds()
b.recall_each = os.environ.get("EACH", "0") != "0"  # recall by each sounding unit's own link (organic/stream.py)
assert len(C) <= len(life_u), (len(C), len(life_u))
has = lambda w: np.array([bool({w, w + "s"} & words_of[u["image"]]) for u in life_u[: len(C)]])  # noqa: E731
say(f"the brain of {HOME}: {b.t / 3600:.1f} hours old, {len(C)} photographs of its childhood; sound units: {type(ear.pairs).__name__}, {ear.n_units()} in all; recall by each unit's own link: {'yes' if b.recall_each else 'no'}")
ear.pause()
ear.learning = b.kind_learn = False
state = (ear.mu.copy(), ear.var.copy(), ear.top)


def first_five(r, w):
    """Of the five childhood photographs a recall brings up first, is one a photograph of the thing named?"""
    return None if r is None else bool(has(w)[np.argsort(-(C @ unit(r)))[:5]].any())


def typed(text, w):
    L = b.letters
    kept, was = L.trace.copy(), (b.typed, b.typed_at)
    L.trace[:], b.typed = 0, b" "
    for byte in text.encode():
        b.type(byte)
    r = L.recall()
    L.trace[:], (b.typed, b.typed_at) = kept, was
    return first_five(r, w)


def heard(rows, w):
    ear.mu, ear.var, ear.top = state[0].copy(), state[1].copy(), state[2]
    b.kind_trace[:] = 0
    total, events = np.zeros_like(b.kind_trace), []
    for row in rows:
        b._hear_kinds(row, True, events)
        total += b.kind_trace
    for what, k, *x in ear.pause():
        b.kind_trace[ear.index(what, k)] += x[0] if x else 1.0
    total += b.kind_trace * 25
    return first_five(b.recall(total) if total.any() else None, w), len(events)


def clip(path):
    with wave.open(path, "rb") as f:
        x = np.frombuffer(f.readframes(f.getnframes()), "<i2").astype(np.float32) / 32768
        assert f.getframerate() == 16000 and f.getnchannels() == 1, path
    return LiveEar().hear(np.concatenate([np.zeros(1600, np.float32), x, np.zeros(4800, np.float32)]))


share = lambda v: (f"{np.mean([x for x in v if x is not None]):.2f}" if any(x is not None for x in v) else "  - ") + (f" ({sum(x is None for x in v)} of {len(v)} called up nothing)" if any(x is None for x in v) else "")  # noqa: E731
pick = np.random.default_rng(SEED + 1)
seen = {u["image"] for u in life_u}
rows_out, totals = [], {k: [] for k in ("chance", "typed", "question", "own voice", "other voices", "single word")}
for w in WORDS:
    p = float(has(w).mean())
    chance = 1 - (1 - p) ** 5
    with_w = [u for u in utts if w in u["text"].lower().split() and u["image"] not in seen]
    own = [u for u in with_w if u["speaker"] in who]
    other = [u for u in with_w if u["speaker"] not in who]
    own = [own[i] for i in pick.permutation(len(own))[:N]]
    other = [other[i] for i in pick.permutation(len(other))[:N]]
    files = sorted(glob.glob(os.path.join(WORDS_DIR, w, "*_nohash_0.wav")))
    files = [files[i] for i in pick.permutation(len(files))[:N]]
    r_typed, r_q = [typed(w, w)], [typed(q, w) for q in (f"do you like {w}", f"can you say {w}", f"where is the {w}")]
    r_own = [heard(raw(u), w)[0] for u in own]
    r_other = [heard(raw(u), w)[0] for u in other]
    single = [heard(clip(f), w) for f in files]
    r_single, kinds = [s[0] for s in single], [s[1] for s in single]
    for k, v in (("chance", [chance]), ("typed", r_typed), ("question", r_q), ("own voice", r_own), ("other voices", r_other), ("single word", r_single)):
        totals[k] += [float(x) for x in v if x is not None]
    say(f"{w:8s} in {p:.3f} of its childhood's photographs (five at chance: {chance:.2f}) | typed alone: {share(r_typed)} | in a question: {share(r_q)} | a caption, its own voice ({len(own)}): {share(r_own)}"
        f" | a caption, other voices ({len(other)}): {share(r_other)} | the word alone, other voices ({len(files)}): {share(r_single)}" + (f"; sound units a clip {np.mean(kinds):.1f}" if kinds else ""))
say("ALL WORDS, the share of recalls whose first five photographs hold the thing named: " + "; ".join(f"{k}: {np.mean(v):.2f} (n={len(v)})" if v else f"{k}: -" for k, v in totals.items()))
say("answers in words, spoken or typed, to any of it: none (the brain has no way yet to put a word out)")
