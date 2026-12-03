"""What the brain types on the page when a stranger names a thing (2026-11-30 03:19; LIVE.md decision 35: its voice is
typed text). The page's own way, not the forms exam's shortcut: a stranger's cut word (experiments/world/cut_words.py,
speakers never heard) comes in through the ear at the clock's pace, then the room's quiet; the drive to call
(organic/stream.py `voice_drive`, held down while the voice sounds) builds until the turn comes, and in it the brain
types the word form most excited by what is still in mind (`mind_trace`) and what the eye holds (`_begin_typing`).
Nothing learns. Read: the word typed is the word heard; how long after the word ended the turn came.

    HOME_DIR=out/live_raised_many N=100 SHOW=0 python experiments/typing_exam.py
    HOME_DIR=out/live_raised_many LEVEL=20000 N=100 SHOW=1 AROUSAL=1 python experiments/typing_exam.py

SHOW=1: the word's photograph (its caption's, at the eye's size) is in view while it is said and after; SHOW=0: nothing
in view (the sound alone). WAIT: the most seconds waited for a turn (40). AROUSAL=1: the drive with the arousal a voice
raises (organic/stream.py, 2026-11-30 03:22). Each word comes after a quiet of 3 to 30 s (at random), the drive living
it alone first, as on the page, where a word comes whenever it comes.
"""
import json, os, re, shutil, sys, time, wave
import numpy as np
sys.path.insert(0, os.getcwd())
from organic.live import LiveBrain, LiveEar  # noqa: E402

HOME, N, SHOW, WAIT, SEED = os.environ.get("HOME_DIR", "out/live_raised_many"), int(os.environ.get("N", 100)), os.environ.get("SHOW", "0") == "1", float(os.environ.get("WAIT", 40)), int(os.environ.get("SEED", 0))
D = os.path.expanduser("~/datasets/spokencoco")
tmp = f"out/tmp/typing_home_{os.getpid()}"
os.makedirs(tmp)
LEVEL = os.environ.get("LEVEL")  # read the brain kept at this level (brain_s{SEED}_level{LEVEL}.pkl), not the latest
try:
    for f in os.listdir(HOME):
        if (f == "childhood.npz" and os.environ.get("NO_CHILDHOOD", "0") != "1") or f == f"hearing_s{SEED}.pkl" or (f == f"brain_s{SEED}.pkl" and not LEVEL):
            shutil.copy(os.path.join(HOME, f), tmp)
    if LEVEL:
        shutil.copy(os.path.join(HOME, f"brain_s{SEED}_level{LEVEL}.pkl"), os.path.join(tmp, f"brain_s{SEED}.pkl"))
    live = LiveBrain(seed=SEED, home=tmp, emit=lambda e: None)
except Exception:
    shutil.rmtree(tmp, ignore_errors=True)
    raise
live.sight.stop = True
b, ear = live.brain, live.brain.kinds_ear
wf = b.word_forms
b.type_voice, b.voice_drive = True, dict(D=0.0, A=0.0, until=-1.0)
AROUSAL = os.environ.get("AROUSAL", "0") == "1"
if AROUSAL:
    b.voice_drive["R"] = 0.0
# FORM_MIND=1 (2026-11-30 05:31): words recognised as they are heard and held (organic/stream.py `_hold_forms`), not
# chosen at the turn from all that was heard
FORM_MIND = os.environ.get("FORM_MIND", "0") == "1"
# RECOG_TAU (s): the window a moment's competition reads (organic/stream.py `recog_tau`); FORM_ADAPT (s): a form that
# has just won is less excitable for this long (`form_adapt`). Both 2026-11-30 06:20, with FORM_MIND only.
b.recog_tau = float(os.environ.get("RECOG_TAU", 0)) or None
b.form_adapt = float(os.environ.get("FORM_ADAPT", 0)) or None
pre_rng = np.random.default_rng(7)


def quiet_drive(seconds):
    """The drive alone in the room's quiet (its own equations, organic/stream.py): where it stands when a word comes."""
    D, until = 0.0, -1.0
    for i in range(int(seconds * 100)):
        t = i * 0.01
        if until > 0 and t >= until:
            D, until = 0.0, -1.0
        D += 10 * 0.0003 * abs(D) + 0.5 * np.sqrt(10.0) * pre_rng.standard_normal()
        if until < 0 and D >= 1000.0:
            until = t + 1.5
    return D if until < 0 else 0.0

# the strangers' words are taken from the index's first POOL lines (16,531 at 2026-11-30 04:26), so that exams of
# different brains read the same words while the cutter goes on adding to it
cuts = [json.loads(l) for l, _ in zip(open(os.path.join(D, "words", "index.jsonl")), range(int(os.environ.get("POOL", 16531))))]
st = [c for c in cuts if c["role"] == "stranger"]
pick = [st[i] for i in np.random.default_rng(1).permutation(len(st))[:N]]
# SENTENCE=1 (2026-11-30 04:40): the stranger's whole caption the word was cut from, not the word alone: is a word known
# alone found inside a stranger's sentence? (Infants recognise a familiar word in a sentence later than alone: about 12
# months, Journal of Child Language; 12-month-olds taught words in isolation recognised them, taught them sentence-final
# did not, Keren-Portnoy et al. 2019.) Scored as before (the word typed is the cut word) and leniently (any word of it).
SENTENCE = os.environ.get("SENTENCE", "0") == "1"
if SENTENCE:
    want = {c["uttid"] for c in pick}
    caption = {}
    for l in open(os.path.join(D, "cochlea.jsonl")):
        if l[11: l.find('"', 11)] in want:  # each line begins {"uttid": "<id>"
            u = json.loads(l)
            caption[u["uttid"]] = u
    grams = np.memmap(os.path.join(D, "cochlea_64.f16"), np.float16, "r").reshape(-1, 64)
    pick = [c for c in pick if c["uttid"] in caption]
lenient = []
won, rank, held_n = [], [], []  # FORM_MIND: the word heard won some moment of it; its rank among the words held
print(f"{len(wf.forms)} forms; {N} strangers' cut words of {len(set(c['word'] for c in pick))} words; in view: {'its photograph' if SHOW else 'nothing'}", flush=True)
le = LiveEar()
QUIET = np.zeros(64, np.float32)  # the room's quiet, as the childhood has it
state = (ear.mu.copy(), ear.var.copy(), ear.top)
ear.learning = b.kind_learn = False
if os.environ.get("BG_K"):  # (2026-12-01 11:09) the front's adaptation to its background's statistics (organic/stream.py)
    b.bg_k = float(os.environ["BG_K"])
if os.environ.get("BG_Q"):  # (2026-12-02 00:23) the background as a running low quantile (organic/stream.py `bg_q`)
    b.bg_q = float(os.environ["BG_Q"])
# (2026-12-02 00:23) CHANNELS=1: the word typed from the channels weighed by their surprise (organic/stream.py
# `_choose_by_channels`); INPUT: how the word comes: "heard" (its recording, as before), "read" (its letters typed to it,
# a key every 0.2 s, then a space, nothing said), "seen" (its photograph comes into view, nothing said or typed; needs SHOW=1)
b.channel_gain = os.environ.get("CHANNELS", "0") == "1"
if os.environ.get("WORDS_PERCEPTUAL") == "1":  # (2026-12-03 19:03) word forms without stored spellings (organic/word_forms.py)
    b.word_forms.to_perceptual()
    print("word forms in the perceptual mode: spellings held as synapses", flush=True)
if os.environ.get("HAND"):  # (2026-12-02 00:35) the hand that types key by key (organic/hand.py), grown by reading the childhood
    import pickle as _pickle
    b.byte_hand = _pickle.load(open(os.environ["HAND"], "rb"))
    b.channel_gain = True
INPUT = os.environ.get("INPUT", "heard")
if os.environ.get("FLOOR_K"):  # (2026-12-01 10:25) the evidence floor on the ear's grown layers (organic/grown.py)
    for _name in ("singles", "pairs", "triples"):
        _layer = getattr(ear, _name, None)
        if _layer is not None and hasattr(_layer, "one"):
            _layer.floor_k = float(os.environ["FLOOR_K"])


class Held:
    """In place of the cortex beside the clock: the eye holds the photograph whole (its code from the cache)."""
    code, seen, took, stop = None, None, [], False

    def __call__(self, window):
        pass


held = Held()
b.sight_later = held
if SHOW:
    ids = json.load(open(os.path.expanduser("~/datasets/coco_thumbs/train2017_ids.json")))
    row_of = {i: r for r, i in enumerate(ids)}
    thumbs = np.load(os.path.expanduser("~/datasets/coco_thumbs/train2017_64.npy"), mmap_mode="r")
    done = np.load(f"out/cache/eye_codes_s{SEED}.done.npy")
    eye = np.memmap(f"out/cache/eye_codes_s{SEED}.f16", np.float16, "r", shape=(len(done), 4096))
else:
    b.frame = None
right, waits, typed, t0, overlap = [], [], {}, time.time(), 0
for j, c in enumerate(pick):
    if SENTENCE:
        u = caption[c["uttid"]]
        heard_rows = np.asarray(grams[u["start"]: u["start"] + u["rows"]], np.float32)
    else:
        with wave.open(os.path.join(D, "words", c["word"], c["uttid"] + ".wav")) as f:
            heard_rows = np.asarray(le.hear(np.frombuffer(f.readframes(f.getnframes()), "<i2").astype(np.float32) / 32768), np.float32)
    ear.mu, ear.var, ear.top = state[0].copy(), state[1].copy(), state[2]
    b.kind_trace[:] = 0
    if getattr(b, "mind_trace", None) is not None:
        b.mind_trace[:] = 0
    b.read_mind = {}
    if FORM_MIND:
        b.form_mind, b.form_fatigue = {}, {}
        if getattr(b, "now_trace", None) is not None:
            b.now_trace[:] = 0
    b.voice_drive.update(D=quiet_drive(pre_rng.uniform(3, 30)), A=0.0, until=-1.0)
    if AROUSAL:
        b.voice_drive["R"] = 0.0
    b.typing = None
    big = None
    if SHOW:
        r = row_of.get(c["image"])
        if r is None or not done[r]:
            continue
        held.code = np.asarray(eye[r], np.float32)
        big = np.kron(np.asarray(thumbs[r], np.float32) / 255, np.ones((2, 2, 1), np.float32))  # for the eye's reflexes only
    word = None
    if INPUT == "read":  # its letters, typed to it, in the room's quiet
        heard_rows = np.repeat(QUIET[None], 20 * (len(c["word"]) + 1) + 50, 0)
        keys = {50 + 20 * i: ch for i, ch in enumerate(c["word"].encode() + b" ")}
    elif INPUT == "seen":  # the photograph alone, in the room's quiet
        heard_rows = np.repeat(QUIET[None], 100, 0)
        keys = {}
    else:
        keys = {}
    for j2, r in enumerate(heard_rows):
        ev_now = b.step(big if j2 == 0 else None, r)
        if j2 in keys:
            b.type(keys[j2], ev_now)
        for e in ev_now:
            if e[0] == "word" and word is None:
                word = (e[1], -1.0)
                overlap += 1  # a turn while the word was still being said: what is scored is the next, its answer
    if FORM_MIND:
        fm = b.form_mind
        won.append(c["word"] in fm)
        held_n.append(len(fm))
        rank.append(1 + sorted(fm, key=fm.get, reverse=True).index(c["word"]) if c["word"] in fm else np.nan)
    t_end, waited = b.t, None
    k = 0
    while b.t - t_end < WAIT and waited is None:
        ev = b.step(None, QUIET)
        k += 1
        for e in ev:
            if e[0] == "word":
                word, waited = (e[1], b.t - t_end), b.t - t_end
    form = word[0] if word else None
    right.append(form == c["word"])
    lenient.append(form is not None and form in set(re.sub(r"[^a-z' ]", "", caption[c["uttid"]]["text"].lower()).split()) if SENTENCE else form == c["word"])
    waits.append(waited if waited is not None else np.nan)
    typed[form] = typed.get(form, 0) + 1
    if (j + 1) % 25 == 0:
        print(f"[{time.time() - t0:5.0f}s] {j + 1}: typed the word heard {np.mean(right):.2f}; the turn came {np.nanmedian(waits):.1f} s after (median; none in {WAIT:.0f} s: {int(np.isnan(waits).sum())})", flush=True)
top = sorted(typed.items(), key=lambda kv: -kv[1])[:8]
print(f"INPUT {INPUT} CHANNELS {int(b.channel_gain)} BG_Q {getattr(b, 'bg_q', None)}: ", end="")
print(f"TYPED{' (in a sentence)' if SENTENCE else ''}{' (held as heard' + (f', window {b.recog_tau} s' if b.recog_tau else '') + (f', adapting {b.form_adapt} s' if b.form_adapt else '') + ')' if FORM_MIND else ''}: the word heard {np.mean(right):.2f} (n={len(right)}; chance about {1 / len(set(c['word'] for c in pick)):.2f}){f'; a word of the sentence {np.mean(lenient):.2f}' if SENTENCE else ''}; the turn {np.nanmedian(waits):.1f} s after the word (median), none in {WAIT:.0f} s {int(np.isnan(waits).sum())}; typed most: {top}; turns begun while the word was said {overlap}" + (f"; the word heard won a moment {np.mean(won):.2f}, its rank among the words held when it ended {np.nanmedian(rank) if np.any(~np.isnan(rank)) else float('nan'):.0f} (median), {np.median(held_n):.0f} words held (median)" if FORM_MIND else ""), flush=True)
shutil.rmtree(tmp, ignore_errors=True)
