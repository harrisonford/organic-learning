"""When a word form's links are made (2026-11-30 07:17; docs/VISION.md 07:13 and 07:17).

A form is met when its letters end (a space), and its links to what sounds and what is seen are then made by Hebb's
rule while its trace lasts (organic/word_forms.py, `tau` 2 s as built). In a caption that takes the two or three words
after it; after a word alone, the half second of quiet and the start of the next thing heard. TAU sets the form's trace:
0.3 s ties the form to what is in the sound trace when it is met (the word, heard over the last second) and little after,
as an eligibility trace and a plateau would (behavioural-timescale plasticity reaches seconds back from the plateau
more than forward, Bittner et al. 2017; mine, the 0.3 s).

Fresh forms on a raised brain, nothing else learning (its ear, its links, as they are): the brain kept at a level hears
WORDS cut words from the raising voices (the cut set's first 16,531 lines, as the exams), then CAPTIONS of the raising
voices' captions, each as the childhood gives them (the photograph in view, the letters spread over the sound, then
half a second of quiet); the brain is kept after each stage to out/tmp/forms_bench_<TAG>/<stage>/ for
experiments/typing_exam.py.

    HOME_DIR=out/live_raised_many LEVEL=20000 TAU=0.3 WORDS=6000 CAPTIONS=2000 TAG=t03 python experiments/forms_timing_bench.py
"""
import json, os, pickle, shutil, sys, time
import numpy as np
sys.path.insert(0, os.getcwd())
from organic.live import LiveBrain, LiveEar  # noqa: E402

HOME, LEVEL, SEED = os.environ.get("HOME_DIR", "out/live_raised_many"), os.environ.get("LEVEL", "20000"), int(os.environ.get("SEED", 0))
TAU, WORDS, CAPTIONS, TAG = float(os.environ.get("TAU", 2.0)), int(os.environ.get("WORDS", 6000)), int(os.environ.get("CAPTIONS", 2000)), os.environ.get("TAG", "t")
SILENCE = 50
D = os.path.expanduser("~/datasets/spokencoco")
OUT = f"out/tmp/forms_bench_{TAG}"
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731

tmp = os.path.join(OUT, "start")
os.makedirs(tmp, exist_ok=True)
for f in ("childhood.npz", f"hearing_s{SEED}.pkl"):
    if os.path.exists(os.path.join(HOME, f)):
        shutil.copy(os.path.join(HOME, f), tmp)
shutil.copy(os.path.join(HOME, f"brain_s{SEED}_level{LEVEL}.pkl"), os.path.join(tmp, f"brain_s{SEED}.pkl"))
live = LiveBrain(seed=SEED, home=tmp, emit=lambda e: None)
live.sight.stop = True
b, ear = live.brain, live.brain.kinds_ear
ear.learning = b.kind_learn = False
b.type_voice = False
b.give_word_forms(4096)
b.word_forms.tau = TAU


class Held:
    code, seen, took, stop = None, None, [], False

    def __call__(self, window):
        pass


held = Held()
b.sight_later = held
ids = json.load(open(os.path.expanduser("~/datasets/coco_thumbs/train2017_ids.json")))
row_of = {i: r for r, i in enumerate(ids)}
thumbs = np.load(os.path.expanduser("~/datasets/coco_thumbs/train2017_64.npy"), mmap_mode="r")
done = np.load(f"out/cache/eye_codes_s{SEED}.done.npy")
eye = np.memmap(f"out/cache/eye_codes_s{SEED}.f16", np.float16, "r", shape=(len(done), 4096))
grams = np.memmap(os.path.join(D, "cochlea_64.f16"), np.float16, "r").reshape(-1, 64)
le = LiveEar()
QUIET = np.zeros(64, np.float32)
rng = np.random.default_rng(SEED)

cuts = [json.loads(l) for l, _ in zip(open(os.path.join(D, "words", "index.jsonl")), range(16531))]
cuts = [c for c in cuts if c["role"] == "train" and row_of.get(c["image"]) is not None and done[row_of[c["image"]]]]
cuts = [cuts[i] for i in rng.permutation(len(cuts))[:WORDS]]
strangers = {c["speaker"] for c in map(json.loads, open(os.path.join(D, "words", "index.jsonl"))) if c["role"] == "stranger"}
caps = []
if CAPTIONS:
    ok = []  # two passes, so as not to hold every caption's text (the smoke took 1.8 GB)
    for j, l in enumerate(open(os.path.join(D, "cochlea.jsonl"))):
        u = json.loads(l)
        if u["split"] == "train" and u["speaker"] not in strangers and 50 <= u["rows"] <= 800:
            r = row_of.get(u["image"])
            if r is not None and done[r]:
                ok.append(j)
    want = {ok[i]: k for k, i in enumerate(rng.permutation(len(ok))[:CAPTIONS])}
    caps = [None] * len(want)
    for j, l in enumerate(open(os.path.join(D, "cochlea.jsonl"))):
        if j in want:
            u = json.loads(l)
            caps[want[j]] = {k: u[k] for k in ("start", "rows", "text", "image")}
say(f"tau {TAU}: {len(cuts)} cut words, then {len(caps)} captions; fresh forms on the level-{LEVEL} brain")


def rows_of(u):
    if "word" in u:
        import wave
        with wave.open(os.path.join(D, "words", u["word"], u["uttid"] + ".wav")) as f:
            return np.asarray(le.hear(np.frombuffer(f.readframes(f.getnframes()), "<i2").astype(np.float32) / 32768), np.float32)
    return np.asarray(grams[u["start"]: u["start"] + u["rows"]], np.float32)


def hear(u):
    """As the childhood: the photograph in view, the letters spread over the sound, a new line, half a second of quiet."""
    G, text = rows_of(u), (u["word"] if "word" in u else u["text"]).lower().encode()
    r = row_of[u["image"]]
    held.code = np.asarray(eye[r], np.float32)
    big = np.kron(np.asarray(thumbs[r], np.float32) / 255, np.ones((2, 2, 1), np.float32))
    at = {int(k * len(G) / max(1, len(text))): k for k in range(len(text))}
    for j, row in enumerate(G):
        e = b.step(big if j == 0 else None, row)
        if j in at:
            b.type(text[at[j]], e)
    b.type(10)
    for _ in range(SILENCE):
        b.step(None, QUIET)


def keep(stage):
    d = os.path.join(OUT, stage)
    os.makedirs(d, exist_ok=True)
    for f in ("childhood.npz", f"hearing_s{SEED}.pkl"):
        if os.path.exists(os.path.join(tmp, f)):
            shutil.copy(os.path.join(tmp, f), d)
    b.cortex, b.hearing, log, b.sight_later = None, None, b.log, None
    b.log = []
    try:
        pickle.dump(b, open(os.path.join(d, f"brain_s{SEED}.pkl"), "wb"))
    finally:
        b.cortex, b.hearing, b.log, b.sight_later = live.cortex, live.hearing, log, held
    say(f"kept {stage}: {len(b.word_forms.forms)} forms")


for n, u in enumerate(cuts, 1):
    hear(u)
    if n % 1000 == 0:
        say(f"{n} cut words")
keep("words")
for n, u in enumerate(caps, 1):
    hear(u)
    if n % 250 == 0:
        say(f"{n} captions")
if caps:
    keep("captions")
os.remove(os.path.join(tmp, f"brain_s{SEED}.pkl"))
say("BENCH DONE")
