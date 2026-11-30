"""Single words cut out of SpokenCOCO's spoken captions, by many voices, each with the photograph its caption describes
(2026-11-29 22:20; LIVE.md decision 35: Kris approved cutting words with a recogniser outside the brain, for data
preparation only; the brain never sees text from it).

For each of WORDS (things COCO shows, "pizza" among them): captions that say it, one per speaker, up to PER for the
speakers who may raise a brain and up to PER_TEST for a tenth of the speakers kept apart as strangers (never used to
raise; for exams). One pass through the archive takes out those recordings; each is aligned to its own transcript by
torchaudio's MMS forced aligner (a CTC model; data preparation only), and the word is cut with 40 ms either side.
Out: ~/datasets/spokencoco/words/<word>/<uttid>.wav (16 kHz) and words/index.jsonl (word, uttid, speaker, image, split,
role train|stranger, start, end, the aligner's mean score for the word).

    python experiments/world/cut_words.py
"""
import io, json, multiprocessing as mp, os, random, re, sys, tarfile, time, wave
import numpy as np

D = os.path.expanduser("~/datasets/spokencoco")
OUT = os.path.join(D, "words")
WORDS = ("dog cat horse bird cow sheep elephant bear zebra giraffe pizza cake banana apple orange sandwich donut broccoli "
         "carrot train bus car truck boat airplane plane bicycle bike motorcycle skateboard surfboard kite umbrella bench "
         "bed couch chair table toilet laptop phone clock vase book teddy frisbee ball tennis skis snow beach kitchen man "
         "woman boy girl baby street water tree grass food plate cup").split()
PER, PER_TEST, WORKERS = int(os.environ.get("PER", 600)), int(os.environ.get("PER_TEST", 60)), int(os.environ.get("WORKERS", 3))
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:7.0f}s]", *a, flush=True)  # noqa: E731


def select():
    rng = random.Random(0)
    # (2026-11-29 22:52) read as a stream, keeping only what is needed (the whole list took 2.5 GB and, with the
    # workers' models, the unit was killed for memory)
    speakers, by = set(), {w: {} for w in WORDS}
    wset = set(WORDS)
    for l in open(os.path.join(D, "cochlea.jsonl")):
        u = json.loads(l)
        speakers.add(u["speaker"])
        hit = wset & set(u["text"].lower().split())
        if hit:
            keep = {k: u[k] for k in ("uttid", "speaker", "image", "split", "text")}
            for w in hit:
                by[w].setdefault(u["speaker"], []).append(keep)
    speakers = sorted(speakers)
    rng.shuffle(speakers)
    strangers = set(speakers[: len(speakers) // 10])
    plan = {}
    for w in WORDS:
        sp = sorted(by[w])
        rng.shuffle(sp)
        n_tr = n_te = 0
        for s in sp:
            u = rng.choice(by[w][s])
            role = "stranger" if s in strangers else "train"
            if role == "train" and n_tr < PER:
                n_tr += 1
            elif role == "stranger" and n_te < PER_TEST:
                n_te += 1
            else:
                continue
            plan.setdefault(u["uttid"], []).append((w, role, u))
    return plan, strangers


_model = None


def _init():
    global _model, _tok, _align
    import torch, torchaudio
    torch.set_num_threads(int(os.environ.get("THREADS", 4)))
    b = torchaudio.pipelines.MMS_FA
    import fcntl
    # (2026-11-29 23:02) one worker loads at a time: loading holds the weights twice (about 2.4 GB), and three at once
    # were killed for memory
    with open(os.path.join(OUT, ".load.lock"), "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        _model, _tok, _align = b.get_model(with_star=False).eval(), b.get_tokenizer(), b.get_aligner()
        import gc
        gc.collect()
        fcntl.flock(lk, fcntl.LOCK_UN)


def work(item):
    import torch
    uttid, wav_bytes, jobs = item
    try:
        with wave.open(io.BytesIO(wav_bytes)) as f:
            sr, x = f.getframerate(), np.frombuffer(f.readframes(f.getnframes()), "<i2").astype(np.float32) / 32768
        if sr != 16000:
            return []
        text = jobs[0][2]["text"].lower()
        words = [re.sub(r"[^a-z']", "", t) for t in text.split()]
        keep = [i for i, t in enumerate(words) if t]
        toks = [words[i] for i in keep]
        with torch.inference_mode():
            em, _ = _model(torch.from_numpy(x)[None])
            spans = _align(em[0], _tok(toks))
        ratio = len(x) / em.shape[1]
        out = []
        for w, role, u in jobs:
            for j, t in enumerate(toks):
                if t == w:
                    sp = spans[j]
                    a, e = int(sp[0].start * ratio), int(sp[-1].end * ratio)
                    a, e = max(0, a - 640), min(len(x), e + 640)
                    if e - a < 1600:
                        continue
                    path = os.path.join(OUT, w, uttid + ".wav")
                    os.makedirs(os.path.dirname(path), exist_ok=True)
                    with wave.open(path, "wb") as g:
                        g.setnchannels(1), g.setsampwidth(2), g.setframerate(16000)
                        g.writeframes((np.clip(x[a:e], -1, 1) * 32767).astype("<i2").tobytes())
                    out.append({"word": w, "uttid": uttid, "speaker": u["speaker"], "image": u["image"], "split": u["split"], "role": role,
                                "start": a / 16000, "end": e / 16000, "score": float(np.mean([s.score for s in sp]))})
                    break
        return out
    except Exception as ex:
        return [{"error": str(ex)[:200], "uttid": uttid}]


if __name__ == "__main__":
    plan, strangers = select()
    say(f"{len(plan)} captions to take from, {sum(len(v) for v in plan.values())} words; {len(strangers)} speakers kept apart as strangers")
    os.makedirs(OUT, exist_ok=True)
    # (2026-11-29 22:50) no model in the parent: torch's threads do not survive a fork (the first run hung there); the
    # workers are spawned and each loads the model (its weights already in the cache)
    idx = open(os.path.join(OUT, "index.jsonl"), "a")
    done = {json.loads(l)["uttid"] for l in open(os.path.join(OUT, "index.jsonl"))} if os.path.getsize(os.path.join(OUT, "index.jsonl")) else set()
    n, got, errors = 0, 0, 0
    # (2026-11-30 03:24) each worker is renewed after a while (memory a long life gathers in the allocator: two workers
    # were killed at 4.6 GB after ten minutes, three at 6.3 GB), and what is cut is written after every batch (a kill
    # lost up to 500 captions' words)
    with mp.get_context("spawn").Pool(WORKERS, initializer=_init, maxtasksperchild=int(os.environ.get("RENEW", 400))) as pool:
        def items():
            with tarfile.open(os.path.join(D, "SpokenCOCO.tar.gz"), "r|gz") as tar:
                for m in tar:
                    if not m.isfile() or not m.name.endswith(".wav"):
                        continue
                    uid = os.path.basename(m.name)[:-4]
                    if uid in plan and uid not in done:
                        yield uid, tar.extractfile(m).read(), plan[uid]
        # (2026-11-29 22:58) in bounded batches: a pool's imap reads its whole input ahead, and the archive's recordings
        # piled up in memory until the unit was killed
        def batches(it, k=48):
            buf = []
            for x in it:
                buf.append(x)
                if len(buf) == k:
                    yield buf
                    buf = []
            if buf:
                yield buf
        for batch in batches(items()):
            for res in pool.map(work, batch, chunksize=2):
                n += 1
                for r in res:
                    if "error" in r:
                        errors += 1
                        continue
                    idx.write(json.dumps(r) + "\n")
                    got += 1
                if n % 500 == 0:
                    say(f"{n} captions aligned, {got} words cut, {errors} errors")
            idx.flush()
    idx.close()
    say(f"done: {n} captions, {got} words, {errors} errors")
    print("CUTTER DONE", flush=True)
