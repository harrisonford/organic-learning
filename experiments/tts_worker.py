"""The caregiver's voice in a process of its own (2026-12-01 13:17; 13:26). The voice model (Kokoro, ONNX) leaks 5-7 MB a
call and making it again in the same process frees nothing; a forked worker hung at its first replacement (the parent's
threads already running) and a spawned one re-ran the session script. So the voice is this small script, run as its own
process and replaced after a few dozen calls by experiments/partner_session.py: one JSON line in (text, voice, speed),
one line out (the number of samples and the rate) followed by the samples as float32."""
import json
import os
import sys

import numpy as np
from kokoro_onnx import Kokoro

K = os.path.expanduser("~/datasets/tts/kokoro")
tts = Kokoro(os.path.join(K, "kokoro-v1.0.onnx"), os.path.join(K, "voices-v1.0.bin"))
out = sys.stdout.buffer
for line in sys.stdin:
    q = json.loads(line)
    x, sr = tts.create(q["text"], voice=q["voice"], speed=q["speed"], lang="en-us")
    x = np.asarray(x, np.float32)
    out.write(f"{len(x)} {sr}\n".encode())
    out.write(x.tobytes())
    out.flush()
