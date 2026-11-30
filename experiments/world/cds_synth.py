"""Talk to a child about pictures, said by the household's synthetic voices, stored as cochlea frames (2026-11-30 18:36;
docs/CHILDHOOD_DATA.md section 2, the talk to the child; docs/SCALE.md 18:33: words heard alone with their things bind,
words inside captions do not).

World side, data preparation only (decision 37: synthetic voices for the partners are allowed; everything stays on
this machine). For each of PICTURES photographs (COCO train, never the 3,000 held out for the exams: the same draw as
the developing lives'), the local chat model as the main caregiver (experiments/partner_session.py's instructions,
"new3") says a short episode about it: a naming or a question while the child is quiet, an answer to a word the child
"says" (a noun of the picture's caption, as a child's word would be), and one more. Each turn is spoken by a voice of
the household: the main caregiver's (af_heart) about 70% of the time, a second adult's (am_adam) 20%, an occasional
voice 10%; at a slightly slow rate (infant-directed speech is slower); resampled to 16 kHz and heard through the
page's own ear front (organic/live.py LiveEar). Out: ~/datasets/cds_synth/cochlea_64.f16 (rows of 64 bands, 100 a
second) and index.jsonl (picture, its eye row, the scene text, the turn's text, kind, voice, start row, rows). Resumable.

    PICTURES=8000 python experiments/world/cds_synth.py
"""
import json, os, random, re, sys, time, urllib.request
import numpy as np
sys.path.insert(0, os.getcwd())

E = os.environ.get
PICTURES, SEED, HOLD = int(E("PICTURES", 8000)), int(E("SEED", 0)), int(E("HOLD", 3000))
MAX_TURNS = int(E("MAX_TURNS", 0))  # (20:25) the voice model leaks 5-7 MB a turn (measured): leave after this many; resumable
URL = E("PARENT_URL", "http://127.0.0.1:8791/v1/chat/completions")
OUT = os.path.expanduser("~/datasets/cds_synth")
os.makedirs(OUT, exist_ok=True)
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:7.0f}s]", *a, flush=True)  # noqa: E731

ids = json.load(open(os.path.expanduser("~/datasets/coco_thumbs/train2017_ids.json")))
row_of = {i: r for r, i in enumerate(ids)}
held = set(int(i) for i in np.random.default_rng(SEED).choice(ids, HOLD, replace=False))  # as the lives draw it
scene_of = {}
for l in open(os.path.expanduser("~/datasets/spokencoco/cochlea.jsonl")):
    u = json.loads(l)
    if u["split"] == "train" and u["image"] in row_of and u["image"] not in held and u["image"] not in scene_of:
        scene_of[u["image"]] = u["text"].lower()
pics = sorted(scene_of)
random.Random(SEED + 7).shuffle(pics)
pics = pics[:PICTURES]
NOUNS = set("dog cat horse bird cow sheep elephant bear zebra giraffe pizza cake banana apple orange sandwich donut broccoli carrot train bus car truck boat airplane plane bicycle bike motorcycle skateboard surfboard kite umbrella bench bed couch chair table toilet laptop phone clock vase book teddy frisbee ball tennis skis snow beach kitchen man woman boy girl baby street water tree grass food plate cup".split())

young = " ".join(l.strip() for i, l in enumerate(open(os.path.expanduser("~/datasets/childes_text/aochildes_100M.txt"))) if i < 15000)
REAL = [u.strip() for u in re.split(r"(?<=[.?!])\s+", young) if 1 <= len(u.split()) <= 12]
pick = random.Random(SEED + 11)
# (18:36) the first 50 pictures named things that were not there about one turn in five ("is that a horse?" beside a
# bear, "is that dog?" at a table of food): the things in the picture are now listed and only they may be named.
STOP = set("a an the of on in at to and with is are its it this that there some two three several next near by for from his her their "
           "while into onto over under up down out sitting standing holding looking walking riding flying large small big little "
           "white black red blue green yellow brown photo picture view image close each other very".split())
PERSONA = ("You are the main caregiver of a baby of about 15 months. You are looking at a picture together; it shows: {scene}. "
           "The things in it: {things}. Name only these things, never anything else. "
           "You talk the way parents talk to babies: one short turn, usually 2 to 5 words, sometimes one word, sometimes a "
           "question. When the baby says a word for something in the picture, you say that word back and add a little "
           "(baby: dog. you: a dog! a big dog.). When the baby says something that is not there, you name what is there "
           "(baby: cat. you: that's a horse.). When the baby is quiet, you show it one thing that is in this picture, or ask "
           "about one. A few things real parents said to babies this age: {examples}. You said just before: {recent}. "
           "Lower case. Only your words: no quotes, no emojis, no actions.")


def partner(scene, word, recent):
    things = ", ".join(dict.fromkeys(w for w in re.findall(r"[a-z]+", scene) if w not in STOP and len(w) > 2))
    sys_p = PERSONA.format(scene=scene, things=things, examples=" / ".join(pick.sample(REAL, 4)), recent=" / ".join(recent[-2:]) or "nothing")
    user = f"baby: {word}." if word else "(the baby is quiet, looking at the picture)"
    body = {"messages": [{"role": "system", "content": sys_p}, {"role": "user", "content": user}], "max_tokens": 24, "temperature": 0.9}
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    t = json.load(urllib.request.urlopen(req, timeout=30))["choices"][0]["message"]["content"]
    return " ".join("".join(c for c in t.lower() if c.isalpha() or c in " '!?,.").split())[:80]


from kokoro_onnx import Kokoro  # noqa: E402
from scipy.signal import resample_poly  # noqa: E402
from organic.live import LiveEar  # noqa: E402
K = os.path.expanduser("~/datasets/tts/kokoro")
# (20:19) killed at 2 GB after nine minutes and at 3 GB after twelve; the arena is off, but the leak is the voice
# model's own, 5-7 MB a turn (20:25): see MAX_TURNS.
import onnxruntime as ort  # noqa: E402
_so = ort.SessionOptions()
_so.enable_cpu_mem_arena = False
_so.enable_mem_pattern = False
_so.intra_op_num_threads = int(E("OMP_NUM_THREADS", 3))
tts = Kokoro.from_session(ort.InferenceSession(os.path.join(K, "kokoro-v1.0.onnx"), _so, providers=["CPUExecutionProvider"]), os.path.join(K, "voices-v1.0.bin"))
OCCASIONAL = [v for v in tts.get_voices() if v[:2] in ("af", "am", "bf", "bm") and v not in ("af_heart", "am_adam")]
le = LiveEar()

idx_path, f16_path = os.path.join(OUT, "index.jsonl"), os.path.join(OUT, "cochlea_64.f16")
done = {json.loads(l)["picture"] for l in open(idx_path)} if os.path.exists(idx_path) else set()
row = os.path.getsize(f16_path) // (64 * 2) if os.path.exists(f16_path) else 0
fi, fo = open(idx_path, "a"), open(f16_path, "ab")
vr = random.Random(SEED + 13)
n_turns, secs = 0, 0.0
for k, pic in enumerate(pics):
    if pic in done:
        continue
    scene = scene_of[pic]
    nouns = [w for w in scene.split() if w in NOUNS]
    recent = []
    for kind, word in (("quiet", None), ("answer", nouns[0] if nouns else None), ("quiet", None)):
        if kind == "answer" and not word:
            continue
        try:
            text = partner(scene, word, recent) or "look!"
        except Exception as e:  # the partner's server busy or down: skip the turn
            say("partner failed:", e)
            continue
        recent.append(text)
        p = vr.random()
        voice = "af_heart" if p < 0.7 else "am_adam" if p < 0.9 else vr.choice(OCCASIONAL)
        x, sr = tts.create(text, voice=voice, speed=0.9, lang="en-us")
        x = resample_poly(np.asarray(x, np.float64), 16000, sr).astype(np.float32)
        x = np.concatenate([np.zeros(4000, np.float32), x / (np.abs(x).max() + 1e-6) * 0.3, np.zeros(4000, np.float32)])
        frames = np.asarray(le.hear(x), np.float16)
        fo.write(frames.tobytes())
        fi.write(json.dumps({"picture": pic, "eye_row": row_of[pic], "scene": scene, "text": text, "kind": kind, "child_word": word,
                             "voice": voice, "start": row, "rows": len(frames)}) + "\n")
        row += len(frames)
        n_turns += 1
        secs += len(frames) / 100
    fo.flush()
    fi.flush()
    if MAX_TURNS and n_turns >= MAX_TURNS:
        say(f"leaving after {n_turns} turns (memory); {k + 1} pictures looked at")
        sys.exit(0)
    if (k + 1) % 50 == 0:
        say(f"{k + 1} pictures, {n_turns} turns, {secs / 60:.0f} minutes of speech; last: {recent}")
say(f"CDS SYNTH DONE: {n_turns} turns, {secs / 3600:.2f} hours")
