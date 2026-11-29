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
# (2026-11-29 03:30) SCENE=1: the naming as it would be at the page. Not a photograph filling the eye, but a picture of the
# thing HELD UP in a camera's view (a quarter of the frame, trembling a little as a hand does) in front of a person who
# moves and talks (frames of filmed speakers); the brain's own eye decides where to look, by its race and its hold, at
# the page's rate; the cortex answers for the window the eye is on; the mouth has its drive, as on the page.
SCENE = os.environ.get("SCENE", "0") != "0"
# (2026-11-29 07:15) FAST=1: the brain's fast link beside the slow one (organic/stream.py `fast_link`). SOAK=n: before any
# naming the brain LIVES n more captions of its childhood's reader with their photographs (links learning), as a
# brain on the page will have lived before a thing is named to it: a grafted layer's links are then no longer empty.
FAST, SOAK = os.environ.get("FAST", "0") != "0", int(os.environ.get("SOAK", 0))
# (2026-11-29 07:26) AFTER=n: between the namings and the exam the brain lives n more captions with their photographs
# (other sounds, other sights): is what was named still there, or written over?
AFTER = int(os.environ.get("AFTER", 0))
# (2026-11-29 16:34) SLEEP=n: between the namings and the later life the brain sleeps once, its fast link handed to the
# slow one with n replays (organic/stream.py `consolidate`); 0: no sleep
SLEEP = int(os.environ.get("SLEEP", 0))
SLEEP_AFTER = os.environ.get("SLEEP_AFTER", "0") != "0"
# (2026-11-29 17:35) TAG=all|surprise|surprise_freq: what is tagged for replay; BUDGET=1: every sleep replays as much in all as
# the first did (a sleep of fixed length), shared by what is tagged
TAG, BUDGET = os.environ.get("TAG", "all"), os.environ.get("BUDGET", "0") != "0"
sleep_mass = []
# (2026-11-29 18:04) SLEEP_WHEN=between (as before) | end: one sleep only, after the later life; BUDGET_MASS=x: every sleep
# replays x in all (a sleep of fixed length), shared by the tags
SLEEP_WHEN, BUDGET_MASS = os.environ.get("SLEEP_WHEN", "between"), os.environ.get("BUDGET_MASS")
# (2026-11-29 18:22) REST_EVERY=k: in the later life a rest after every k captions, each replaying as a sleep does (with
# BUDGET_MASS if given); READ=1: how well the brain reads its own childhood's captions (150 it lived, none of the soak's
# or the later life's: the rank of the caption's own photograph among the 8,927, 0 the first, 0.5 chance), before the
# namings and at the end: what replay costs the rest of what it knows
REST_EVERY, READ = int(os.environ.get("REST_EVERY", 0)), os.environ.get("READ", "0") != "0"


def read_score():
    ranks, top50 = [], []
    for c in range(8000, 8150):
        r = hear_rows(np.asarray(grams[life_u[c]["start"]: life_u[c]["start"] + life_u[c]["rows"]], np.float32))
        if r is None:
            continue
        s_ = C @ unit(r)
        k = int((s_ > s_[c]).sum())
        ranks.append(k / len(C))
        top50.append(k < 50)
    return float(np.mean(ranks)), float(np.mean(top50))


reads = []  # (2026-11-29 16:48) and a second sleep after the later life (it replays that life too)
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
if getattr(ear, "singles", None) is not None:
    ear.singles_learn = True
b.recall_each = EACH
b.fast_link = FAST
b.tag_mode = TAG
say(f"the brain of {HOME}; the ear's units: {ear.n_units()} ({'with' if GRAFT else 'without'} a layer for single stretches); recall by each unit's own link: {'yes' if EACH else 'no'}; a fast link: {'yes' if FAST else 'no'}; {K} namings a word")


def rows_of(path):
    with wave.open(path, "rb") as f:
        x = np.frombuffer(f.readframes(f.getnframes()), "<i2").astype(np.float32) / 32768
    return LiveEar().hear(np.concatenate([np.zeros(1600, np.float32), x, np.zeros(4800, np.float32)]))


if SCENE:
    import json as _json, re, subprocess
    row_of = {i: r for r, i in enumerate(_json.load(open(os.path.expanduser("~/datasets/coco_thumbs/train2017_ids.json"))))}
    thumbs = np.load(os.path.expanduser("~/datasets/coco_thumbs/train2017_64.npy"), mmap_mode="r")
    VD = os.path.expanduser("~/datasets/commons_video")
    vids = [v for v in map(_json.loads, open(os.path.join(VD, "videos.jsonl"))) if re.search(r"interview|speaks|Weekly Address|statement", v["title"]) and v["duration"] > 40 and os.path.exists(os.path.join(VD, "raw", v.get("raw", "")))]
    scenes = []
    for v in [vids[i] for i in np.random.default_rng(3).permutation(len(vids))[:12]]:
        f = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-ss", "20", "-t", "4", "-i", os.path.join(VD, "raw", v["raw"]), "-vf", "fps=20,crop=min(iw\\,ih):min(iw\\,ih),scale=128:128:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1"], capture_output=True, timeout=300).stdout
        if len(f) >= 60 * 128 * 128 * 3:
            scenes.append(np.frombuffer(f, np.uint8).reshape(-1, 128, 128, 3)[:80].astype(np.float32) / 255)
    b.sight_later, b.hold, b.eye.rate = None, True, 1.6
    if getattr(b, "voice_drive", None) is None:
        b.voice_drive = dict(D=0.0, A=0.0, until=-1.0)
    on_thing = []
    say(f"{len(scenes)} scenes of a person talking, for a picture to be held up in")


def name_in_scene(path, c):
    """A naming at the page: the picture of the thing held up in a scene, the word said alone; the brain lives it."""
    scene, thumb = scenes[int(pick.integers(len(scenes)))], np.asarray(thumbs[row_of[life_u[c]["image"]]]).astype(np.float32) / 255
    r0, c0 = [(6, 6), (6, 58), (58, 6), (58, 58)][int(pick.integers(4))]
    rows = [np.zeros(64, np.float32)] * 100 + list(rows_of(path)) + [np.zeros(64, np.float32)] * 80
    ear.mu, ear.var, ear.top = state[0].copy(), state[1].copy(), state[2]
    b.kind_trace[:] = 0
    b.kind_learn = True
    for step, row in enumerate(rows):
        frame = None
        if step % 5 == 0:
            frame = scene[(step // 5) % len(scene)].copy()
            dr, dc = pick.integers(-2, 3, 2)
            frame[r0 + dr: r0 + dr + 64, c0 + dc: c0 + dc + 64] = thumb
        b.step(frame, row)
        if b.frame is not None and len(b.places):
            r, c_ = (b.pos if (b.pursuit_tau and b.pos is not None) else b.places[b.where][:2])
            on_thing.append(max(0.0, min(r + 64, r0 + 64) - max(r, r0)) * max(0.0, min(c_ + 64, c0 + 64) - max(c_, c0)) / 4096 > 0.5)
    b.kind_learn = False


def hear(path, sight=None):
    """A clip heard. With `sight`: the eye holds that photograph and Hebb's rule runs (a naming); without: nothing is
    learned and what the clip calls up is given back."""
    return hear_rows(rows_of(path), sight)


def hear_rows(rows, sight=None):
    ear.mu, ear.var, ear.top = state[0].copy(), state[1].copy(), state[2]
    b.kind_trace[:] = 0
    b.kind_learn = sight is not None
    if sight is not None:
        b.sight.x = sight
    total, events = np.zeros_like(b.kind_trace), []
    for row in rows:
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


if SOAK:
    for c in range(4000, 4000 + SOAK):
        hear_rows(np.asarray(grams[life_u[c]["start"]: life_u[c]["start"] + life_u[c]["rows"]], np.float32), sight=codes[c])
    say(f"lived {SOAK} more captions with their photographs before anything is named")
files = {w: {} for w in WORDS}
for w in WORDS:
    for f in sorted(glob.glob(os.path.join(WORDS_DIR, w, "*.wav"))):
        files[w].setdefault(os.path.basename(f).split("_")[0], []).append(f)
pick = np.random.default_rng(int(os.environ.get("PICK", 7)))  # (2026-11-29 16:48) the teachers and photographs drawn; 7 as always
share = lambda v: f"{np.mean([x for x in v if x is not None]):.2f} (n={len(v)}" + (f", {sum(x is None for x in v)} called up nothing)" if any(x is None for x in v) else ")")  # noqa: E731
before, after, others, chance = [], [], [], np.mean([1 - (1 - has(w).mean()) ** 5 for w in WORDS])
for t in range(TEACHERS):
    snap = (b.kind_link.copy(), b.kind_time.copy(), b.sight_sum.copy(), b.sight_time, copy.deepcopy(ear.singles) if getattr(ear, "singles", None) is not None else None,
            None if getattr(b, "kind_fast", None) is None else (b.kind_fast.copy(), b.fast_held.copy()))
    plan = {}
    if READ and t == 0:
        reads.append(("before the namings", read_score()))
    for w in WORDS:
        able = sorted(sp for sp, fs in files[w].items() if len(fs) >= K + 2)
        sp = able[int(pick.integers(len(able)))]
        strangers = [fs[0] for s2, fs in sorted(files[w].items()) if s2 != sp]
        plan[w] = (files[w][sp][:K], files[w][sp][K: K + 3], [strangers[i] for i in pick.permutation(len(strangers))[:15]])
    before += [first_five(f, w) for w, (_, own, _) in plan.items() for f in own]
    order = [(w, f) for w, (teach, _, _) in plan.items() for f in teach]
    if getattr(b, "fast_tag", None) is not None:
        b.fast_tag[:] = 0  # the brain has slept before the namings: only what comes now is tagged
    if getattr(b, "fast_used", None) is not None:
        b.fast_used[:] = 0
    for i in pick.permutation(len(order)):  # the namings, the words in turn as they come
        w, f = order[i]
        c = int(pick.choice(np.nonzero(has(w))[0]))
        name_in_scene(f, c) if SCENE else hear(f, sight=codes[c])
    if SLEEP and SLEEP_WHEN == "between":
        n_sl = b.consolidate(SLEEP, budget=float(BUDGET_MASS) if BUDGET_MASS else None)
        sleep_mass.append(b.last_sleep[2])
        say(f"   sleep 1: {b.last_sleep[0]} units replayed, tags {b.last_sleep[1]:.1f}, replay mass {b.last_sleep[2]:.1f}")
    for j, c in enumerate(range(6000, 6000 + AFTER)):
        hear_rows(np.asarray(grams[life_u[c]["start"]: life_u[c]["start"] + life_u[c]["rows"]], np.float32), sight=codes[c])
        if SLEEP and REST_EVERY and (j + 1) % REST_EVERY == 0:
            b.consolidate(SLEEP, budget=float(BUDGET_MASS) if BUDGET_MASS else None)
    if SLEEP and SLEEP_WHEN == "end":
        b.consolidate(SLEEP, budget=float(BUDGET_MASS) if BUDGET_MASS else None)
        say(f"   the one sleep, after: {b.last_sleep[0]} units replayed, tags {b.last_sleep[1]:.1f}, replay mass {b.last_sleep[2]:.1f}")
    if SLEEP and SLEEP_AFTER:
        b.consolidate(SLEEP, budget=sleep_mass[-1] if BUDGET else None)
        say(f"   sleep 2: {b.last_sleep[0]} units replayed, tags {b.last_sleep[1]:.1f}, replay mass {b.last_sleep[2]:.1f}")
    after += [first_five(f, w) for w, (_, own, _) in plan.items() for f in own]
    if READ and t == 0:
        reads.append(("after the namings and the later life", read_score()))
        for name, (rk, t50) in reads:
            say(f"   READING its own childhood's captions, {name}: the photograph's rank {rk:.3f} (chance 0.5); among the first 50: {t50:.2f}")
    others += [first_five(f, w) for w, (_, _, st) in plan.items() for f in st]
    b.kind_link, b.kind_time, b.sight_sum, b.sight_time = snap[0], snap[1], snap[2], snap[3]
    if snap[4] is not None:
        ear.singles = snap[4]
    if getattr(b, "fast_tag", None) is not None:
        b.fast_tag[:] = 0
    if getattr(b, "fast_used", None) is not None:
        b.fast_used[:] = 0
    if snap[5] is not None:
        b.kind_fast, b.fast_held = snap[5]
    elif getattr(b, "kind_fast", None) is not None:
        b.kind_fast[:], b.fast_held[:] = 0, 0
    say(f"   teacher {t + 1}: before {share(before[-len(WORDS) * 2:])} ...")
if SCENE:
    say(f"while a thing was being named, the eye's window was mostly on the picture held up for {np.mean(on_thing):.2f} of the time (the picture is a quarter of the frame)")
say(f"THE TEACHER'S OWN WORD, never heard, first five childhood photographs hold the thing (chance {chance:.2f}): before any naming {share(before)}; after {K} namings a word{f" and {AFTER} more captions lived" if AFTER else ""} {share(after)}; strangers saying it after those namings {share(others)}")
