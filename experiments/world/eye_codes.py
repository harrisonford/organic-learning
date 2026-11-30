"""The eye's code of every COCO train2017 photograph at the eye's size, worked out once (2026-11-30 00:45; for the
many-voice childhood of LIVE.md decision 35: its photographs' codes took 0.27 s each inside the childhood, about four
hours for 60,000; the cortex is fixed during a life, so the code of a photograph is the same in every childhood).

The same as experiments/live_childhood.py `codes`: out/bench/cortex_ph_d_s{SEED}.pkl's `whole(thumb / 255, 4)` on the
64 x 64 thumbnail. Out: out/cache/eye_codes_s{SEED}.f16 (rows in the order of coco_thumbs/train2017_ids.json), and
.done.npy (which rows are done), resumable.

    SEED=0 python experiments/world/eye_codes.py
"""
import os, pickle, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

SEED = int(os.environ.get("SEED", 0))
cortex = pickle.load(open(f"out/bench/cortex_ph_d_s{SEED}.pkl", "rb"))
thumbs = np.load(os.path.expanduser("~/datasets/coco_thumbs/train2017_64.npy"), mmap_mode="r")
N = len(thumbs)
probe = np.asarray(cortex.whole(np.asarray(thumbs[0], np.float32) / 255, 4), np.float32)
os.makedirs("out/cache", exist_ok=True)
path, done_path = f"out/cache/eye_codes_s{SEED}.f16", f"out/cache/eye_codes_s{SEED}.done.npy"
codes = np.memmap(path, np.float16, "r+" if os.path.exists(path) else "w+", shape=(N, len(probe)))
done = np.load(done_path) if os.path.exists(done_path) else np.zeros(N, bool)
t0 = time.time()
todo = np.nonzero(~done)[0]
print(f"{N} photographs, a code of {len(probe)}; {len(todo)} to do", flush=True)
for k, i in enumerate(todo, 1):
    codes[i] = np.asarray(cortex.whole(np.asarray(thumbs[i], np.float32) / 255, 4), np.float32)
    done[i] = True
    if k % 1000 == 0 or k == len(todo):
        codes.flush()
        np.save(done_path, done)
        print(f"[{time.time() - t0:7.0f}s] {k} of {len(todo)} ({(time.time() - t0) / k:.3f} s each)", flush=True)
print("done", flush=True)
