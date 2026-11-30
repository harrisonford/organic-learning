"""Does a joined brain bind what it lived? (2026-11-30 17:27; docs/SCALE.md section 9.)

Looking while listening on strangers' words stays near chance (0.515 after four hours). This asks the easier question
first: captions the brain heard in its life, each with its photograph then; now heard again with nothing in view, the
whole caption: does the sight its joining area brings to mind point to that photograph rather than to another lived
caption's? If even this is at chance, the binding itself is not forming; if it is high, what fails is generalising to
new voices, new photographs or a word alone. Read only.

    TAG=jstretch_4096_s0 N=300 python experiments/develop_bind_probe.py
"""
import json, os, pickle, sys
import numpy as np
sys.path.insert(0, os.getcwd())
from organic.develop import to_host  # noqa: E402

E = os.environ.get
TAG, N, SEED, HOLD, LIVED = E("TAG", "jstretch_4096_s0"), int(E("N", 300)), int(E("SEED", 0)), int(E("HOLD", 3000)), int(E("LIVED", 3361))
C = 10
brain = pickle.load(open(f"out/develop/{TAG}.pkl", "rb"))
xp = brain.xp
rng = np.random.default_rng(SEED)
D = os.path.expanduser("~/datasets/spokencoco")
grams = np.memmap(os.path.join(D, "cochlea_64.f16"), np.float16, "r").reshape(-1, 64)
ids = json.load(open(os.path.expanduser("~/datasets/coco_thumbs/train2017_ids.json")))
row_of = {i: r for r, i in enumerate(ids)}
eye = np.memmap(f"out/cache/eye_codes_s{SEED}.f16", np.float16, "r", shape=(len(ids), 4096))
words = [json.loads(l) for i, l in enumerate(open(os.path.join(D, "words", "index.jsonl"))) if i < 24016]
strangers = {w["speaker"] for w in words if w["role"] == "stranger"}
held = set(int(i) for i in rng.choice(ids, HOLD, replace=False))  # the same draws as the life's script, in order
caps = []
for l in open(os.path.join(D, "cochlea.jsonl")):
    u = json.loads(l)
    if u["image"] not in held and u["split"] == "train" and u["speaker"] not in strangers and u["image"] in row_of:
        caps.append((u["start"], u["rows"], row_of[u["image"]]))
caps = np.array(caps, np.int64)
rng.shuffle(caps)
lived = caps[:LIVED]
pick = np.random.default_rng(2).choice(len(lived), N, replace=False)
onoff = lambda v: (lambda x: x / (np.linalg.norm(x) + 1e-8))(np.concatenate([np.maximum(v, 0), np.maximum(-v, 0)]))  # noqa: E731
sp = brain.sound
mean0 = sp.mean.copy()
seen = []
for k in pick:
    s0, n, r = lived[k]
    m = -(-int(n) // C) * C + 20
    fr = np.asarray(grams[s0: s0 + m], np.float32)
    sp.front.now[:] = 0
    sp.front.ring[:] = 0
    sp.mean[:] = mean0
    sp.reset()
    brain.run = []
    J = xp.zeros(brain.join.n, xp.float32)
    for c in range(0, len(fr) - len(fr) % C, C):
        for _, Jm in brain.step(fr[c: c + C], sight=None, learning=False)[2]:
            J += Jm
    e = to_host(brain.expected_sight(J))
    seen.append(e / (np.linalg.norm(e) + 1e-8))
hits = []
r2 = np.random.default_rng(3)
for i, k in enumerate(pick):
    own = onoff(np.asarray(eye[lived[k][2]], np.float32))
    for _ in range(5):
        other = onoff(np.asarray(eye[lived[pick[int(r2.integers(N))]][2]], np.float32))
        a, b = float(seen[i] @ own), float(seen[i] @ other)
        hits.append(1.0 if a > b else 0.5 if a == b else 0.0)
print(f"{TAG}: a lived caption heard again, its own photograph against another lived one: {np.mean(hits):.3f} (chance 0.5; {N} captions x 5)")
