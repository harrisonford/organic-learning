"""The hand a raised brain would have grown by reading its childhood (2026-12-02 00:35; organic/hand.py;
docs/RESEARCH_KEYS.md).

The page's brain was raised before it had a hand that types key by key. Its childhood is known (experiments/
live_childhood.py DUMP_INDEX: each moment's text), and so is how its letters came: one after another as the caption was
spoken, a new line after it. This babbles the hand's keys first (the mirror map), then walks the first LEVEL moments
reading every byte with the rules `ByteHand.read` and `word_read` apply on the page, for the forms the brain has. Out: a
pickle the page's brain service takes (HAND) and the exams (experiments/typing_exam.py HAND). A short self-test follows:
each of some forms alone as the plan, typed key by key; strings it never read, given as read, copied; babble.

    LEVEL=40000 BRAIN=out/live_raised_many/brain_s0_level40000.pkl python experiments/hand_from_childhood.py
"""
import json, os, pickle, sys
import numpy as np
sys.path.insert(0, os.getcwd())
from organic.hand import ByteHand  # noqa: E402

E = os.environ.get
LIFE, LEVEL = E("LIFE_INDEX", "out/live_raised_many/life_index.jsonl"), int(E("LEVEL", 40000))
BRAIN, OUT = E("BRAIN", "out/live_raised_many/brain_s0_level40000.pkl"), E("OUT", "out/live/hand.pkl")
wf = pickle.load(open(BRAIN, "rb")).word_forms
hand = ByteHand(seed=0)
hand.babble_mirror(3000)
mirror_ok = np.mean([hand.mirror(c) == c for c in range(97, 123)])
words = 0
for i, l in enumerate(open(LIFE)):
    if i >= LEVEL:
        break
    text = (json.loads(l)["text"] or "").lower().encode("latin-1", "ignore") + b"\n"
    run = b""
    for ch in text:
        hand.read(ch)
        if ch in (10, 13, 32):
            k = wf.index.get(run.decode("latin-1")) if run else None
            if k is not None:
                hand.word_read(k, run.decode("latin-1"))
                words += 1
            run = b""
        else:
            run += bytes([ch])
# (00:34) practice on its own templates, the order's strength moved by how each attempt went (ByteHand.practice)
PRACTICE = int(E("PRACTICE", 3000))
if PRACTICE:
    tmpl = [(k, f) for f, k in wf.index.items() if k < len(hand.Pn) and hand.Pn[k] > 0]
    before_after = hand.practice(tmpl, attempts=PRACTICE)
    print(f"practice: typed right {before_after[0]:.2f} in the first tenth, {before_after[1]:.2f} in the last; the order's strength {hand.place_w:.2f} (started {np.log(0.3):.2f})", flush=True)
pickle.dump(hand, open(OUT, "wb"))


def type_out(**kw):
    hand.begin(**kw)
    out = ""
    while True:
        k = hand.next_key()
        if k is None:
            return out
        out += chr(k)


rng = np.random.default_rng(1)
sample = [wf.forms[int(k)] for k in rng.choice(len(wf.forms), 300, replace=False)]
typed = [(f, type_out(forms={wf.index[f]: 1.0})) for f in sample]
nonwords = ["hola", "perro", "gato", "kris", "mesa", "zorp", "blim", "quaxe"]
copies = [(w, type_out(read_bytes=w.encode())) for w in nonwords]
babble = [type_out() for _ in range(8)]
blend = [(a, b2, type_out(forms={wf.index[a]: 1.0, wf.index[b2]: 0.9})) for a, b2 in (("dog", "cat"), ("pizza", "plate"), ("banana", "bear"), ("train", "truck")) if a in wf.index and b2 in wf.index]
print(f"mirror: {mirror_ok:.2f} of the letters map to their key; {words} words read as forms in {LEVEL} moments; "
      f"a form alone typed right {np.mean([a == b for a, b in typed]):.3f} (n={len(typed)}); wrong ones: {[(a, b) for a, b in typed if a != b][:8]}; "
      f"copies of strings never read as forms: {copies}; blends: {blend}; babble: {babble}", flush=True)
