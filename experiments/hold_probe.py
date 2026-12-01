"""Does an area that reads itself hold a heard word after it ends? (2026-12-01 12:41; docs/RESEARCH_INNER_THOUGHT.md
candidate 1, its cheap test; organic/develop.py RecurrentArea.)

The sound: the cochlea front of organic/develop.py SoundPath (each band less its running mean, on and off lines, now
and 20/40/80 ms before, at unit length), given with its presence: how far the moment's log level stands above the
background's (the same adaptation to the background's statistics as the page's ear: organic/stream.py `bg_k`), 0 to 1.
One RecurrentArea of N units lives through FAMILIAR words (a set of 16 nouns) said alone by many raising speakers, each
followed by 2 s of the room, for HOURS (never a stranger, never the other nouns). Then, learning off, strangers say each
familiar noun and each of 16 novel nouns, alone, then 2 s of quiet: the area's activity in the window 0.5-2 s after the
word ends is read. Measured: how much of the area is still active then (held), and whether what it holds tells the word
(ABX across speakers on the window's summed activity, chance 0.5): familiar against novel, with recurrence (REC_GAIN=1)
and without (0), seed by SEED.

    N=2048 HOURS=0.5 REC_GAIN=1 python experiments/hold_probe.py
"""
import json, os, sys, time
import numpy as np
sys.path.insert(0, os.getcwd())
from organic.develop import RecurrentArea, Trace, backend, to_host  # noqa: E402

E = os.environ.get
N, HOURS, REC_GAIN, SEED = int(E("N", 2048)), float(E("HOURS", 0.5)), float(E("REC_GAIN", 1.0)), int(E("SEED", 0))
FAN = int(E("FAN", 64))
xp = backend(E("GPU", "1") == "1")
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
D = os.path.expanduser("~/datasets/spokencoco")
grams = np.memmap(os.path.join(D, "cochlea_64.f16"), np.float16, "r").reshape(-1, 64)
idx = [json.loads(l) for i, l in enumerate(open(os.path.join(D, "words", "index.jsonl"))) if i < 24016]
starts = {}
need = {w["uttid"] for w in idx}
for l in open(os.path.join(D, "cochlea.jsonl")):
    if '"uttid"' in l:
        u = json.loads(l)
        if u["uttid"] in need:
            starts[u["uttid"]] = u["start"]
idx = [w for w in idx if w["uttid"] in starts]
nouns = sorted({w["word"] for w in idx})
rng = np.random.default_rng(SEED)
order = list(rng.permutation(nouns))
FAMILIAR, NOVEL = order[:16], order[16:32]
quiet_frame = np.asarray(grams[starts[idx[0]["uttid"]]], np.float32)


def frames(w):
    a = starts[w["uttid"]] + int(round(w["start"] * 100))
    return np.asarray(grams[a: starts[w["uttid"]] + int(round(w["end"] * 100))], np.float32)


area = RecurrentArea(N, 8 * 64, fan=FAN, rec_gain=REC_GAIN, seed=SEED, xp=xp)
front = Trace(128, 0.01, 0.01, (0, 2, 4, 8), 1, xp)
st = {"mean": None, "bg_m": None, "bg_s": 0.1}


def hear(F, learning):
    """Frames through the front and the area, one moment at a time; the area's activity, (len, N)."""
    out = []
    for f in F:
        st["mean"] = f.copy() if st["mean"] is None else st["mean"] + 0.005 * (f - st["mean"])
        x = f - st["mean"]
        x = x / (np.linalg.norm(x) + 1e-8)
        s = to_host(front(xp.asarray(np.concatenate([np.maximum(x, 0), np.maximum(-x, 0)])[None], xp.float32)))[0]
        lv = float(np.log(max(float(f.sum()), 1e-6)))
        if st["bg_m"] is None:
            st["bg_m"] = lv
        if lv < st["bg_m"]:
            st["bg_m"] += 0.025 * (lv - st["bg_m"])
        if lv < st["bg_m"] + 3 * st["bg_s"]:
            st["bg_m"] += 0.005 * (lv - st["bg_m"])
            st["bg_s"] += 0.005 * (abs(lv - st["bg_m"]) * 1.2533 - st["bg_s"])
        p = float(np.clip((lv - st["bg_m"] - 2.5 * st["bg_s"]) / (2.5 * st["bg_s"] + 1e-6), 0, 1))
        out.append(to_host(area.step(xp.asarray(s[None], xp.float32), [p], learning=learning))[0])
    return np.array(out)


room = np.repeat(quiet_frame[None], 200, 0) * (1 + 0.02 * rng.standard_normal((200, 64))).astype(np.float32)
train = [w for w in idx if w["role"] == "train" and w["word"] in FAMILIAR]
heard, k = 0.0, 0
while heard < HOURS * 3600:
    w = train[int(rng.integers(len(train)))]
    F = frames(w)
    hear(np.concatenate([F, room]), True)
    heard += (len(F) + 200) / 100
    k += 1
    if k % 500 == 0:
        say(f"{heard / 3600:.2f} h, {k} words; links {area.synapses():,}")
say(f"lived {heard / 3600:.2f} h on {len(FAMILIAR)} nouns ({k} words); recurrence gain {REC_GAIN}")

test = [w for w in idx if w["role"] == "stranger"]
res = {}
for kind, words in (("familiar", FAMILIAR), ("novel", NOVEL)):
    toks = [w for w in test if w["word"] in words]
    toks = [toks[i] for i in rng.choice(len(toks), min(240, len(toks)), replace=False)]
    held, reps, labs, spk = [], [], [], []
    for w in toks:
        area.rtrace[:] = 0
        hear(room[:50], False)
        A = hear(np.concatenate([frames(w), room]), False)
        win = A[len(A) - 150:]  # 0.5-2 s after the word ends
        held.append(float((win.sum(1) > 0).mean()))
        reps.append(win.sum(0))
        labs.append(w["word"])
        spk.append(w["speaker"])
    R = np.array(reps)
    R = R / (np.linalg.norm(R, axis=1, keepdims=True) + 1e-8)
    labs, spk = np.array(labs), np.array(spk)
    err, n = 0.0, 0
    for a in range(len(R)):
        xs = np.nonzero((labs == labs[a]) & (spk != spk[a]))[0]
        bs = np.nonzero((labs != labs[a]) & (spk == spk[a]))[0]
        if not len(bs):
            bs = np.nonzero(labs != labs[a])[0]
        if len(xs) and len(bs):
            x, b2 = xs[rng.integers(len(xs))], bs[rng.integers(len(bs))]
            dax, dbx = 1 - R[a] @ R[x], 1 - R[b2] @ R[x]
            err += (dax > dbx) + 0.5 * (dax == dbx)
            n += 1
    res[kind] = (np.mean(held), err / max(1, n))
say(f"REC_GAIN {REC_GAIN}, N {N}: after the word (0.5-2 s), share of moments with activity: familiar {res['familiar'][0]:.2f}, "
    f"novel {res['novel'][0]:.2f}; ABX error of what is held: familiar {res['familiar'][1]:.3f}, novel {res['novel'][1]:.3f} (chance 0.5)")
open("out/bench/hold_probe.jsonl", "a").write(json.dumps({"rec_gain": REC_GAIN, "n": N, "hours": HOURS, "seed": SEED, "held_familiar": res["familiar"][0],
                                                          "held_novel": res["novel"][0], "abx_familiar": res["familiar"][1], "abx_novel": res["novel"][1]}) + "\n")
