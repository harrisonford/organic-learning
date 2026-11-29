"""Can the page's brain be taught a word by one person naming a thing a few times? (2026-11-29 02:30; docs/VISION.md
00:38, 02:30; rule 12.)

On the bench (experiments/word_lab.py) one person naming a thing three times was understood in their own voice
afterwards. Here the same is asked of the brain the page hosts, through its own code (organic/stream.py: its ear,
its traces, Hebb's rule between what sounds and what the eye holds, its recall), as it would happen on the page: a
photograph of the thing fills the eye, a person says the word alone, K times in all, each time with another
photograph of the thing; then the same person says the word again (a clip never heard) and what it calls up is
read the page exam's way (of the five childhood photographs first called up, does one hold the thing?). Six words,
one teacher at a time, TEACHERS teachers in turn (the brain put back as it was between them); strangers beside.

    GRAFT=1   the ear is first given a layer for single stretches (organic/grown.py), shaped by SHAPE captions of
              its childhood's reader heard again, nothing else learning; its links to sight begin empty
    EACH=1    recall reads each sounding unit's own link over its own time (stream.py `recall_each`)

The single words are Speech Commands', for measuring only; nothing is kept of the brain that was taught.

    GRAFT=1 EACH=1 python experiments/teach_exam.py
"""
import copy, glob, json, os, pickle, shutil, sys, time, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from organic.grown import GrownLayer  # noqa: E402
from organic.hear_stream import unit  # noqa: E402
from organic.live import LiveBrain, LiveEar  # noqa: E402

DIR, WORDS_DIR = os.path.expanduser("~/datasets/spokencoco"), os.path.expanduser("~/datasets/speech_commands/v2")
HOME, K, TEACHERS, SHAPE = os.environ.get("HOME_DIR", "out/live_raised"), int(os.environ.get("K", 3)), int(os.environ.get("TEACHERS", 5)), int(os.environ.get("SHAPE", 1500))
GRAFT, EACH = os.environ.get("GRAFT", "0") != "0", os.environ.get("EACH", "0") != "0"
WORDS = "dog,cat,bird,bed,tree,house".split(",")
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731

rng = np.random.default_rng(0)  # the childhood's photographs in its own order, as experiments/live_childhood.py chose them
utts = [u for u in map(json.loads, open(os.path.join(DIR, "cochlea.jsonl"))) if u["split"] == "train" and u["rows"] >= 50]
count, words_of = {}, {}
for u in utts:
    count[u["speaker"]] = count.get(u["speaker"], 0) + 1
    words_of.setdefault(u["image"], set()).update(u["text"].lower().split())
who = sorted(count, key=count.get, reverse=True)[1]
by_image = {}
for u in utts:
    if u["speaker"] == who:
        by_image.setdefault(u["image"], []).append(u)
images = sorted(by_image)
images = [images[i] for i in rng.permutation(len(images))]
_test = [by_image[i][int(rng.integers(len(by_image[i])))] for i in images[:1000]]
life_u = [by_image[i][int(rng.integers(len(by_image[i])))] for i in images[1000:]]
grams = np.memmap(os.path.join(DIR, "cochlea_64.f16"), np.float16, "r").reshape(-1, 64)

tmp = f"out/tmp/teach_{os.getpid()}"
os.makedirs(tmp)
for f in ("brain_s0.pkl", "childhood.npz", "hearing_s0.pkl"):
    shutil.copy(os.path.join(HOME, f), tmp)
try:
    live = LiveBrain(seed=0, home=tmp, emit=lambda e: None)
    codes = np.load(os.path.join(tmp, "childhood.npz"))["codes"].astype(np.float32)
finally:
    shutil.rmtree(tmp)
live.sight.stop = True
b, ear, C = live.brain, live.brain.kinds_ear, live.childhood[0]
has = lambda w: np.array([bool({w, w + "s"} & words_of[u["image"]]) for u in life_u[: len(C)]])  # noqa: E731
ear.pause()
ear.learning = False
state = (ear.mu.copy(), ear.var.copy(), ear.top)
if b.frame is None:
    b.frame = np.zeros((64, 64, 3), np.float32)
if GRAFT:
    kept = f"out/bench/singles_shaped_top2_n{SHAPE}.pkl"
    if os.path.exists(kept):
        singles = pickle.load(open(kept, "rb"))
    else:
        singles = GrownLayer(1024, 2 * ear.n_kinds * ear.bands, 2)
        ear.add_singles(singles)
        ear.singles_learn = True
        for u in life_u[:SHAPE]:
            for row in np.asarray(grams[u["start"]: u["start"] + u["rows"]], np.float32):
                ear.step(row, quiet=False)
            ear.pause()
        pickle.dump(singles, open(kept, "wb"))
        say(f"a layer for single stretches shaped by {SHAPE} captions heard again: {singles.state()}")
    ear.add_singles(singles)
    ear.singles_learn = True  # as on the page, where nothing stops learning
    b.grow_kinds()
b.recall_each = EACH
say(f"the brain of {HOME}; the ear's units: {ear.n_units()} ({'with' if GRAFT else 'without'} a layer for single stretches); recall by each unit's own link: {'yes' if EACH else 'no'}; {K} namings a word")


def rows_of(path):
    with wave.open(path, "rb") as f:
        x = np.frombuffer(f.readframes(f.getnframes()), "<i2").astype(np.float32) / 32768
    return LiveEar().hear(np.concatenate([np.zeros(1600, np.float32), x, np.zeros(4800, np.float32)]))


def hear(path, sight=None):
    """A clip heard. With `sight`: the eye holds that photograph and Hebb's rule runs (a naming); without: nothing is
    learned and what the clip calls up is given back."""
    ear.mu, ear.var, ear.top = state[0].copy(), state[1].copy(), state[2]
    b.kind_trace[:] = 0
    b.kind_learn = sight is not None
    if sight is not None:
        b.sight.x = sight
    total, events = np.zeros_like(b.kind_trace), []
    for row in rows_of(path):
        b._hear_kinds(row, True, events)
        total += b.kind_trace
    for what, k, *w in ear.pause():
        b.kind_trace[ear.index(what, k)] += w[0] if w else 1.0
    for _ in range(50):  # half a second after the word, the photograph still in view
        b._hear_kinds(None, False, events)
        total += b.kind_trace
    return b.recall(total) if (sight is None and total.any()) else None


def first_five(path, w):
    r = hear(path)
    return None if r is None else bool(has(w)[np.argsort(-(C @ unit(r)))[:5]].any())


files = {w: {} for w in WORDS}
for w in WORDS:
    for f in sorted(glob.glob(os.path.join(WORDS_DIR, w, "*.wav"))):
        files[w].setdefault(os.path.basename(f).split("_")[0], []).append(f)
pick = np.random.default_rng(7)
share = lambda v: f"{np.mean([x for x in v if x is not None]):.2f} (n={len(v)}" + (f", {sum(x is None for x in v)} called up nothing)" if any(x is None for x in v) else ")")  # noqa: E731
before, after, others, chance = [], [], [], np.mean([1 - (1 - has(w).mean()) ** 5 for w in WORDS])
for t in range(TEACHERS):
    snap = (b.kind_link.copy(), b.kind_time.copy(), b.sight_sum.copy(), b.sight_time, copy.deepcopy(ear.singles) if GRAFT else None)
    plan = {}
    for w in WORDS:
        able = sorted(sp for sp, fs in files[w].items() if len(fs) >= K + 2)
        sp = able[int(pick.integers(len(able)))]
        strangers = [fs[0] for s2, fs in sorted(files[w].items()) if s2 != sp]
        plan[w] = (files[w][sp][:K], files[w][sp][K: K + 3], [strangers[i] for i in pick.permutation(len(strangers))[:15]])
    before += [first_five(f, w) for w, (_, own, _) in plan.items() for f in own]
    order = [(w, f) for w, (teach, _, _) in plan.items() for f in teach]
    for i in pick.permutation(len(order)):  # the namings, the words in turn as they come
        w, f = order[i]
        hear(f, sight=codes[int(pick.choice(np.nonzero(has(w))[0]))])
    after += [first_five(f, w) for w, (_, own, _) in plan.items() for f in own]
    others += [first_five(f, w) for w, (_, _, st) in plan.items() for f in st]
    b.kind_link, b.kind_time, b.sight_sum, b.sight_time = snap[0], snap[1], snap[2], snap[3]
    if GRAFT:
        ear.singles = snap[4]
    say(f"   teacher {t + 1}: before {share(before[-len(WORDS) * 2:])} ...")
say(f"THE TEACHER'S OWN WORD, never heard, first five childhood photographs hold the thing (chance {chance:.2f}): before any naming {share(before)}; after {K} namings a word {share(after)}; strangers saying it after those namings {share(others)}")
