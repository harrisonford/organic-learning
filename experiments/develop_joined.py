"""The developing sound path joined with what is in view: it lives through spoken captions with their photographs, and
is asked, as infants are, where a heard word takes its eye (2026-11-30; docs/SCALE.md section 9 step 5;
docs/CHILDHOOD_DATA.md section 3).

The life: SpokenCOCO's captions (train split, every speaker except the strangers), each with its photograph in view
while it is said (as the old eye codes it: out/cache/eye_codes_s0.f16, frozen; the developing eye is not built yet),
in a seeded order, through organic/develop.py's Joined, for HOURS of speech. HOLD photographs are kept out of the life
(every caption of them), for the exam.

Two measures, read only:
- **ABX across speakers** on each sound area and the front (as experiments/develop_life.py).
- **Looking while listening**: a stranger says a word alone (cut from a caption; never heard in the life); two held-out
  photographs, one whose captions name the word and one whose captions do not; the joining area's activity over the
  word (heard with nothing in view) brings a sight to mind through its own links (`Joined.expected_sight`); the eye goes
  to the photograph nearer to it (cosine). Chance 0.5. The check at birth (a brain that never lived) is the control
  for what the links' chance wiring alone does.

    SIZES=4096,4096,4096,4096 JOIN=16384 HOURS=2 CHECK=0.5 TAG=join4k python experiments/develop_joined.py

Out: out/bench/develop_<TAG>.jsonl, a line at each check; out/develop/<TAG>.pkl at the end.
"""
import json, os, pickle, sys, time
import numpy as np
sys.path.insert(0, os.getcwd())
from organic.develop import Joined, backend, to_host  # noqa: E402

E = os.environ.get
SIZES = tuple(int(x) for x in E("SIZES", "4096,4096,4096,4096").split(","))
JOIN, FAN, HOURS, CHECK, SEED = int(E("JOIN", 16384)), int(E("FAN", 128)), float(E("HOURS", 2)), float(E("CHECK", 0.5)), int(E("SEED", 0))
GPU, GATE, TAG, HOLD = E("GPU", "1") == "1", E("GATE", "1") == "1", E("TAG", "join"), int(E("HOLD", 3000))
TOKENS, ABX_N, MIN_TOK = int(E("TOKENS", 1200)), int(E("ABX_N", 6000)), int(E("MIN_TOK", 8))
C = 10
xp = backend(GPU)
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:7.0f}s]", *a, flush=True)  # noqa: E731
rng = np.random.default_rng(SEED)

D = os.path.expanduser("~/datasets/spokencoco")
grams = np.memmap(os.path.join(D, "cochlea_64.f16"), np.float16, "r").reshape(-1, 64)
ids = json.load(open(os.path.expanduser("~/datasets/coco_thumbs/train2017_ids.json")))
row_of = {i: r for r, i in enumerate(ids)}
eye = np.memmap(f"out/cache/eye_codes_s{SEED}.f16", np.float16, "r", shape=(len(ids), 4096))
words = [json.loads(l) for l in open(os.path.join(D, "words", "index.jsonl"))]
strangers = {w["speaker"] for w in words if w["role"] == "stranger"}
need = {w["uttid"] for w in words if w["role"] == "stranger"}
held = set(int(i) for i in rng.choice(ids, HOLD, replace=False))
caps, at, said = [], {}, {}  # training (start, rows, eye row); strangers' captions; what each held photo's captions say
for l in open(os.path.join(D, "cochlea.jsonl")):
    u = json.loads(l)
    if u["uttid"] in need:
        at[u["uttid"]] = (u["start"], u["rows"])
    if u["image"] in held:
        said.setdefault(u["image"], set()).update(u["text"].lower().split())
    elif u["split"] == "train" and u["speaker"] not in strangers and u["image"] in row_of:
        caps.append((u["start"], u["rows"], row_of[u["image"]]))
caps = np.array(caps, np.int64)
rng.shuffle(caps)
held = sorted(i for i in held if i in said)
say(f"{len(caps):,} training captions with their photographs ({caps[:, 1].sum() / 360000:.0f} hours); {len(held)} photographs held out; "
    f"sizes {SIZES}, joining {JOIN}, fan {FAN}, {'GPU' if GPU else 'CPU'}")

# ---- the exam's words and pictures
by_word = {}
for w in words:
    if w["role"] == "stranger" and w["uttid"] in at:
        by_word.setdefault(w["word"], []).append(w)
toks = [t for ws in by_word.values() if len(ws) >= MIN_TOK for t in ws]
if len(toks) > TOKENS:
    toks = [toks[i] for i in sorted(rng.choice(len(toks), TOKENS, replace=False))]
spans = []
for t in toks:
    s0, n = at[t["uttid"]]
    a, b = s0 + int(round(t["start"] * 100)), s0 + int(round(t["end"] * 100))
    spans.append((a, max(a + 3, b), s0 + n))
word_of = np.array([t["word"] for t in toks])
spk_of = np.array([t["speaker"] for t in toks])
r2 = np.random.default_rng(1)
trip = []
for _ in range(ABX_N * 20):
    if len(trip) >= ABX_N:
        break
    a = int(r2.integers(len(toks)))
    xs = np.nonzero((word_of == word_of[a]) & (spk_of != spk_of[a]))[0]
    bs = np.nonzero((word_of != word_of[a]) & (spk_of == spk_of[a]))[0]
    if len(xs) and len(bs):
        trip.append((a, int(r2.choice(bs)), int(r2.choice(xs))))
trip = np.array(trip)
pairs = []  # (token, target photo row, distractor photo row)
for k, w in enumerate(word_of):
    yes = [i for i in held if w in said[i]]
    no = [i for i in held if w not in said[i]]
    if yes and no:
        pairs.append((k, row_of[yes[int(r2.integers(len(yes)))]], row_of[no[int(r2.integers(len(no)))]]))
pairs = np.array(pairs)
codes = {r: np.asarray(eye[r], np.float32) for r in set(pairs[:, 1]) | set(pairs[:, 2])}
onoff = lambda v: (lambda x: x / (np.linalg.norm(x) + 1e-8))(np.concatenate([np.maximum(v, 0), np.maximum(-v, 0)]))  # noqa: E731
say(f"exam: {len(toks)} strangers' words ({len(set(word_of))} words, {len(set(spk_of))} speakers), {len(trip)} triplets, "
    f"{len(pairs)} looking-while-listening pairs")


def abx(R):  # on the GPU when there is one (an area of 65,536 units for 1,200 words is 315 MB)
    R = R / (xp.linalg.norm(R, axis=1, keepdims=True) + 1e-8)
    T, err = xp.asarray(trip), 0.0
    for i in range(0, len(T), 500):  # in parts: 6,000 triplets of an area of 65,536 units is 1.6 GB at once
        t = T[i: i + 500]
        dax = 1 - (R[t[:, 0]] * R[t[:, 2]]).sum(1)
        dbx = 1 - (R[t[:, 1]] * R[t[:, 2]]).sum(1)
        err += float(to_host(((dax > dbx) + 0.5 * (dax == dbx)).sum()))
    return err / len(T)


def exam(brain):
    sp = brain.sound
    reps = [xp.zeros((len(toks), sp.front.ring.shape[1] * len(sp.front.lags)), xp.float32)] + [xp.zeros((len(toks), a.n), xp.float32) for a in sp.areas]
    seen = np.zeros((len(toks), 2 * brain.sight_dim), np.float32)
    keep = sp.front.ring.copy(), sp.front.t
    for k, (a, b, end) in enumerate(spans):
        L = b - a
        m = -(-L // C) * C
        fr = np.asarray(grams[a: min(a + m, end)], np.float32)
        if len(fr) < m:
            fr = np.concatenate([fr, np.repeat(fr[-1:], m - len(fr), 0)])
        for tr in [sp.front] + sp.traces + [brain.top_trace]:
            tr.now[:] = 0
            tr.ring[:] = 0
        sums = [0.0] * (2 + len(sp.areas))
        for c in range(0, m, C):
            out = brain.step(fr[c: c + C], sight=None, learning=False)
            valid = min(C, L - c)
            if valid <= 0:
                break
            sums[0] = sums[0] + sp.last_front[:valid].sum(0)
            for i, A in enumerate(out):
                sums[i + 1] = sums[i + 1] + A[:valid].sum(0)
        for i in range(len(sp.areas) + 1):
            reps[i][k] = sums[i]
        seen[k] = to_host(brain.expected_sight(sums[-1]))
    sp.front.ring[:], sp.front.t = keep
    look = []
    for k, tgt, dis in pairs:
        e = seen[k] / (np.linalg.norm(seen[k]) + 1e-8)
        a, b = float(e @ onoff(codes[tgt])), float(e @ onoff(codes[dis]))
        look.append(1.0 if a > b else 0.5 if a == b else 0.0)
    per_word = {}
    for (k, _, _), v in zip(pairs, look):
        per_word.setdefault(word_of[k], []).append(v)
    return [abx(R) for R in reps], float(np.mean(look)), {w: round(float(np.mean(v)), 2) for w, v in per_word.items()}


brain = Joined(sizes=SIZES, join=JOIN, fan=FAN, seed=SEED, gate=GATE, xp=xp)
os.makedirs("out/develop", exist_ok=True)
out = open(f"out/bench/develop_{TAG}.jsonl", "a")


def check(hours, speed):
    e, lwl, per = exam(brain)
    rec = {"tag": TAG, "hours": round(hours, 3), "sizes": SIZES, "join": JOIN, "fan": FAN, "gate": GATE, "seed": SEED,
           "synapses": brain.synapses(), "abx_front": round(e[0], 4), "abx": [round(x, 4) for x in e[1:]], "lwl": round(lwl, 4),
           "lwl_per_word": per, "moments_per_s": round(speed, 1), "areas": [a.state() for a in brain.sound.areas + [brain.join]]}
    out.write(json.dumps(rec) + "\n")
    out.flush()
    best = sorted(per.items(), key=lambda kv: -kv[1])
    say(f"{hours:.2f} h: looking while listening {lwl:.3f} (chance 0.5; best {best[:4]}, worst {best[-3:]}); ABX front {e[0]:.3f}, "
        f"areas {' '.join(f'{x:.3f}' for x in e[1:])}; synapses {rec['synapses']:,}; {speed / 100:.2f} x the clock; "
        f"settled {[a.state()['settled share of activity'] for a in brain.sound.areas + [brain.join]]}")


check(0.0, 0.0)
moments, next_check, ci = 0, CHECK, 0
tw, mw = time.time(), 0
buf, view = np.zeros((0, 64), np.float32), []
while moments < HOURS * 360000:
    while len(buf) < C:
        s0, n, r = caps[ci % len(caps)]
        ci += 1
        buf = np.concatenate([buf, np.asarray(grams[s0: s0 + n], np.float32)])
        view += [r] * int(n)
    r = view[C - 1]  # the photograph in view at the chunk's end (captions follow one another; a chunk rarely spans two)
    brain.step(buf[:C], sight=np.asarray(eye[r], np.float32))
    buf, view = buf[C:], view[C:]
    moments += C
    if moments >= next_check * 360000:
        check(moments / 360000, (moments - mw) / (time.time() - tw))
        next_check += CHECK
        tw, mw = time.time(), moments
pickle.dump(brain, open(f"out/develop/{TAG}.pkl", "wb"))
say(f"END {TAG}: {moments / 360000:.2f} hours lived, {ci:,} captions")
