"""A word out as ONE unit: can what is in mind choose a word whole, and the word then play out its keys?
(2026-11-29 09:10; docs/VISION.md 04:04, 04:07, 09:10; docs/RESEARCH_SEQUENCES.md: chunks, competitive queuing.
A bench and an observation; nothing of it is in the brain.)

experiments/keys_lab.py let what is in mind steer a chain of keys key by key: it typed real words, and mostly "a"
(the name of the thing 0.04). The survey's account: what is in mind does not compete with order key by key, it
chooses a chunk (a run of keys that recurs between spaces, one unit), and the chunk then plays its keys out in
order. Here, from the hosted brain's childhood read once as typed letters with each photograph in view:

  chunks    a run of keys between two spaces becomes a unit the second time it is met (formed by use; met once it
            is nothing yet); the keys it is made of, in order, are its own (what it plays out)
  sight     each chunk's link to what the eye holds while it is typed, by Hebb's rule, less the running mean of
            what the eye holds; read as each chunk's own link over its own use (as the brain's `recall_each`)

To answer: whatever is in mind excites each chunk by how well its own link matches; the most excited plays its
keys out. Read, as in keys_lab, on photographs never seen (ten things), and on typed questions ("do you like
pizza", "where is the dog"): what comes to mind is what the question's letter runs bring up (the link from runs
of letters to sight, as the brain has it), and one word is answered. Beside each: chance, and the chain of
keys_lab on the same items.

    python experiments/chunk_lab.py
"""
import json, os, pickle, sys, time, zlib
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

DIR = os.path.expanduser("~/datasets/spokencoco")
N, UNITS, MIN_USE = int(os.environ.get("N", 30)), 8192, int(os.environ.get("MIN_USE", 1))
WORDS = "pizza,dog,cat,horse,bird,bed,tree,house,train,giraffe".split(",")
QUESTIONS = ["do you like {}", "where is the {}", "can you say {}", "is that a {}"]
KEYS = " abcdefghijklmnopqrstuvwxyz"
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
unit = lambda X: X / (np.linalg.norm(X, axis=-1, keepdims=True) + 1e-8)  # noqa: E731

rng = np.random.default_rng(0)  # the childhood as experiments/live_childhood.py chose it
utts = [u for u in map(json.loads, open(os.path.join(DIR, "cochlea.jsonl"))) if u["split"] == "train" and u["rows"] >= 50]
count, words_of = {}, {}
for u in utts:
    count[u["speaker"]] = count.get(u["speaker"], 0) + 1
    words_of.setdefault(u["image"], set()).update(u["text"].lower().split())
who = sorted(count, key=count.get, reverse=True)[1]
by_image = {}
for u in utts:
    if u["speaker"] == who:
        by_image.setdefault(u["image"], []).append(u)
images = sorted(by_image)
images = [images[i] for i in rng.permutation(len(images))]
test_u = [by_image[i][int(rng.integers(len(by_image[i])))] for i in images[:1000]]
life_u = [by_image[i][int(rng.integers(len(by_image[i])))] for i in images[1000:]]
codes = np.load("out/live_raised/childhood.npz")["codes"].astype(np.float32)
life_u = life_u[: len(codes)]
CODE = os.environ.get("CODE", "eye")
# (2026-11-29 11:08) CODE=deep: what the eye holds is the four-stage eye's code (experiments/eye_stack_probe.py: S1 as
# 4 x 4, S3 as 2 x 2, S4 whole, each at unit length, together through a decorrelation settled on the childhood's
# photographs, as the eye's relay), in place of the one-stage eye's. Worked out once and kept.
if CODE == "deep":
    deep_cache = "out/bench/chunk_lab_deep_codes.npz"
    thumbs_ = np.load(os.path.expanduser("~/datasets/coco_thumbs/train2017_64.npy"), mmap_mode="r")
    rowmap = {i: r for r, i in enumerate(json.load(open(os.path.expanduser("~/datasets/coco_thumbs/train2017_ids.json"))))}
    if os.path.exists(deep_cache):
        zc = np.load(deep_cache)
        deep_life, deep_of = zc["life"], dict(zip(zc["test_ids"].tolist(), zc["test"]))
    else:
        import importlib.util, __main__
        spec = importlib.util.spec_from_file_location("stack", os.path.join(os.path.dirname(__file__), "eye_stack_probe.py"))
        srcs = open(spec.origin).read().split("# --- pictures to develop on")[0]
        SK = {"__file__": spec.origin, "__name__": "stack"}
        exec(compile(srcs, "eye_stack_probe", "exec"), SK)
        __main__.Stage = SK["Stage"]
        SK["stages"][:] = pickle.load(open("out/bench/eye_stack_dev_s0.pkl", "rb"))

        def gc(m, grid):
            h, w, c = m.shape
            gh, gw = h // grid, w // grid
            q = m[: gh * grid, : gw * grid].reshape(grid, gh, grid, gw, c).mean(axis=(1, 3)).ravel()
            return q / (np.linalg.norm(q) + 1e-8)

        def deep(image):
            ms = SK["maps_of"](np.asarray(thumbs_[rowmap[image]], np.float32) / 255)
            return np.concatenate([gc(ms[0], 4), gc(ms[2], 2), gc(ms[3], 1)]).astype(np.float32)

        deep_life = np.stack([deep(u["image"]) for u in life_u])
        test_ids = sorted({u["image"] for u in test_u})
        deep_test = np.stack([deep(i) for i in test_ids])
        np.savez(deep_cache, life=deep_life, test=deep_test, test_ids=np.array(test_ids))
        deep_of = dict(zip(test_ids, deep_test))
    from organic.cortex2 import Relay
    relay_ = Relay(0.002).settle(deep_life)
    codes = np.stack([relay_(x) for x in deep_life]).astype(np.float32)
clean = lambda text: " " + "".join(ch for ch in text.lower() if ch in KEYS).strip() + " "  # noqa: E731
run = lambda s: zlib.crc32(s.encode()) % UNITS  # noqa: E731

# (2026-11-29 11:26) SIGHT=look: what the eye holds while a caption is heard is not the photograph whole but what the
# eye LOOKS at: the LOOKS places of the nine (organic/stream.py `places`: windows of half the view) that stand out most,
# each enlarged to the eye's 64 pixels and coded by the one-stage eye, their codes averaged (as the trace of a few
# fixations would hold them). The same for a photograph never seen. The childhood gave the eye photographs whole.
SIGHT, LOOKS = os.environ.get("SIGHT", "whole"), int(os.environ.get("LOOKS", 2))
if SIGHT == "look":
    from PIL import Image
    from organic.stream import places
    eye_cortex = pickle.load(open("out/bench/cortex_ph_d_s0.pkl", "rb"))
    th_ = np.load(os.path.expanduser("~/datasets/coco_thumbs/train2017_64.npy"), mmap_mode="r")
    rm_ = {i: r for r, i in enumerate(json.load(open(os.path.expanduser("~/datasets/coco_thumbs/train2017_ids.json"))))}

    def looked(image):
        img = np.asarray(th_[rm_[image]], np.float32) / 255
        ps = sorted(places(img), key=lambda p: -p[2])[:LOOKS]
        ws = [np.asarray(Image.fromarray((img[r: r + 32, c: c + 32] * 255).astype(np.uint8)).resize((64, 64), Image.BILINEAR), np.float32) / 255 for r, c, _ in ps]
        return np.mean([eye_cortex.whole(w, 4) for w in ws], axis=0).astype(np.float32)

    look_cache = f"out/bench/chunk_lab_look{LOOKS}_codes.npz"
    if os.path.exists(look_cache):
        zl = np.load(look_cache)
        codes, look_of = zl["life"], dict(zip(zl["test_ids"].tolist(), zl["test"]))
    else:
        codes = np.stack([looked(u["image"]) for u in life_u])
        tids = sorted({u["image"] for u in test_u})
        look_of = dict(zip(tids, [looked(i) for i in tids]))
        np.savez(look_cache, life=codes, test=np.stack([look_of[i] for i in tids]), test_ids=np.array(tids))

# --- one pass: chunks formed by use, each chunk's link to sight; the letter runs' link to sight (as the brain has it)
met, chunk_of, links, uses = {}, {}, [], []
run_link, run_seen = np.zeros((UNITS, codes.shape[1]), np.float32), np.zeros(UNITS, np.float32)
order = np.zeros((UNITS, 27), np.float32)  # (09:14) from the run just felt to the key that follows, as in keys_lab
mean, seen_n = np.zeros(codes.shape[1], np.float64), 0
for c, u in enumerate(life_u):
    seen_n += 1
    mean += (codes[c] - mean) / seen_n
    v = codes[c]  # (09:12) raw, as the brain's links hold them; the mean of all sight is taken off when it is read
    t = clean(u["text"])
    for w in t.split():
        met[w] = met.get(w, 0) + 1
        if w not in chunk_of and met[w] >= 2:  # a run between spaces becomes a unit the second time it is met
            chunk_of[w] = len(links)
            links.append(np.zeros(codes.shape[1], np.float32))
            uses.append(0)
        if w in chunk_of:
            k = chunk_of[w]
            links[k] += v
            uses[k] += 1
    for i in range(1, len(t)):
        for n in (1, 2, 3):
            if i - n >= 0:
                order[run(t[i - n: i]), KEYS.index(t[i])] += 1
        for n in (2, 3, 4):
            if i - n + 1 >= 0:
                r = run(t[i - n + 1: i + 1])
                run_link[r] += v
                run_seen[r] += 1
uses = np.array(uses)
M = mean.astype(np.float32)
# (09:12) three readings of the same links, as the brain has two of them (organic/stream.py `recall`): each chunk's
# own average less the mean of all sight (`recall_each`); its sum less as much mean (the summed Hebbian link); and
# the sum over the square root of its uses (a match weighed against the noise of so many uses). At 09:08 each own
# average was set to unit length, which made the near-mean links of "a" and "the" point anywhere at full strength.
S = np.stack(links) - uses[:, None] * M[None, :]
READ = {"own average": S / np.maximum(uses, 1)[:, None], "sum": S, "sum / sqrt(uses)": S / np.sqrt(np.maximum(uses, 1))[:, None]}
L = READ[os.environ.get("READING", "sum / sqrt(uses)")]
word_of = {k: w for w, k in chunk_of.items()}
common = set(sorted(met, key=met.get, reverse=True)[:30])
say(f"the childhood read once: {len(life_u)} captions; {len(chunk_of)} chunks formed (runs between spaces met twice or more) of {len(met)} met")


def answer(v, min_use=MIN_USE):
    """The chunk most excited by what is in mind (each chunk's own link), among chunks used at least `min_use` times."""
    if v is None:
        return None
    s = L @ unit(v)
    s[uses < min_use] = -np.inf
    return word_of[int(np.argmax(s))]


def from_letters(text):
    """What typed letters bring to mind, as the brain's letters do: the runs' summed links over their summed time,
    less the mean of all sight."""
    t = " " + text + " "
    rs = [run(t[i - n + 1: i + 1]) for i in range(1, len(t)) for n in (2, 3, 4) if i - n + 1 >= 0]
    rs = [r for r in rs if run_seen[r] > 0]
    if not rs:
        return None
    if os.environ.get("SURPRISE", "0") == "0":
        return run_link[rs].sum(0) / run_seen[rs].sum() - M
    # (09:14) SURPRISE=1: each key's runs bring to mind in proportion to how unexpected the key was after the keys before
    # it (by the order links: one less the share of what followed those keys that was this key, at the best-known of
    # one, two or three keys back). What was expected ("the" after "is ", a space after "the") brings little.
    num, den = np.zeros(run_link.shape[1], np.float64), 0.0
    for i in range(1, len(t)):
        k = KEYS.index(t[i])
        p_ = [order[run(t[i - n: i]), k] / order[run(t[i - n: i])].sum() for n in (3, 2, 1) if i - n >= 0 and order[run(t[i - n: i])].sum() > 0]
        w = 1.0 - (p_[0] if p_ else 0.0)
        for n in (2, 3, 4):
            if i - n + 1 >= 0 and run_seen[run(t[i - n + 1: i + 1])] > 0:
                r = run(t[i - n + 1: i + 1])
                num += w * run_link[r]
                den += w * run_seen[r]
    return num / max(den, 1e-8) - M if den > 0 else None


cortex = pickle.load(open("out/bench/cortex_ph_d_s0.pkl", "rb"))
row_of = {i: r for r, i in enumerate(json.load(open(os.path.expanduser("~/datasets/coco_thumbs/train2017_ids.json"))))}
thumbs = np.load(os.path.expanduser("~/datasets/coco_thumbs/train2017_64.npy"), mmap_mode="r")
tot = {m: {"name": [], "true": []} for m in (1, 5, 20)}
for w in WORDS:
    us = [u for u in test_u if {w, w + "s"} & words_of[u["image"]]][:N]
    got = {m: [] for m in tot}
    for u in us:
        v = (look_of[u["image"]] if SIGHT == "look" else relay_(deep_of[u["image"]]) if CODE == "deep" else cortex.whole(np.asarray(thumbs[row_of[u["image"]]]).astype(np.float32) / 255, 4)).astype(np.float32) - M
        for m in tot:
            a = answer(v, m)
            got[m].append(a)
            tot[m]["name"].append(a in (w, w + "s"))
            tot[m]["true"].append(a in words_of[u["image"]] - common)
    top = sorted(set(got[1]), key=got[1].count, reverse=True)[:5]
    asked = [answer(from_letters(q.format(w))) for q in QUESTIONS]
    say(f"{w:8s} {len(us):2d} photographs never seen -> answered: " + ", ".join(f"{x} ({got[1].count(x)})" for x in top) + f" | asked in words: {asked}")
for m, d in tot.items():
    say(f"A PHOTOGRAPH NEVER SEEN IN MIND (chunks used {m} times or more may answer): the thing's name {np.mean(d['name']):.2f}; a word of its captions (the commonest thirty aside) {np.mean(d['true']):.2f} (n={len(d['name'])})")
qs = [(w, answer(from_letters(q.format(w)))) for w in WORDS for q in QUESTIONS]
say(f"A TYPED QUESTION, one word answered: the thing asked about {np.mean([a in (w, w + 's') for w, a in qs]):.2f}; a word of the question other than it {np.mean([a in q.format(w).split() and a not in (w, w + 's') for (w, a), q in zip(qs, QUESTIONS * len(WORDS))]):.2f} (n={len(qs)})")
say("how much more alike the photographs of each thing are than photographs at chance (1: no more): " + ", ".join(f"{w} {np.linalg.norm(S[chunk_of[w]]) / np.sqrt(uses[chunk_of[w]]) / np.median(np.linalg.norm(codes[:500] - M, axis=1)):.2f}" for w in WORDS if w in chunk_of))
say(f"chance for the name: one chunk of {len(chunk_of)} (about {1 / len(chunk_of):.4f}); keys_lab's chain on unseen photographs: 0.04")
