"""Words said alone in captioned videos, each with the frame on screen when it is said (2026-11-30 02:03; LIVE.md
decision 35: "youtube videos with captions ... we start with single words").

From each stage-1 video (~/datasets/youtube/stage1: first words, object names) and its automatic English subtitles
(json3: each word with its time), the words said alone (a subtitle line of one word: "guitar") and, beside them, every
word of the lines, each cut from the sound (from its time to the next word's, at most 1.2 s, 40 ms either side) with
the frame in the middle of it (the middle square, 64 x 64, as the eye's photographs are). The subtitles are the world's
side (made by the site's recogniser); the brain is given the sound, the frame and the typed letters, as with
subtitles on a screen. Out: ~/datasets/youtube/words/<id>.npz (pcm int16 cut, offsets, frames) and words/index.jsonl
(video, k, word, alone, start, end).

    python experiments/world/youtube_words.py
"""
import glob, json, os, re, subprocess, sys
import numpy as np

ROOT = os.path.expanduser("~/datasets/youtube")
OUT = os.path.join(ROOT, "words")
os.makedirs(OUT, exist_ok=True)
index_path = os.path.join(OUT, "index.jsonl")
done = {json.loads(l)["video"] for l in open(index_path)} if os.path.exists(index_path) else set()
idx = open(index_path, "a")
n_vid = n_words = n_alone = 0
for mp4 in sorted(glob.glob(os.path.join(ROOT, "stage1", "*.mp4"))):
    vid = os.path.basename(mp4)[:-4]
    subs = [p for p in (os.path.join(ROOT, "stage1", vid + ".en-orig.json3"), os.path.join(ROOT, "stage1", vid + ".en.json3")) if os.path.exists(p)]
    if vid in done or not subs:
        continue
    try:
        ev = [e for e in json.load(open(subs[0])).get("events", []) if "segs" in e and "tStartMs" in e]
    except Exception:
        continue
    words = []  # (word, start s, end s, alone)
    for e in ev:
        segs = [(s.get("utf8", ""), e["tStartMs"] + s.get("tOffsetMs", 0)) for s in e["segs"]]
        # (2026-11-30 04:47) not the subtitles' sound tags ("[Music]", "[Applause]"): sounds named, not words said
        segs = [(re.sub(r"[^a-z']", "", w.lower()), t) for w, t in segs if w.strip() and not w.strip().startswith("[")]
        segs = [(w, t) for w, t in segs if w]
        end_e = e["tStartMs"] + e.get("dDurationMs", 1000)
        for j, (w, t) in enumerate(segs):
            t1 = min(segs[j + 1][1] if j + 1 < len(segs) else end_e, t + 1200)
            if t1 - t >= 150:
                words.append((w, t / 1000, t1 / 1000, len(segs) == 1))
    if not words:
        continue
    try:
        pcm = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", mp4, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "pipe:1"],
                                           capture_output=True, timeout=1800).stdout, "<i2")
        fr = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", mp4, "-vf", "fps=4,crop=min(iw\\,ih):min(iw\\,ih),scale=64:64:flags=area",
                             "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1"], capture_output=True, timeout=1800).stdout
        frames = np.frombuffer(fr, np.uint8).reshape(-1, 64, 64, 3)
    except Exception:
        continue
    cuts, offs, fsel, kept = [], [0], [], []
    for w, a, e, alone in words:
        i0, i1 = max(0, int((a - 0.04) * 16000)), min(len(pcm), int((e + 0.04) * 16000))
        fi = int((a + e) / 2 * 4)
        if i1 - i0 < 2400 or fi >= len(frames):
            continue
        cuts.append(pcm[i0:i1])
        offs.append(offs[-1] + i1 - i0)
        fsel.append(frames[fi])
        kept.append((w, a, e, alone))
    if not kept:
        continue
    np.savez(os.path.join(OUT, vid + ".npz"), pcm=np.concatenate(cuts), offsets=np.array(offs), frames=np.stack(fsel))
    for k, (w, a, e, alone) in enumerate(kept):
        idx.write(json.dumps({"video": vid, "k": k, "word": w, "alone": alone, "start": a, "end": e}) + "\n")
    idx.flush()
    n_vid += 1
    n_words += len(kept)
    n_alone += sum(x[3] for x in kept)
    print(f"{vid}: {len(kept)} words, {sum(x[3] for x in kept)} said alone (all so far: {n_vid} videos, {n_words} words, {n_alone} alone)", flush=True)
print("done", n_vid, n_words, n_alone, flush=True)
