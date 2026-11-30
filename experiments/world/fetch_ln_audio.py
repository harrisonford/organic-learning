"""Fetch Localized Narratives' COCO voice recordings, one OGG per narrative, politely (2026-11-29 22:12; LIVE.md
decision 35: Kris approved its audio for raising the brain; kept on this machine, never published).

Reads the annotation files in ~/datasets/localized_narratives/annotations, fetches each `voice_recording` from the public
bucket into ~/datasets/localized_narratives/audio/<split>/, skipping what is already there; WORKERS at once; stops while
the disk has less than FLOOR_GB free. The files are data, never run.

    python -I experiments/world/fetch_ln_audio.py
"""
import concurrent.futures as cf, json, os, shutil, sys, time, urllib.request

ROOT = os.path.expanduser("~/datasets/localized_narratives")
BASE = "https://storage.googleapis.com/localized-narratives/voice-recordings/"
WORKERS, FLOOR_GB = int(os.environ.get("WORKERS", 4)), float(os.environ.get("FLOOR_GB", 60))
UA = {"User-Agent": "research-data-fetch/1.0"}


def paths():
    for f in sorted(os.listdir(os.path.join(ROOT, "annotations"))):
        if f.endswith(".jsonl"):
            for line in open(os.path.join(ROOT, "annotations", f)):
                rec = json.loads(line).get("voice_recording")
                if rec:
                    yield rec


def fetch(rel):
    out = os.path.join(ROOT, "audio", rel)
    if os.path.exists(out):
        return "kept"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(BASE + rel, headers=UA), timeout=60) as r:
                data = r.read()
            tmp = out + ".part"
            with open(tmp, "wb") as fh:
                fh.write(data)
            os.replace(tmp, out)
            return "got"
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return "missing"
            time.sleep(5 * (attempt + 1))
        except Exception:
            time.sleep(5 * (attempt + 1))
    return "failed"


todo = list(paths())
print(f"{len(todo)} recordings listed", flush=True)
counts, t0 = {}, time.time()
with cf.ThreadPoolExecutor(WORKERS) as pool:
    for i in range(0, len(todo), 400):
        while shutil.disk_usage(ROOT).free / 1e9 < FLOOR_GB:
            print(f"disk under {FLOOR_GB} GB free: waiting", flush=True)
            time.sleep(600)
        for res in pool.map(fetch, todo[i: i + 400]):
            counts[res] = counts.get(res, 0) + 1
        print(f"[{time.time() - t0:7.0f}s] {i + 400} of {len(todo)}: {counts}", flush=True)
print("done", counts, flush=True)
