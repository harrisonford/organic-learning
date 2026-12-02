"""The page's exam: strangers' words as the page hears them, and whether the picture it recalls holds the word's thing
(2026-12-01 18:30; docs/ROADMAP.md near 3; Kris: "hay que seguir mejorando para que los resultados de train y validar en
kid a live sean más parecidos los comportamientos").

The hosted brain (a copy; it does not learn here) hears, through the page's own ear (organic/live.py LiveEar), WORDS
strangers' single words (never heard in raising) in two ways:
- clean: as the exams give them (the recording, a faint room);
- as the page hears them: through a room (a synthetic impulse response, reverberation time RT60), a laptop's microphone
  (band 150 Hz to 7 kHz, a little clipping), with the room's noise (pink, faint) and, one word in three, a fan at 10 dB.
After each word and half a second of the room, two readings:
- typed: the word form it would type (the forms on what is in mind, nothing in view), right or not (chance 1/forms);
- recall: what the page would search for a recall (the brain's `recall()`), against the photographs of its childhood
  (HOME/childhood.npz, as the page does), its six nearest; the share of them whose moment held the word (the caption
  said it, or it was the word said alone), against the share of all childhood moments that held it (chance), and
  whether the page would show it at all (it stands out by two spreads: organic/live.py `_settles`).
The childhood's order comes from `DUMP_INDEX` (experiments/live_childhood.py); its codes are read in parts.
It extends experiments/page_exam.py (2026-11-28: the page's questions, typed and said, scored on the five first
recalls), which rebuilds only the one-reader and household childhoods and hears no room.

    LIFE_INDEX=out/live_raised_many/life_index.jsonl python experiments/page_like_exam.py
"""
import json, os, shutil, sys, wave
import numpy as np
sys.path.insert(0, os.getcwd())
from organic.live import LiveBrain, LiveEar  # noqa: E402

E = os.environ.get
BRAIN = E("BRAIN", "out/live_raised_many/brain_s0_level40000.pkl")
CHILD = E("CHILDHOOD", "out/live_raised_many/childhood.npz")
LIFE = E("LIFE_INDEX", "out/live_raised_many/life_index.jsonl")
WORDS, RT60, SEED = int(E("WORDS", 120)), float(E("RT60", 0.5)), int(E("SEED", 0))
r = np.random.default_rng(SEED)
SR = 16000

# the childhood's codes, unpacked once to a plain array on disk and read in parts (1 GB as float32 in memory otherwise)
cache = "out/cache/childhood_many_codes.f16.npy"
if not os.path.exists(cache):
    np.save(cache, np.load(CHILD)["codes"])
codes = np.load(cache, mmap_mode="r")
life = [json.loads(l) for l in open(LIFE)]
assert len(life) >= len(codes), (len(life), len(codes))
life = life[: len(codes)]
mean = np.zeros(codes.shape[1], np.float64)
for a in range(0, len(codes), 8192):
    mean += np.asarray(codes[a: a + 8192], np.float64).sum(0)
mean = (mean / len(codes)).astype(np.float32)
norms = np.zeros(len(codes), np.float32)
for a in range(0, len(codes), 8192):
    c = np.asarray(codes[a: a + 8192], np.float32) - mean
    norms[a: a + len(c)] = np.linalg.norm(c, axis=1) + 1e-8


def holds(m, w):
    if m.get("word"):
        return m["word"] == w
    return w in (m.get("text") or "").lower().replace(".", " ").replace(",", " ").split()


def nearest(q, k=6):
    q = q / (np.linalg.norm(q) + 1e-8)
    like = np.empty(len(codes), np.float32)
    for a in range(0, len(codes), 8192):
        like[a: a + 8192] = ((np.asarray(codes[a: a + 8192], np.float32) - mean) @ q) / norms[a: a + 8192]
    top = np.argsort(-like)[:k]
    return top, float((like[top[0]] - like.mean()) / (like.std() + 1e-8))


tmp = f"out/tmp/page_like_exam_{os.getpid()}"
os.makedirs(tmp)
shutil.copy(BRAIN, os.path.join(tmp, "brain_s0.pkl"))
shutil.copy(os.path.join(os.path.dirname(BRAIN), "hearing_s0.pkl"), tmp)
live = LiveBrain(seed=0, home=tmp, emit=lambda e: None)
live.sight.stop = True
b = live.brain
b.kinds_ear.learning = b.kind_learn = False
b.type_voice = True
b.voice_drive = None
for k, v in (("bg_k", E("BG_K", "2.5")),):
    setattr(b, k, float(v) if v else None)
fk = float(E("FLOOR_K", "2.5")) if E("FLOOR_K", "2.5") else None
for name in ("singles", "pairs", "triples"):
    layer = getattr(b.kinds_ear, name, None)
    if layer is not None and hasattr(layer, "one"):
        layer.floor_k = fk
le = LiveEar()
# (20:16) ROOM_ADAPT: the ear's adaptation to the room (organic/room.py) on the page's hearing only (its own ear front, as
# the page is one room): "learn" (the room learned from what is heard), or a number (the room's RT60 given: the upper
# bound of what the inhibition can do); unset: none
le_page, room = LiveEar(), None
if E("ROOM_ADAPT"):
    from organic.room import RoomAdapt
    room = RoomAdapt() if E("ROOM_ADAPT") == "learn" else RoomAdapt(start_rate=float(np.log(1e6)) / float(E("ROOM_ADAPT")), learn=False)


def coloured(n, power):
    f = np.fft.rfftfreq(n, 1 / SR)
    spec = (r.standard_normal(len(f)) + 1j * r.standard_normal(len(f))) / np.maximum(f, 20) ** (power / 2)
    x = np.fft.irfft(spec, n)
    return (x / (np.abs(x).max() + 1e-9)).astype(np.float32)


def room_ir():
    """A small room: the direct sound, a few early reflections, and a tail of noise decaying by 60 dB in RT60."""
    n = int(RT60 * SR)
    t = np.arange(n) / SR
    ir = r.standard_normal(n).astype(np.float32) * np.exp(-6.9 * t / RT60).astype(np.float32) * 0.25
    ir[0] = 1.0
    for d in r.uniform(0.003, 0.02, 4):
        ir[int(d * SR)] += r.uniform(0.3, 0.6) * r.choice([-1, 1])
    return ir / np.sqrt(np.sum(ir ** 2))


def laptop(x):
    """A laptop's microphone: the band 150 Hz to 7 kHz, and a little clipping."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < 150) | (f > 7000)] = 0
    y = np.fft.irfft(X, len(x)).astype(np.float32)
    return np.tanh(2.0 * y) / 2.0


def wav(path):
    with wave.open(path) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return x / (np.abs(x).max() + 1e-6)


def hear(x, page=False):
    rows = le_page.hear(x) if page else le.hear(x)
    if page and room is not None:
        rows = room(rows)
    for row in rows:
        b.step(None, np.asarray(row, np.float32))


fan = 0.06 * coloured(30 * SR, 2)
forms = set(b.word_forms.forms)
idx = [json.loads(l) for l in open(os.path.expanduser("~/datasets/spokencoco/words/index.jsonl"))]
path = lambda w: os.path.expanduser(f"~/datasets/spokencoco/words/{w['word']}/{w['uttid']}.wav")  # noqa: E731
ROLE = E("ROLE", "stranger")  # (19:41) "train": the raising voices' words (heard in childhood or not), to tell voices from binding
pool = [w for w in idx if w["role"] == ROLE and w["word"] in forms and os.path.exists(path(w))]
ws = [pool[i] for i in r.choice(len(pool), min(WORDS, len(pool)), replace=False)]

# (21:18) EXPOSE minutes: before the exam, the brain (learning as in its childhood: its ear's units and the forms) hears
# the raising voices' single words again, each with its letters arriving as it is said (experiments/live_childhood.py
# `hear`), through rooms (RT60 0.3-0.8 s) if EXPOSE_ROOM=1, dry if 0 (the control: as much more childhood, no room).
# Hearing improves with experience of a room (Brandewie & Zahorik 2010); a child hears its words in rooms.
EXPOSE, EXPOSE_ROOM = float(E("EXPOSE", 0)), E("EXPOSE_ROOM", "1") == "1"
if EXPOSE:
    import time as _time
    t_start, heard, n_words = _time.time(), 0.0, 0
    raise_pool = [w for w in idx if w["role"] == "train" and w["word"] in forms and os.path.exists(path(w))]
    le_x = LiveEar()
    b.kinds_ear.learning = b.kind_learn = True
    while heard < EXPOSE * 60:
        w = raise_pool[int(r.integers(len(raise_pool)))]
        x = 0.3 * wav(path(w))
        if EXPOSE_ROOM:
            keep, RT60 = RT60, float(r.uniform(0.3, 0.8))
            y = np.convolve(x, room_ir())[: len(x) + int(0.3 * SR)].astype(np.float32)
            RT60 = keep
            y = y * (np.abs(x).max() / (np.abs(y).max() + 1e-9))
        else:
            y = np.concatenate([x, np.zeros(int(0.3 * SR), np.float32)])
        rows = le_x.hear(np.concatenate([y + 0.01 * coloured(len(y), 1), 0.01 * coloured(SR // 2, 1)]))
        text = w["word"].lower().encode()
        n_sound = len(rows) - 50
        at = {int(k * n_sound / max(1, len(text))): k for k in range(len(text))}
        for j, row in enumerate(rows):
            e = b.step(None, np.asarray(row, np.float32))
            if j in at:
                b.type(text[at[j]], e)
            if j == n_sound:
                b.type(10, e)
        heard += len(rows) / 100
        n_words += 1
    b.kinds_ear.learning = b.kind_learn = False
    print(f"exposed {EXPOSE} min ({n_words} words, {'in rooms' if EXPOSE_ROOM else 'dry'}) in {_time.time() - t_start:.0f} s", flush=True)
base = {w: np.mean([holds(m, w) for m in life]) for w in {x["word"] for x in ws}}
rows = []
for k, w in enumerate(ws):
    x = 0.3 * wav(path(w))
    for how in ("clean", "page"):
        if how == "page":
            # (19:43) ROOM, FAN, MIC (each 1 by default): which part of the page's hearing costs what
            y = np.convolve(x, room_ir())[: len(x) + int(0.3 * SR)].astype(np.float32) if E("ROOM", "1") == "1" else np.concatenate([x, np.zeros(int(0.3 * SR), np.float32)])
            y = y * (np.abs(x).max() / (np.abs(y).max() + 1e-9))
            if k % 3 == 0 and E("FAN", "1") == "1":
                a = int(r.integers(0, len(fan) - len(y)))
                y = y + fan[a: a + len(y)] * (np.sqrt(np.mean(y ** 2)) / (np.sqrt(np.mean(fan[a: a + len(y)] ** 2)) + 1e-9)) * 10 ** (-10 / 20)
            y = y + 0.01 * coloured(len(y), 1)
            y = laptop(y) if E("MIC", "1") == "1" else y
        else:
            y = x
        if getattr(b, "mind_trace", None) is not None:
            b.mind_trace[:] = 0
        hear(0.01 * coloured(SR // 2, 1), how == "page")
        hear(np.concatenate([y, 0.01 * coloured(SR // 2, 1)]), how == "page")
        mt = getattr(b, "mind_trace", None)
        q = None if mt is None else np.where(mt > 0.02, mt, 0).astype(np.float32)
        typed = b.word_forms.choose(sound_trace=q, sight=None)[0]
        rc = b.recall()
        match, stand = None, None
        if rc is not None:
            top, stand = nearest(np.asarray(rc, np.float32))
            match = float(np.mean([holds(life[i], w["word"]) for i in top]))
        rows.append({"how": how, "word": w["word"], "typed": typed, "right": typed == w["word"], "match": match, "chance": base[w["word"]], "stand": stand})
    if (k + 1) % 20 == 0:
        print(f"{k + 1} words", flush=True)

out = {"brain": BRAIN, "words": len(ws), "rt60": RT60, "forms": len(forms), "role": ROLE, "room": E("ROOM", "1"), "fan": E("FAN", "1"), "mic": E("MIC", "1"), "room_adapt": E("ROOM_ADAPT"), "expose": EXPOSE, "expose_room": EXPOSE_ROOM, "room_learned_rt60": room.rt60() if room is not None else None}
for how in ("clean", "page"):
    R = [x for x in rows if x["how"] == how]
    M = [x for x in R if x["match"] is not None]
    out[how] = {"typed": round(float(np.mean([x["right"] for x in R])), 3),
                "recall_found": round(len(M) / len(R), 3),
                "recall_match": round(float(np.mean([x["match"] for x in M])), 3) if M else None,
                "recall_chance": round(float(np.mean([x["chance"] for x in M])), 3) if M else None,
                "shown_share": round(float(np.mean([x["stand"] >= 2.0 for x in M])), 3) if M else None}
print(json.dumps(out), flush=True)
open("out/bench/page_like_exam.jsonl", "a").write(json.dumps(out) + "\n")
open(f"out/bench/page_like_exam_rows_{os.getpid()}.jsonl", "w").write("\n".join(json.dumps(x) for x in rows))
shutil.rmtree(tmp, ignore_errors=True)
