"""The pace of keys a raised brain met in its childhood, measured as it would have measured it (2026-12-01 19:03; Kris:
"lo de escribir una tecla cada 0.15 s me parece muy fixed, que escriba a la velocidad que los subtítulos hablan las
personas que sea entrenado emergente y orgánico el tiempo de escritura").

A brain raised before `type` kept the pace of its keys (organic/stream.py, organic/word_forms.py `keep_time`) did not
keep it. Its childhood is known (experiments/live_childhood.py DUMP_INDEX: each moment's text and how long it was
heard), and so is how its letters came: spread evenly over the moment's rows, a new line after the last row
(live_childhood.py `hear`). This walks the first LEVEL moments and applies the same rules `type` applies (the running
mean of the log interval between keys inside a run; each form's duration from its first key to the key that ends it),
for the forms the brain has. Nothing else of the brain is touched; the result is a small file the page's brain service
reads (PACE) and the forms' durations it gives.

    LEVEL=40000 BRAIN=out/live_raised_many/brain_s0_level40000.pkl python experiments/retime_forms.py
"""
import json, os, pickle, sys
import numpy as np
sys.path.insert(0, os.getcwd())

E = os.environ.get
LIFE, LEVEL = E("LIFE_INDEX", "out/live_raised_many/life_index.jsonl"), int(E("LEVEL", 40000))
BRAIN, OUT = E("BRAIN", "out/live_raised_many/brain_s0_level40000.pkl"), E("OUT", "out/live/forms_pace.json")
forms = pickle.load(open(BRAIN, "rb")).word_forms.forms
known = set(forms)
dur, n = {}, {}
pace = None
for i, l in enumerate(open(LIFE)):
    if i >= LEVEL:
        break
    m = json.loads(l)
    text = (m["text"] or "").lower().encode()
    rows = max(1, int(round(m["secs"] * 100)))
    at = {int(k * rows / max(1, len(text))): k for k in range(len(text))}  # as live_childhood.py `hear` (a later letter on the same row wins)
    keys = [(j * 0.01, text[k]) for j, k in sorted(at.items())] + [(rows * 0.01, 10)]
    run, t0, last = b"", None, None
    for t, byte in keys:
        if run and last is not None and t > last:
            li = float(np.log(t - last))
            pace = li if pace is None else pace + 0.0005 * (li - pace)
        if byte in (10, 13, 32):
            f = run.decode("latin-1")
            if f in known and t0 is not None:
                s = t - t0
                if 0.02 < s < 6.0:
                    n[f] = n.get(f, 0) + 1
                    dur[f] = dur.get(f, 0.0) + (s - dur.get(f, 0.0)) / min(n[f], 50)
            run = b""
        else:
            if not run:
                t0 = t
            run += bytes([byte])
        last = t
json.dump({"key_pace": pace, "dur": {f: round(d, 4) for f, d in dur.items()}, "n": n, "level": LEVEL}, open(OUT, "w"))
per = sorted((d / len(f), f) for f, d in dur.items())
print(f"pace of keys met: {np.exp(pace):.3f} s a key; {len(dur)} of {len(forms)} forms timed; a key per form: median "
      f"{np.median([p for p, _ in per]):.3f} s (fastest {per[0][1]} {per[0][0]:.3f}, slowest {per[-1][1]} {per[-1][0]:.3f}); "
      + ", ".join(f"{w} {dur[w]:.2f} s" for w in ("dog", "pizza", "banana", "giraffe", "cat", "train") if w in dur), flush=True)
