"""Sight bound to sound units by co-occurrence (outstars), on a lived sound path (2026-11-30 17:29; docs/SCALE.md 9).

The joining area binds nothing (lived captions heard again point to their own photograph 0.489, chance), though the
frozen eye allows 0.71 to a word perfectly bound to the mean sight of its things. The joining area's units are chosen
mostly by the picture (its dense lines carry most of the input) and keep few links to sound. Here the other local way:
each sound unit learns the mean of what is in view while it is active (an outstar, Grossberg; the old brain's
sound-to-sight link was this, dense). The sound path is a saved brain's, not changed; its captions are replayed with
their photographs, each active unit's sight sum grown by its activity. Then looking while listening on strangers'
words inside their captions: the sight brought to mind is the active units' mean sights weighted by activity, less the
mean of all sight; the eye goes to the photograph nearer to it. For area 1 (moments) and area 2 (stretches).

    TAG=jstretch_4096_s0 CAPTIONS=1500 python experiments/develop_outstar_probe.py
"""
import json, os, pickle, sys, time
import numpy as np
sys.path.insert(0, os.getcwd())
from organic.develop import JoinedStretch, to_host  # noqa: E402

E = os.environ.get
TAG, NCAP, SEED, HOLD = E("TAG", "jstretch_4096_s0"), int(E("CAPTIONS", 1500)), int(E("SEED", 0)), int(E("HOLD", 3000))
TOKENS = int(E("TOKENS", 1200))
SOURCE = E("SOURCE", "captions")
NORM = E("NORM", "0") == "1"  # (04:28) each view's pairings normalised to one unit, however long the talk during it  # (18:02) "words": the raising speakers' single words cut from their captions, each heard alone with its photograph
C = 10
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
brain = pickle.load(open(f"out/develop/{TAG}.pkl", "rb"))
brain = brain[0] if isinstance(brain, tuple) else brain  # (22:29) a named life saves (brain, sight links)
sp = brain.sound if isinstance(brain, JoinedStretch) else brain
xp = sp.xp
rng = np.random.default_rng(SEED)
D = os.path.expanduser("~/datasets/spokencoco")
grams = np.memmap(os.path.join(D, "cochlea_64.f16"), np.float16, "r").reshape(-1, 64)
ids = json.load(open(os.path.expanduser("~/datasets/coco_thumbs/train2017_ids.json")))
row_of = {i: r for r, i in enumerate(ids)}
eye = np.memmap(f"out/cache/eye_codes_s{SEED}.f16", np.float16, "r", shape=(len(ids), 4096))
words = [json.loads(l) for i, l in enumerate(open(os.path.join(D, "words", "index.jsonl"))) if i < 24016]
strangers = {w["speaker"] for w in words if w["role"] == "stranger"}
need = {w["uttid"] for w in words if w["role"] == "stranger"}
held = set(int(i) for i in rng.choice(ids, HOLD, replace=False))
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
onoff = lambda v: (lambda x: x / (np.linalg.norm(x, axis=-1, keepdims=True) + 1e-8))(np.concatenate([np.maximum(v, 0), np.maximum(-v, 0)], -1))  # noqa: E731

n1, n2 = sp.areas[0].n, sp.areas[1].n
S1 = xp.zeros((n1, 8192), xp.float32)
S2 = xp.zeros((n2, 8192), xp.float32)
c1, c2 = xp.zeros(n1, xp.float32), xp.zeros(n2, xp.float32)
mean_sight = np.zeros(8192, np.float32)
mean0 = sp.mean.copy()
if SOURCE == "words":  # single words alone (the caregivers' naming moments), each with its caption's photograph
    starts = {}
    for l in open(os.path.join(D, "cochlea.jsonl")):
        if '"uttid"' in l:
            u = json.loads(l)
            starts[u["uttid"]] = u["start"]
    alone = [w for w in words if w["role"] == "train" and w["uttid"] in starts and w["image"] in row_of and w["image"] not in held]
    alone = [alone[i] for i in np.random.default_rng(4).permutation(len(alone))[:NCAP]]
    quiet = np.repeat(np.asarray(grams[starts[alone[0]["uttid"]]: starts[alone[0]["uttid"]] + 1], np.float32), 30, 0)
    feed = []
    for w in alone:
        a = starts[w["uttid"]] + int(round(w["start"] * 100))
        b = starts[w["uttid"]] + int(round(w["end"] * 100))
        feed.append((np.concatenate([quiet, np.asarray(grams[a:b], np.float32), quiet]), row_of[w["image"]]))
else:
    feed = ((np.asarray(grams[s0: s0 + -(-int(n) // C) * C], np.float32), r) for s0, n, r in caps[:NCAP])
if SOURCE == "words" and int(E("WITH_CAPTIONS", 0)):  # (03:30) the life's mix: the single words and WITH_CAPTIONS captions, shuffled
    mixed = feed + [(np.asarray(grams[s0: s0 + -(-int(n) // C) * C], np.float32), r) for s0, n, r in caps[: int(E("WITH_CAPTIONS"))]]
    feed = [mixed[i] for i in np.random.default_rng(6).permutation(len(mixed))]
    NCAP = len(feed)
for fr, r in feed:  # the life's own first captions (or single words), with their photographs
    v = xp.asarray(onoff(np.asarray(eye[r], np.float32)))
    mean_sight += to_host(v) / NCAP
    sp.front.now[:] = 0
    sp.front.ring[:] = 0
    sp.mean[:] = mean0
    sp.reset()
    u1, u2 = xp.zeros(n1, xp.float32), xp.zeros(n2, xp.float32)
    for c in range(0, len(fr) - len(fr) % C, C):
        A1, closed = sp.step(fr[c: c + C], learning=False)
        u1 += A1.sum(0)
        for ev in closed:
            u2 += ev[1]
    if NORM:  # (04:28) one view, one unit of plasticity, shared by the sounds heard while it lasts
        u1, u2 = u1 / (u1.sum() + 1e-8), u2 / (u2.sum() + 1e-8)
    S1 += u1[:, None] * v[None, :]
    c1 += u1
    S2 += u2[:, None] * v[None, :]
    c2 += u2
say(f"outstars grown from {NCAP} {'single words' if SOURCE == 'words' else 'lived captions'}; units of area 1 ever active {float(to_host((c1 > 0).mean())):.2f}, of area 2 {float(to_host((c2 > 0).mean())):.2f}")
M1 = S1 / (c1[:, None] + 1e-6)
M2 = S2 / (c2[:, None] + 1e-6)
ms = xp.asarray(mean_sight)

# the exam: strangers' words inside their captions (as develop_exam.py MODE=context), two held-out photographs each
by_word = {}
for w in words:
    if w["role"] == "stranger" and w["uttid"] in at:
        by_word.setdefault(w["word"], []).append(w)
toks = [t for ws in by_word.values() if len(ws) >= 8 for t in ws]
toks = [toks[i] for i in sorted(np.random.default_rng(0).choice(len(toks), min(TOKENS, len(toks)), replace=False))]
r2 = np.random.default_rng(1)
hits = {1: [], 2: []}
per, items = {}, []
for t in toks:
    w = t["word"]
    yes = [i for i in held if w in said[i]]
    no = [i for i in held if w not in said[i]]
    if not yes or not no:
        continue
    tgt, dis = row_of[yes[int(r2.integers(len(yes)))]], row_of[no[int(r2.integers(len(no)))]]
    s0, n = at[t["uttid"]]
    a, b = s0 + int(round(t["start"] * 100)), s0 + int(round(t["end"] * 100))
    L = max(3, b - a)
    pre = min(a - s0, 150) // C * C
    m = -(-(pre + L + 20) // C) * C
    fr = np.asarray(grams[a - pre: min(a - pre + m, s0 + n)], np.float32)
    if len(fr) < m:
        fr = np.concatenate([fr, np.repeat(fr[-1:], m - len(fr), 0)])
    sp.front.now[:] = 0
    sp.front.ring[:] = 0
    sp.mean[:] = mean0
    sp.reset()
    a1s, a2s = xp.zeros(n1, xp.float32), xp.zeros(n2, xp.float32)
    for c in range(0, m, C):
        A1, closed = sp.step(fr[c: c + C], learning=False)
        lo, hi = max(0, pre - c), min(C, pre + L - c)
        if hi > lo:
            a1s += A1[lo:hi].sum(0)
        for ev in closed:
            if pre <= ev[0] < pre + L:
                a2s += ev[1]
    tv, dv = onoff(np.asarray(eye[tgt], np.float32)) - mean_sight, onoff(np.asarray(eye[dis], np.float32)) - mean_sight
    es = [to_host(aa @ M - aa.sum() * ms) for aa, M in ((a1s, M1), (a2s, M2))]
    items.append((w, tv, dv, es))
# (18:42) each word's own sight, and as the control another word's: a sight that is the same whatever is heard can still
# favour the photographs that name things; the difference is the binding
shuf = {1: [], 2: []}
perm = np.random.default_rng(5).permutation(len(items))
for k, (w, tv, dv, es) in enumerate(items):
    j = next((int(x) for x in perm[k:].tolist() + perm[:k].tolist() if items[x][0] != w), k)
    for lvl in (1, 2):
        for store, e in ((hits, es[lvl - 1]), (shuf, items[j][3][lvl - 1])):
            x, y = float(e @ tv), float(e @ dv)
            store[lvl].append(1.0 if x > y else 0.5 if x == y else 0.0)
    per.setdefault(w, []).append(hits[2][-1])
say(f"{TAG}: looking while listening by outstars, strangers' words in their captions: area 1 {np.mean(hits[1]):.3f}, area 2 {np.mean(hits[2]):.3f}; "
    f"with another word's sight (the control) {np.mean(shuf[1]):.3f}, {np.mean(shuf[2]):.3f} "
    f"(chance 0.5; the frozen eye's ceiling for a perfectly bound word 0.71; {len(hits[1])} words)")
best = sorted(((w, np.mean(v)) for w, v in per.items()), key=lambda kv: -kv[1])
say("area 2 best", [(w, round(v, 2)) for w, v in best[:6]], "worst", [(w, round(v, 2)) for w, v in best[-4:]])
