"""Captioned YouTube videos for raising the brain, by stage of the curriculum (2026-11-29 23:15; LIVE.md decision 35:
Kris approved YouTube videos with captions, "a lot of diversity ... structured in the complexity ... we start with
single words"). Kept on this machine; never published; nothing of it goes to any public repository.

Stage 1 is videos that show a thing and say its name (first words, object names, animals, food, vehicles): the diet
that carries a stranger's word to its thing. Later stages (phrases, people talking about what they do, documentaries)
are listed in STAGES and fetched only when asked (STAGE=2 ...).
For each query: a search of N results (metadata only), kept if 60 s to MAXLEN long and not seen before; then the video
at 360p at most and its English subtitles (made by people if there are, else the automatic ones, which time each word),
one at a time, with pauses between requests. Out: ~/datasets/youtube/stage<k>/<id>.mp4, <id>.en*.json3, and index.jsonl.

    STAGE=1 python experiments/world/fetch_youtube.py
"""
import json, os, shutil, subprocess, sys, time

ROOT = os.path.expanduser("~/datasets/youtube")
YT = os.path.join(os.path.dirname(sys.executable), "yt-dlp")
STAGE, N, MAXLEN, FLOOR_GB = int(os.environ.get("STAGE", 1)), int(os.environ.get("N", 12)), int(os.environ.get("MAXLEN", 2400)), float(os.environ.get("FLOOR_GB", 60))
STAGES = {
    1: ["first words for toddlers flashcards", "learn object names for babies", "animal names for kids video", "fruit and vegetable names for toddlers",
        "vehicle names for kids", "food vocabulary for kids", "household objects names for kids", "kitchen items names for kids",
        "toys names for toddlers", "clothes names for kids", "zoo animals names for children", "farm animals names and sounds for kids",
        "body parts for toddlers", "colors and objects for toddlers", "things in the house for kids vocabulary", "sports equipment names for kids",
        "musical instruments names for kids", "birds names for kids", "insects names for kids", "furniture names for kids"],
    2: ["toddler learning video talking about pictures", "picture book read aloud for toddlers", "show and tell for kids", "what is in the box kids learning",
        "kids cooking pizza", "making pizza at home", "feeding animals at the farm kids", "a day at the zoo kids"],
    3: ["cooking show recipe", "street interview", "nature documentary animals", "how it's made", "travel vlog city walk", "kitchen tour",
        "pet dog day in the life", "train ride video", "skateboarding tutorial", "tennis lesson for beginners"],
}
out_dir = os.path.join(ROOT, f"stage{STAGE}")
os.makedirs(out_dir, exist_ok=True)
index_path = os.path.join(ROOT, "index.jsonl")
seen = {json.loads(l)["id"] for l in open(index_path)} if os.path.exists(index_path) else set()
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:7.0f}s]", *a, flush=True)  # noqa: E731

for q in STAGES[STAGE]:
    try:
        lines = subprocess.run([YT, "--flat-playlist", "--no-warnings", "--print", "%(id)s|%(duration)s|%(channel)s|%(title)s", f"ytsearch{N}:{q}"],
                               capture_output=True, text=True, timeout=300).stdout.splitlines()
    except Exception as e:
        say(f"search failed: {q}: {e}")
        continue
    for line in lines:
        vid, dur, ch, title = (line.split("|", 3) + ["", "", ""])[:4]
        try:
            dur = float(dur)
        except ValueError:
            continue
        if vid in seen or not (60 <= dur <= MAXLEN):
            continue
        while shutil.disk_usage(ROOT).free / 1e9 < FLOOR_GB:
            say("disk floor: waiting")
            time.sleep(600)
        cmd = [YT, "--no-warnings", "--no-playlist", "-f", "bv*[height<=360]+ba/b[height<=360]/worst", "--merge-output-format", "mp4",
               "--write-subs", "--write-auto-subs", "--sub-langs", "en,en-US,en-GB,en-orig", "--sub-format", "json3",
               "--sleep-requests", "2", "--sleep-interval", "5", "--limit-rate", "3M", "-o", os.path.join(out_dir, "%(id)s.%(ext)s"),
               f"https://www.youtube.com/watch?v={vid}"]
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=3600)
            ok = os.path.exists(os.path.join(out_dir, vid + ".mp4"))
            subs = sorted(f for f in os.listdir(out_dir) if f.startswith(vid + ".") and f.endswith(".json3"))
        except Exception as e:
            ok, subs, r = False, [], None
        seen.add(vid)
        with open(index_path, "a") as fh:
            fh.write(json.dumps({"id": vid, "stage": STAGE, "query": q, "duration": dur, "channel": ch, "title": title, "video": ok, "subs": subs}) + "\n")
        say(f"{'got' if ok else 'FAILED'} {vid} ({dur / 60:.1f} min, subtitles {subs}) {title[:60]}")
        time.sleep(8)
say("done")
