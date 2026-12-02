"""Noise against words on the page's brain (2026-12-01 10:23; LIVE.md, Kris's first try: "cuando es solo noise hace
bailar sus fotos"; docs/RESEARCH_ATTENTION_CHANNELS.md candidates 2 and 5).

The hosted brain (a copy; it does not learn here) hears, through the page's own ear (organic/live.py LiveEar) at the
clock's pace, 60 s of each of four backgrounds made here, none of them speech-like by design except babble:
- room: faint pink noise;
- fan: louder brown noise with a slow wobble;
- keys: short clicks of filtered noise every 0.12-0.35 s over the faint room;
- babble: four streams of single words by many voices (the raising speakers', cut from their captions), overlapping;
and then WORDS strangers' single words, each followed by 3 s of the faint room. Counted: the ear's "kind" events per
minute (each one asks the page for a recall, at most twice a second), and, for the words, the share that bring at least
one kind. FLOOR_K sets the evidence floor of the ear's grown layers (organic/grown.py; none: as hosted).

    FLOOR_K=2 python experiments/page_noise_bench.py
"""
import json, os, random, shutil, sys, wave
import numpy as np
sys.path.insert(0, os.getcwd())
from organic.live import LiveBrain, LiveEar  # noqa: E402

E = os.environ.get
BRAIN = E("BRAIN", "out/live_raised_many/brain_s0_level40000.pkl")
FLOOR_K = float(E("FLOOR_K")) if E("FLOOR_K") else None
BG_K = float(E("BG_K")) if E("BG_K") else None  # (11:06) the front's adaptation to its background's statistics (organic/stream.py `bg_k`)
BG_Q = float(E("BG_Q")) if E("BG_Q") else None  # (2026-12-02 00:20) the background as a running low quantile (organic/stream.py `bg_q`)
WORDS, SEC = int(E("WORDS", 30)), float(E("SEC", 60))
r = np.random.default_rng(3)

tmp = f"out/tmp/noise_home_{os.getpid()}"
os.makedirs(tmp)
shutil.copy(BRAIN, os.path.join(tmp, "brain_s0.pkl"))
shutil.copy(os.path.join(os.path.dirname(BRAIN), "hearing_s0.pkl"), tmp)
live = LiveBrain(seed=0, home=tmp, emit=lambda e: None)
live.sight.stop = True
b = live.brain
b.kinds_ear.learning = b.kind_learn = False
for name in ("singles", "pairs", "triples"):
    layer = getattr(b.kinds_ear, name, None)
    if layer is not None and hasattr(layer, "one"):
        layer.floor_k = FLOOR_K
b.type_voice = True  # (11:11) its mind_trace is kept (what a turn would type is read from it); no turns: no drive
b.voice_drive = None
b.bg_k = BG_K
b.bg_q = BG_Q
le = LiveEar()
SR = 16000


def coloured(n, power):
    f = np.fft.rfftfreq(n, 1 / SR)
    spec = (r.standard_normal(len(f)) + 1j * r.standard_normal(len(f))) / np.maximum(f, 20) ** (power / 2)
    x = np.fft.irfft(spec, n)
    return (x / (np.abs(x).max() + 1e-9)).astype(np.float32)


def wav(path):
    with wave.open(path) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return x / (np.abs(x).max() + 1e-6)


n = int(SEC * SR)
room = 0.01 * coloured(n, 1)
fan = 0.06 * coloured(n, 2) * (1 + 0.2 * np.sin(2 * np.pi * 0.3 * np.arange(n) / SR)).astype(np.float32)
keys = room.copy()
t = 0
while t < n - 400:
    click = coloured(320, 0) * np.exp(-np.arange(320) / 40.0).astype(np.float32) * 0.25
    keys[t: t + 320] += click
    t += int(r.uniform(0.12, 0.35) * SR)
idx = [json.loads(l) for i, l in enumerate(open(os.path.expanduser("~/datasets/spokencoco/words/index.jsonl"))) if i < 16531]
train = [w for w in idx if w["role"] == "train"]
strangers = [w for w in idx if w["role"] == "stranger"]
path = lambda w: os.path.expanduser(f"~/datasets/spokencoco/words/{w['word']}/{w['uttid']}.wav")  # noqa: E731
babble = room.copy()
for stream in range(4):
    t = int(r.uniform(0, SR))
    while t < n:
        w = train[int(r.integers(len(train)))]
        if not os.path.exists(path(w)):
            continue
        x = 0.05 * wav(path(w))
        babble[t: t + len(x)] += x[: n - t]
        t += len(x) + int(r.uniform(0.0, 0.2) * SR)


def hear(x):
    """The audio through the page's ear, at the clock; the events the brain gives."""
    events = []
    for row in le.hear(x):
        events += [e[0] for e in b.step(None, np.asarray(row, np.float32))]
    return events


out = {"floor_k": FLOOR_K, "bg_k": BG_K, "bg_q": BG_Q}
for name, x in (("room", room), ("fan", fan), ("keys", keys), ("babble", babble)):
    hear(0.01 * coloured(SR, 1))  # a second of the room between backgrounds
    ev = hear(x)
    out[name] = round(ev.count("kind") / (SEC / 60), 1)
# (00:20) steps of the room, as a page meets them: ten seconds of near digital silence (a microphone muted or just
# opened), then the fan for 40 s; and the faint room, then the same room ten times louder (a gain turned up) for 40 s.
# Counted: kind events a minute in the last 30 s of the louder part (0 when the ear has made it its background).
def step(before, after):
    hear(before)
    ev = []
    for a in range(0, len(after), SR):
        ev.append(hear(after[a: a + SR]))
    late = [e for chunk in ev[-30:] for e in chunk]
    return round(late.count("kind") / 0.5, 1)


out["step_silence_to_fan"] = step(1e-5 * coloured(10 * SR, 1), fan[: 40 * SR] if len(fan) >= 40 * SR else np.tile(fan, 2)[: 40 * SR])
out["step_room_x10"] = step(room[: 10 * SR], 10 * (room[: 40 * SR] if len(room) >= 40 * SR else np.tile(room, 2)[: 40 * SR]))
hear(0.01 * coloured(5 * SR, 1))
said, heard = 0, 0
st = [w for w in strangers if os.path.exists(path(w))]
for w in [st[i] for i in r.choice(len(st), WORDS, replace=False)]:
    ev = hear(np.concatenate([0.3 * wav(path(w)), 0.01 * coloured(3 * SR, 1)]))
    said += 1
    heard += "kind" in ev
out["words_with_a_kind"] = round(heard / max(1, said), 2)


def recognised(x):
    """What it would type after hearing x (the word forms on what is in mind, nothing in view), from a clear mind."""
    if getattr(b, "mind_trace", None) is not None:
        b.mind_trace[:] = 0
    hear(np.concatenate([x, 0.01 * coloured(SR // 2, 1)]))
    mt = getattr(b, "mind_trace", None)
    q = None if mt is None else np.where(mt > 0.02, mt, 0).astype(np.float32)
    return b.word_forms.choose(sound_trace=q, sight=None)[0]


# (11:11) words over noise: the same strangers' words, clean and over the fan at about 10 dB, and what it would type
ws = [st[i] for i in np.random.default_rng(9).choice(len(st), WORDS, replace=False)]
clean = over = 0
for w in ws:
    x = 0.3 * wav(path(w))
    a = int(r.integers(0, len(fan) - len(x)))
    nz = fan[a: a + len(x)] * (np.sqrt(np.mean(x ** 2)) / (np.sqrt(np.mean(fan[a: a + len(x)] ** 2)) + 1e-9)) * 10 ** (-10 / 20)
    clean += recognised(x) == w["word"]
    over += recognised(x + nz) == w["word"]
out["typed_clean"], out["typed_over_fan_10db"] = round(clean / len(ws), 2), round(over / len(ws), 2)
print(f"FLOOR_K {FLOOR_K} BG_K {BG_K} BG_Q {BG_Q}: kind events a minute: room {out['room']}, fan {out['fan']}, keys {out['keys']}, babble {out['babble']}; after a step: silence to fan {out['step_silence_to_fan']}, room x10 {out['step_room_x10']}; "
      f"strangers' words that bring a kind {out['words_with_a_kind']} (n={said}); would type the word: clean {out['typed_clean']}, over the fan at 10 dB {out['typed_over_fan_10db']}", flush=True)
open("out/bench/page_noise_bench.jsonl", "a").write(json.dumps(out) + "\n")
shutil.rmtree(tmp, ignore_errors=True)
