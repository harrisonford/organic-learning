"""A developing brain raised on talk about pictures: the caregiver's short turns (synthetic household voices,
experiments/world/cds_synth.py) and spoken captions by many people, each with its picture in view; sight bound to its
sound areas by outstars (2026-11-30 18:39; docs/SCALE.md 18:33; organic/develop.py StretchPath and SightLinks).

The stream: utterances one after another, a caregiver's turn with probability MIX, else a caption (train split, every
speaker but the strangers), the picture of each in view while it is said; a caregiver's episode (three turns about one
picture) is kept together. Nothing else is taught. Exams, read only, every CHECK hours: looking while listening on
strangers' words inside their own captions with two held-out photographs (as experiments/develop_outstar_probe.py),
from area 1's and area 2's outstars.

    SIZES=4096,4096,4096,4096 GAIN_UP=150 MIX=0.75 HOURS=8 CHECK=1 TAG=named_4096_s0 python experiments/develop_named_life.py
"""
import json, os, pickle, sys, time
import numpy as np
sys.path.insert(0, os.getcwd())
from organic.develop import SightLinks, StretchPath, backend, to_host  # noqa: E402

E = os.environ.get
SIZES = tuple(int(x) for x in E("SIZES", "4096,4096,4096,4096").split(","))
FAN, HOURS, CHECK, SEED, HOLD = int(E("FAN", 128)), float(E("HOURS", 8)), float(E("CHECK", 1)), int(E("SEED", 0)), int(E("HOLD", 3000))
GAIN_UP, MIX, TAG, TOKENS = float(E("GAIN_UP", 150)) or None, float(E("MIX", 0.75)), E("TAG", "named"), int(E("TOKENS", 1200))
GATE_LINKS = E("GATE_LINKS", "0") == "1"
# (00:32) nights: every NIGHT hours of life, the sight links are scaled down (synaptic downscaling in sleep: synapses
# about 18% smaller after sleep, de Vivo et al. 2017; Tononi & Cirelli 2014) and the stretch's episodes with a picture
# are replayed through the sound path as it is now (no learning in it), their pairings added again (systems
# consolidation by replay). Without it the life-long averages fell to zero as the sound codes moved (SCALE.md 23:31).
NIGHT, DOWN = float(E("NIGHT", 0)), float(E("DOWN", 0.82))
# (05:09) PER_VIEW: one view, one unit of plasticity (SCALE.md 05:09): the pairings made while a picture is in view (a
# caregiver's episode, a caption, a word alone) are summed and normalised to one unit before they are added
PER_VIEW = E("PER_VIEW", "0") == "1"  # (20:56) sight links weighted by the sound area's maturity
WORDS = float(E("WORDS", 0.0))  # (19:15) share of utterances that are a raising speaker's single word, heard alone with its photograph
C = 10
xp = backend(E("GPU", "1") == "1")
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:7.0f}s]", *a, flush=True)  # noqa: E731
rng = np.random.default_rng(SEED)
D = os.path.expanduser("~/datasets/spokencoco")
grams = np.memmap(os.path.join(D, "cochlea_64.f16"), np.float16, "r").reshape(-1, 64)
ids = json.load(open(os.path.expanduser("~/datasets/coco_thumbs/train2017_ids.json")))
row_of = {i: r for r, i in enumerate(ids)}
eye = np.memmap(f"out/cache/eye_codes_s{int(E('EYE_SEED', 0))}.f16", np.float16, "r", shape=(len(ids), 4096))  # (06:37) the frozen eye is seed 0's for every brain
words = [json.loads(l) for i, l in enumerate(open(os.path.join(D, "words", "index.jsonl"))) if i < 24016]
strangers = {w["speaker"] for w in words if w["role"] == "stranger"}
need = {w["uttid"] for w in words if w["role"] == "stranger"}
held = set(int(i) for i in np.random.default_rng(0).choice(ids, HOLD, replace=False))  # (06:37) the same exam photographs for every seed (the caregiver's talk avoided them)
caps, at, said = [], {}, {}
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
S = os.path.expanduser("~/datasets/cds_synth")
cds_rows = np.memmap(os.path.join(S, "cochlea_64.f16"), np.float16, "r").reshape(-1, 64)
turns = [json.loads(l) for l in open(os.path.join(S, "index.jsonl"))]
turns = [t for t in turns if t["start"] + t["rows"] <= len(cds_rows)]
episodes = []
for t in turns:
    if episodes and episodes[-1][0]["picture"] == t["picture"]:
        episodes[-1].append(t)
    else:
        episodes.append([t])
starts = {}
for l in open(os.path.join(D, "cochlea.jsonl")):
    if '"uttid"' in l:
        u = json.loads(l)
        starts[u["uttid"]] = u["start"]
alone = [w for w in words if w["role"] == "train" and w["uttid"] in starts and w["image"] in row_of and w["image"] not in held]
alone = [alone[i] for i in np.random.default_rng(SEED + 4).permutation(len(alone))]
QUIET = np.zeros((30, 64), np.float32) + np.asarray(grams[starts[alone[0]["uttid"]]], np.float32)  # 0.3 s of a caption's first frame
say(f"{len(alone):,} single words of the raising speakers; WORDS {WORDS}")
say(f"{len(caps):,} captions; {len(turns):,} caregiver's turns in {len(episodes):,} episodes ({sum(t['rows'] for t in turns) / 360000:.1f} hours); "
    f"MIX {MIX}; sizes {SIZES}; gain up {GAIN_UP}")
onoff = lambda v: (lambda x: x / (np.linalg.norm(x, axis=-1, keepdims=True) + 1e-8))(np.concatenate([np.maximum(v, 0), np.maximum(-v, 0)], -1))  # noqa: E731

brain = StretchPath(sizes=SIZES, fan=FAN, seed=SEED, gain_up=GAIN_UP, xp=xp)
links = [SightLinks(SIZES[0], xp=xp), SightLinks(SIZES[1], xp=xp)]

# the exam's words and photographs
by_word = {}
for w in words:
    if w["role"] == "stranger" and w["uttid"] in at:
        by_word.setdefault(w["word"], []).append(w)
toks = [t for ws in by_word.values() if len(ws) >= 8 for t in ws]
toks = [toks[i] for i in sorted(np.random.default_rng(0).choice(len(toks), min(TOKENS, len(toks)), replace=False))]
r2 = np.random.default_rng(1)
exam_items = []
for t in toks:
    yes = [i for i in held if t["word"] in said[i]]
    no = [i for i in held if t["word"] not in said[i]]
    if yes and no:
        exam_items.append((t, row_of[yes[int(r2.integers(len(yes)))]], row_of[no[int(r2.integers(len(no)))]]))


def exam():
    mean0 = brain.mean.copy()
    hits, per, E1, E2 = {1: [], 2: []}, {}, [], []
    for t, tgt, dis in exam_items:
        s0, n = at[t["uttid"]]
        a, b = s0 + int(round(t["start"] * 100)), s0 + int(round(t["end"] * 100))
        L = max(3, b - a)
        pre = min(a - s0, 150) // C * C
        m = -(-(pre + L + 20) // C) * C
        fr = np.asarray(grams[a - pre: min(a - pre + m, s0 + n)], np.float32)
        if len(fr) < m:
            fr = np.concatenate([fr, np.repeat(fr[-1:], m - len(fr), 0)])
        brain.front.now[:] = 0
        brain.front.ring[:] = 0
        brain.mean[:] = mean0
        brain.reset()
        a1, a2 = xp.zeros(SIZES[0], xp.float32), xp.zeros(SIZES[1], xp.float32)
        for c in range(0, m, C):
            A1, closed = brain.step(fr[c: c + C], learning=False)
            lo, hi = max(0, pre - c), min(C, pre + L - c)
            if hi > lo:
                a1 += A1[lo:hi].sum(0)
            for ev in closed:
                if pre <= ev[0] < pre + L:
                    a2 += ev[1]
        E1.append(to_host(links[0].expected(a1)))
        E2.append(to_host(links[1].expected(a2)))
    # (18:42) each word's own sight brought to mind, and, as the control, another word's (a sight that is the same
    # whatever is heard can still favour the photographs that name things over the distractors: the difference is the
    # binding)
    shuf = {1: [], 2: []}
    perms = [np.random.default_rng(5 + q).permutation(len(exam_items)) for q in range(5)]  # (02:32) five other words, averaged
    for k, (t, tgt, dis) in enumerate(exam_items):
        tv, dv = onoff(np.asarray(eye[tgt], np.float32)), onoff(np.asarray(eye[dis], np.float32))
        for lvl, Es in ((1, E1), (2, E2)):
            mv = to_host(links[lvl - 1].mean)
            e = Es[k]
            x, y = float(e @ (tv - mv)), float(e @ (dv - mv))
            hits[lvl].append(1.0 if x > y else 0.5 if x == y else 0.0)
            cs = []
            for perm in perms:
                j = next((int(z) for z in perm[k:].tolist() + perm[:k].tolist() if exam_items[z][0]["word"] != t["word"]), k)
                x, y = float(Es[j] @ (tv - mv)), float(Es[j] @ (dv - mv))
                cs.append(1.0 if x > y else 0.5 if x == y else 0.0)
            shuf[lvl].append(float(np.mean(cs)))
        per.setdefault(t["word"], []).append(hits[2][-1])
    brain.mean[:] = mean0
    brain.reset()
    return float(np.mean(hits[1])), float(np.mean(hits[2])), {w: round(float(np.mean(v)), 2) for w, v in per.items()}, float(np.mean(shuf[1])), float(np.mean(shuf[2]))


os.makedirs("out/develop", exist_ok=True)
out = open(f"out/bench/develop_{TAG}.jsonl", "a")


def check(hours, speed, heard):
    l1, l2, per, s1, s2 = exam()
    rec = {"tag": TAG, "hours": round(hours, 3), "sizes": SIZES, "gain_up": GAIN_UP, "mix": MIX, "seed": SEED, "lwl_area1": round(l1, 4),
           "lwl_area2": round(l2, 4), "lwl_other_word_area1": round(s1, 4), "lwl_other_word_area2": round(s2, 4), "lwl_per_word": per, "heard": heard, "moments_per_s": round(speed, 1), "areas": [a.state() for a in brain.areas]}
    out.write(json.dumps(rec) + "\n")
    out.flush()
    best = sorted(per.items(), key=lambda kv: -kv[1])
    say(f"{hours:.2f} h: looking while listening from area 1 {l1:.3f}, area 2 {l2:.3f}; with another word's sight {s1:.3f}, {s2:.3f} (the control); heard {heard}; "
        f"best {best[:4]}; {speed / 100:.2f} x the clock")


check(0.0, 0.0, {})
moments, next_check, ci, ei = 0, CHECK, 0, 0
heard = {"caregiver_turns": 0, "captions": 0, "single_words": 0, "nights": 0}
day, next_night = [], NIGHT
wi = 0
tw, mw = time.time(), 0
pick = np.random.default_rng(SEED + 1)
while moments < HOURS * 360000:
    roll = pick.random()
    if roll < WORDS and wi < len(alone):
        w = alone[wi]
        wi += 1
        a, b = starts[w["uttid"]] + int(round(w["start"] * 100)), starts[w["uttid"]] + int(round(w["end"] * 100))
        utts = [(np.concatenate([QUIET, np.asarray(grams[a:b], np.float32), QUIET]), row_of[w["image"]])]
        heard["single_words"] += 1
    elif ei < len(episodes) and roll < WORDS + MIX * (1 - WORDS):
        utts = [(np.asarray(cds_rows[t["start"]: t["start"] + t["rows"]], np.float32), t["eye_row"]) for t in episodes[ei]]
        ei += 1
        heard["caregiver_turns"] += len(utts)
    else:
        s0, n, r = caps[ci % len(caps)]
        ci += 1
        utts = [(np.asarray(grams[s0: s0 + n], np.float32), r)]
        heard["captions"] += 1
    if NIGHT:
        day += [(fr, r) for fr, r in utts]
    u1, u2 = xp.zeros(SIZES[0], xp.float32), xp.zeros(SIZES[1], xp.float32)
    for fr, r in utts:
        v = xp.asarray(onoff(np.asarray(eye[r], np.float32)))
        fr = fr[: len(fr) - len(fr) % C]
        for c in range(0, len(fr), C):
            A1, closed = brain.step(fr[c: c + C])
            if PER_VIEW:
                u1 += A1.sum(0)
                for ev in closed:
                    u2 += ev[1]
                continue
            links[0].learn(A1.sum(0), v, plastic=brain.areas[0].recent_mature if GATE_LINKS else 1.0)
            for ev in closed:
                links[1].learn(ev[1], v, plastic=brain.areas[1].recent_mature if GATE_LINKS else 1.0)
        moments += len(fr)
    if PER_VIEW:  # one picture in view for the whole episode: its one unit, shared by what was heard
        links[0].learn(u1 / (u1.sum() + 1e-8), v, plastic=brain.areas[0].recent_mature if GATE_LINKS else 1.0)
        links[1].learn(u2 / (u2.sum() + 1e-8), v, plastic=brain.areas[1].recent_mature if GATE_LINKS else 1.0)
    if NIGHT and moments >= next_night * 360000:  # a night: downscale, then replay the day through today's code
        for L in links:
            L.S *= DOWN
            L.c *= DOWN
        mean0 = brain.mean.copy()
        for fr, r in day:
            v = xp.asarray(onoff(np.asarray(eye[r], np.float32)))
            fr = fr[: len(fr) - len(fr) % C]
            brain.front.now[:] = 0
            brain.front.ring[:] = 0
            brain.reset()
            for c in range(0, len(fr), C):
                A1, closed = brain.step(fr[c: c + C], learning=False)
                links[0].learn(A1.sum(0), v)
                for ev in closed:
                    links[1].learn(ev[1], v)
        brain.mean[:] = mean0
        brain.reset()
        heard["nights"] += 1
        say(f"night {heard['nights']}: {len(day)} episodes replayed, links scaled by {DOWN}")
        day, next_night = [], next_night + NIGHT
    if moments >= next_check * 360000:
        check(moments / 360000, (moments - mw) / (time.time() - tw), dict(heard))
        next_check += CHECK
        tw, mw = time.time(), moments
pickle.dump((brain, links), open(f"out/develop/{TAG}.pkl", "wb"))
say(f"END {TAG}: {moments / 360000:.2f} hours lived; {heard}")
