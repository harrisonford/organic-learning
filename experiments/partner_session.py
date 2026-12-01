"""A session with a partner who talks to the brain and answers what it types (2026-11-30; LIVE.md decision 36;
docs/DIALOGUE_PLAN.md, "The partners"; docs/RESEARCH_LLM_CAREGIVER.md section 4.4).

The world's side: a local chat model (organic/parent.py's server, Llama 3.2 3B on the GPU) as a caregiver looking at a
photograph with the child (it is told the photograph's caption: it sees through that), its words spoken by a local
text-to-speech voice (Kokoro-82M, ONNX, on the CPU; ~/datasets/tts/kokoro), resampled to 16 kHz and heard by the brain
through the page's own ear (organic/live.py `LiveEar`) at the clock's pace, the room's quiet between. The brain's side
is as on the page: its drive to call brings its turn, in which it types a word (organic/stream.py `type_voice`); the
partner reads the word when its last key is typed and answers after a delay drawn from caregivers' (a log-normal with
median REPLY_MEDIAN s), or, if nothing comes within its patience, says something new. A new photograph every 30-90 s.
Nothing here tells the brain anything but sound and the picture; the partner's text, timing and judgements are logged
for measuring only.

    HOME_DIR=out/live_raised_many LEVEL=20000 SESSION=120 VOICE=af_heart python experiments/partner_session.py

LEARN=0 (the default): the brain does not learn (a measurement); LEARN=1: it lives the session as on the page.
YOKED=path: the partner's talk is replayed from that session's log at the same times, whatever the brain types (the
control of docs/DIALOGUE_PLAN.md). Out: out/bench/partner_<TAG>.jsonl (every event) and a summary line.
"""
import json, os, shutil, sys, time, urllib.request
import numpy as np
sys.path.insert(0, os.getcwd())
from organic.live import LiveBrain, LiveEar  # noqa: E402

E = os.environ.get
HOME, LEVEL, SEED = E("HOME_DIR", "out/live_raised_many"), E("LEVEL"), int(E("SEED", 0))
SESSION, VOICE, TAG = float(E("SESSION", 120)), E("VOICE", "af_heart"), E("TAG", "smoke")
LEARN, AROUSAL, YOKED = E("LEARN", "0") == "1", E("AROUSAL", "1") == "1", E("YOKED")
# (2026-12-01 11:32) TURN_LEARN=1: the drive's offset unit and its reply-learned weight (organic/stream.py `_turn_learning`),
# kept between sessions in TURN_STATE (a json: W and the usual reply rate)
TURN_LEARN, TURN_STATE = E("TURN_LEARN", "0") == "1", E("TURN_STATE")
REPLY_MEDIAN, PATIENCE = float(E("REPLY_MEDIAN", 0.8)), (float(E("PATIENCE_MIN", 4)), float(E("PATIENCE_MAX", 9)))
URL = E("PARENT_URL", "http://127.0.0.1:8791/v1/chat/completions")
DT = 0.01
rng = np.random.default_rng(int(E("RNG", 1)))
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731

# ---- the brain, as on the page
tmp = f"out/tmp/partner_home_{os.getpid()}"
os.makedirs(tmp)
for f in ((f"hearing_s{SEED}.pkl",) if E("NO_CHILDHOOD", "1") == "1" else ("childhood.npz", f"hearing_s{SEED}.pkl")):  # (11:57) the childhood's photographs (667 MB) are only for showing recalls
    if os.path.exists(os.path.join(HOME, f)):
        shutil.copy(os.path.join(HOME, f), tmp)
shutil.copy(os.path.join(HOME, f"brain_s{SEED}_level{LEVEL}.pkl" if LEVEL else f"brain_s{SEED}.pkl"), os.path.join(tmp, f"brain_s{SEED}.pkl"))
live = LiveBrain(seed=SEED, home=tmp, emit=lambda e: None)
live.sight.stop = True
b, ear = live.brain, live.brain.kinds_ear
b.type_voice, b.voice_drive = True, dict(D=0.0, A=0.0, until=-1.0)
if AROUSAL:
    b.voice_drive["R"] = 0.0
if TURN_LEARN:
    st0 = json.load(open(TURN_STATE)) if TURN_STATE and os.path.exists(TURN_STATE) else {}
    b.voice_drive["W"], b.voice_drive["rbar"] = float(st0.get("W", 0.0)), float(st0.get("rbar", 0.5))
    if E("TURN_RULE"):  # (17:25) "cov": the covariance rule (organic/stream.py `_turn_learning`)
        b.voice_drive["rule"] = E("TURN_RULE")
        b.voice_drive["eta"] = float(E("TURN_ETA", 40))
        if "ebar" in st0:
            b.voice_drive["ebar"] = float(st0["ebar"])
    if E("TURN_PREDICT", "0") == "1":  # (15:35) the stop's end-or-pause predictor (organic/stream.py `_turn_learning`)
        b.voice_drive["P"] = np.asarray(st0.get("P", np.zeros(len(b.kind_trace))), np.float32)
        b.voice_drive["Pb"] = float(st0.get("Pb", 0.0))
if not LEARN:
    ear.learning = b.kind_learn = False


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
D = os.path.expanduser("~/datasets/spokencoco")
pictures = []  # (image id, its caption): photographs with a code, captions from held-out-free val text
for l in open(os.path.join(D, "cochlea.jsonl")):
    u = json.loads(l)
    r = row_of.get(u["image"])
    if r is not None and done[r] and len(pictures) < 4000 and rng.random() < 0.05:
        pictures.append((u["image"], u["text"].lower()))
le = LiveEar()
QUIET = np.zeros(64, np.float32)

# ---- the partner's voice
from scipy.signal import resample_poly  # noqa: E402
import subprocess as _sp  # noqa: E402
# (2026-12-01 12:03; 13:17; 13:26) the voice model leaks 5-7 MB a call and making it again in the same process frees
# nothing: it speaks from its own process (experiments/tts_worker.py), started again after 40 calls
_voice = {"p": None, "n": 0}


def _voice_say(text, voice, speed):
    if _voice["p"] is None or _voice["n"] >= 40:
        if _voice["p"] is not None:
            _voice["p"].stdin.close()
            _voice["p"].wait(timeout=30)
        _voice["p"] = _sp.Popen([sys.executable, "-u", "experiments/tts_worker.py"], stdin=_sp.PIPE, stdout=_sp.PIPE, stderr=_sp.DEVNULL)
        _voice["n"] = 0
    _voice["n"] += 1
    p = _voice["p"]
    p.stdin.write((json.dumps({"text": text, "voice": voice, "speed": speed}) + "\n").encode())
    p.stdin.flush()
    n, sr = (int(v) for v in p.stdout.readline().split())
    return np.frombuffer(p.stdout.read(4 * n), np.float32), sr


def speak(text):
    x, sr = _voice_say(text, VOICE, float(E("SPEED", 1.0)))
    x = resample_poly(np.asarray(x, np.float64), 16000, sr).astype(np.float32)
    x = x / (np.abs(x).max() + 1e-6) * 0.3
    return np.asarray(le.hear(x), np.float32)


# ---- the partner's mind (world side; docs/RESEARCH_LLM_CAREGIVER.md 4.4: short turns, take up the child's word).
# (2026-11-30 16:55) Instructions from experiments/partner_prompt_lab.py's "new3": the child's word as the message the
# partner answers, four utterances of real talk to young children (AO-CHILDES, its youngest part) drawn afresh every
# turn, no literal phrases to copy. Measured on 30 pictures (out/bench/partner_prompt_lab_new3.log): the child's word
# taken up when it is in the picture 0.86 (the 09:53 instructions: 0.52); 2.7 words a turn (real 3.4), single words
# 0.14, questions 0.10 (real 0.28: still too few). Known fault of the 3B model: it takes up a word that is not in the
# picture too ("we have a bear" beside a bus), a false recast; written beside every result.
import random as _random, re as _re  # noqa: E402
_young = " ".join(l.strip() for i, l in enumerate(open(os.path.expanduser("~/datasets/childes_text/aochildes_100M.txt"))) if i < 15000)
REAL = [u.strip() for u in _re.split(r"(?<=[.?!])\s+", _young) if 1 <= len(u.split()) <= 12]
_pick = _random.Random(int(E("RNG", 1)))
PERSONA = ("You are the main caregiver of a baby of about 15 months. You are looking at a picture together; it shows: {scene}. "
           "You talk the way parents talk to babies: one short turn, usually 2 to 5 words, sometimes one word, sometimes a "
           "question. When the baby says a word for something in the picture, you say that word back and add a little "
           "(baby: dog. you: a dog! a big dog.). When the baby says something that is not there, you name what is there "
           "(baby: cat. you: that's a horse.). When the baby is quiet, you show it one thing that is in this picture, or ask "
           "about one. A few things real parents said to babies this age: {examples}. You said just before: {recent}. "
           "Lower case. Only your words: no quotes, no emojis, no actions.")


def partner_says(scene, child_word, recent):
    sys_p = PERSONA.format(scene=scene, examples=" / ".join(_pick.sample(REAL, 4)), recent=" / ".join(recent[-2:]) or "nothing")
    user = f"baby: {child_word}." if child_word else "(the baby is quiet, looking at the picture)"
    body = {"messages": [{"role": "system", "content": sys_p}, {"role": "user", "content": user}], "max_tokens": 24, "temperature": 0.9}
    try:
        req = urllib.request.Request(URL, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
        text = json.load(urllib.request.urlopen(req, timeout=10))["choices"][0]["message"]["content"]
        text = " ".join("".join(c for c in text.lower() if c.isalpha() or c in " '!?,.").split())
        return text[:60] or "look!"
    except Exception:
        return "look!"


# ---- the session on the clock
log = []
out = open(f"out/bench/partner_{TAG}.jsonl", "w")


def note(**kw):
    kw["t"] = round(b.t - start, 2)
    log.append(kw)
    out.write(json.dumps(kw) + "\n")
    out.flush()  # (13:27) readable while it runs


yoked = [json.loads(l) for l in open(YOKED)] if YOKED else None
start = b.t
picture, picture_until, scene = None, 0.0, ""
talk, talking_text, recent = [], None, []
next_turn_at, waiting_since, child_word, typed = start + 1.0, None, None, ""
child_turns, partner_turns = 0, 0
while b.t - start < SESSION:
    now = b.t
    if now >= picture_until:
        image, scene = pictures[int(rng.integers(len(pictures)))]
        r = row_of[image]
        held.code = np.asarray(eye[r], np.float32)
        picture = np.kron(np.asarray(thumbs[r], np.float32) / 255, np.ones((2, 2, 1), np.float32))
        picture_until = now + rng.uniform(30, 90)
        note(ev="picture", image=image, scene=scene)
        frame = picture
    else:
        frame = None
    if not talk and next_turn_at is not None and now >= next_turn_at:
        if yoked is not None:
            nxt = [e for e in yoked if e["ev"] == "partner" and e["t"] >= now - start - 1e-6]
            text = nxt[0]["text"] if nxt else "look!"
        else:
            text = partner_says(scene, child_word, recent)
        talk, talking_text = list(speak(text)), text
        recent.append(text)
        partner_turns += 1
        note(ev="partner", text=text, to_word=child_word, seconds=round(len(talk) * DT, 2))
        child_word, next_turn_at, waiting_since = None, None, None
    row = talk.pop(0) if talk else QUIET
    if talking_text is not None and not talk:
        note(ev="partner_end")
        talking_text, waiting_since = None, b.t
        next_turn_at = b.t + rng.uniform(*PATIENCE)  # nothing from the child by then: something new
    for e in b.step(frame, row):
        if e[0] == "word":
            child_turns += 1
            note(ev="child_turn", word=e[1], during_partner=talking_text is not None,
                 gap=None if waiting_since is None else round(b.t - waiting_since, 2),
                 in_scene=e[1] in scene.split(), in_partner=bool(recent) and e[1] in recent[-1].split())
            typed = ""
        elif e[0] == "key":
            if e[1] == " ":
                note(ev="child_word", word=typed, in_slot=not talk)
                # (11:32) a caregiver answers a word said in the turn's slot (while she is silent); a word that comes
                # while she is speaking (she has gone on before it came) is not answered
                if yoked is None and not talk:
                    child_word = typed
                    next_turn_at = b.t + float(np.exp(np.log(REPLY_MEDIAN) + 0.5 * rng.standard_normal()))
            else:
                typed += e[1]
        elif e[0] == "stop_was":  # (15:35) the predictor's outcome for a stop: a pause inside the turn, or its end
            note(ev="stop_was", what=e[1])
        elif e[0] == "reply":  # (11:32) its own ear's verdict on its last turn: a voice began within 3 s after it, or not
            note(ev="reply", r=e[1], W=round(float(b.voice_drive.get("W", 0.0)), 1))
    frame = None

turns = [e for e in log if e["ev"] == "child_turn"]
gaps = [e["gap"] for e in turns if e["gap"] is not None]
during = sum(e["during_partner"] for e in turns)
in_scene = np.mean([e["in_scene"] for e in turns]) if turns else 0.0
in_partner = np.mean([e["in_partner"] for e in turns]) if turns else 0.0
said = {}
for e in turns:
    said[e["word"]] = said.get(e["word"], 0) + 1
say(f"SESSION {SESSION:.0f} s, voice {VOICE}{' (yoked)' if YOKED else ''}: partner turns {partner_turns}, the brain's turns {len(turns)} "
    f"({len(turns) / SESSION * 60:.1f} a minute; {during} begun while the partner spoke); gap after the partner's end "
    f"median {np.median(gaps) if gaps else float('nan'):.1f} s (n={len(gaps)}; within 1 s {np.mean(np.array(gaps) <= 1) if gaps else 0:.2f}, "
    f"2 s {np.mean(np.array(gaps) <= 2) if gaps else 0:.2f}); a word of the picture's caption {in_scene:.2f}, of the partner's last turn {in_partner:.2f}; words typed {sorted(said.items(), key=lambda kv: -kv[1])[:8]}")
if TURN_LEARN and TURN_STATE:
    json.dump({"W": b.voice_drive.get("W", 0.0), "rbar": b.voice_drive.get("rbar", 0.5), "ebar": b.voice_drive.get("ebar", 0.0),
               **({"P": [round(float(v), 5) for v in b.voice_drive["P"]], "Pb": b.voice_drive.get("Pb", 0.0)} if "P" in b.voice_drive else {})}, open(TURN_STATE, "w"))
    say(f"turn learning: W {b.voice_drive.get('W', 0.0):.1f}, usual reply rate {b.voice_drive.get('rbar', 0.5):.2f}")
out.close()
shutil.rmtree(tmp, ignore_errors=True)
