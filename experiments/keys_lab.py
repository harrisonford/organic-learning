"""A word out through the keys: can ordered links steered by sight type the name of a thing? (2026-11-29 04:06;
docs/VISION.md 04:04, 04:06; docs/RESEARCH_SEQUENCES.md. A bench and an observation; nothing of it is in the brain.)

The brain's letters go in as runs that cannot be read back, and it has no way to put a word out. This bench asks
what the smallest organic way out would give, before any of it is built: from the childhood the hosted brain had
(reader 2's captions as typed letters, each with its photograph in view), in one pass, by Hebb's rule alone,

  order   from the run of letters just felt (the last one, two and three keys, as hashed units like the brain's
          letter runs) to the key that follows;
  sight   between a run of letters (two, three, four keys) and what the eye holds while it is typed: the link the
          brain already has from letters to sight, read the other way (which runs were felt with pictures like this).

To type: a race among the 27 keys, each driven by what the order links say follows and by how well the run it would
complete goes with what is in mind, each of the two relative to its own strongest and added (the eye's rule for
what stands out and what moves). The strongest key is typed; a space ends the word.

Read on photographs never seen: a photograph of one of ten things is put in mind; is the word typed the thing's
name; is it a word of that photograph's captions (the commonest thirty words aside); is it a word at all. And with
a word in mind by its letters (typed in, then what it brings to mind typed out). Beside each: order alone (nothing
in mind) and sight alone (no order).

    python experiments/keys_lab.py
"""
import json, os, pickle, sys, time, zlib
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

DIR = os.path.expanduser("~/datasets/spokencoco")
SEED, N, UNITS = int(os.environ.get("SEED", 0)), int(os.environ.get("N", 30)), int(os.environ.get("UNITS", 8192))
WORDS = "pizza,dog,cat,horse,bird,bed,tree,house,train,giraffe".split(",")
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
clean = lambda text: " " + "".join(ch for ch in text.lower() if ch in KEYS).strip() + " "  # noqa: E731
run = lambda s: zlib.crc32(s.encode()) % UNITS  # noqa: E731  a run of letters as a unit, as the brain hashes its runs

# --- one pass over the childhood
mean = codes.mean(0)
order = np.zeros((UNITS, 27), np.float32)   # from the run just felt to the key that follows
link = np.zeros((UNITS, codes.shape[1]), np.float32)  # a run and what the eye held while it was typed
seen = np.zeros(UNITS, np.float32)
vocab = {}
for c, u in enumerate(life_u):
    t, v = clean(u["text"]), codes[c] - mean
    for w in t.split():
        vocab[w] = vocab.get(w, 0) + 1
    for i in range(1, len(t)):
        k = KEYS.index(t[i])
        for n in (1, 2, 3):
            if i - n >= 0:
                order[run(t[i - n: i]), k] += 1
        for n in (2, 3, 4):
            if i - n + 1 >= 0:
                r = run(t[i - n + 1: i + 1])
                link[r] += v
                seen[r] += 1
link = unit(link / np.maximum(seen, 1)[:, None])
common = set(sorted(vocab, key=vocab.get, reverse=True)[:30])
say(f"the childhood read once: {len(life_u)} captions, {len(vocab)} different words; {int((seen > 0).sum())} of {UNITS} run units used")


def type_word(v=None, use_order=True, limit=14):
    """A word typed by the race: `v` what is in mind (a sight code less the mean, or None)."""
    text = " "
    q = unit(v) if v is not None else None
    while len(text) < limit:
        o, s = np.zeros(27, np.float32), np.zeros(27, np.float32)
        if use_order:
            for n in (1, 2, 3):
                if len(text) >= n:
                    row = order[run(text[-n:])]
                    if row.sum() > 0:
                        o += row / row.sum()
        if q is not None:
            for j, key in enumerate(KEYS):
                fit = [float(link[run((text + key)[-n:])] @ q) for n in (2, 3, 4) if len(text) + 1 >= n and seen[run((text + key)[-n:])] > 0]
                s[j] = max(np.mean(fit), 0.0) if fit else 0.0
        drive = (o / o.max() if o.max() > 0 else o) + (s / s.max() if s.max() > 0 else s)
        if drive.max() <= 0:
            break
        key = KEYS[int(np.argmax(drive))]
        if key == " ":
            break
        text += key
    return text.strip()


def in_mind_from_letters(word):
    """What typed letters bring to mind: the brain's letters-to-sight link, on these runs."""
    t = " " + word + " "
    rs = [run(t[i - n + 1: i + 1]) for i in range(1, len(t)) for n in (2, 3, 4) if i - n + 1 >= 0]
    rs = [r for r in rs if seen[r] > 0]
    return link[rs].mean(0) if rs else None


cortex = pickle.load(open("out/bench/cortex_ph_d_s0.pkl", "rb"))
row_of = {i: r for r, i in enumerate(json.load(open(os.path.expanduser("~/datasets/coco_thumbs/train2017_ids.json"))))}
thumbs = np.load(os.path.expanduser("~/datasets/coco_thumbs/train2017_64.npy"), mmap_mode="r")
say(f"with nothing in mind it types: '{type_word()}'")
rows, tot = [], {k: [] for k in ("name", "true", "word", "name, sight alone", "word, sight alone")}
for w in WORDS:
    us = [u for u in test_u if {w, w + "s"} & words_of[u["image"]]][:N]
    typed = []
    for u in us:
        v = cortex.whole(np.asarray(thumbs[row_of[u["image"]]]).astype(np.float32) / 255, 4).astype(np.float32) - mean
        out, alone = type_word(v), type_word(v, use_order=False)
        typed.append(out)
        tot["name"].append(out in (w, w + "s"))
        tot["true"].append(out in words_of[u["image"]] - common)
        tot["word"].append(out in vocab)
        tot["name, sight alone"].append(alone in (w, w + "s"))
        tot["word, sight alone"].append(alone in vocab)
    echo = type_word(in_mind_from_letters(w))
    top = sorted(set(typed), key=typed.count, reverse=True)[:5]
    say(f"{w:8s} {len(us):2d} photographs never seen -> typed: " + ", ".join(f"{x} ({typed.count(x)})" for x in top) + f" | '{w}' typed in, then typed back out of what it brings to mind: '{echo}'")
    rows.append(echo in (w, w + "s"))
say("A PHOTOGRAPH NEVER SEEN IN MIND, one word typed: " + "; ".join(f"{k}: {np.mean(v):.2f}" for k, v in tot.items()) + f" (n={len(tot['name'])})")
say(f"A WORD TYPED IN, and typed back out of what it brings to mind: the same word {np.mean(rows):.2f} (n={len(rows)})")
