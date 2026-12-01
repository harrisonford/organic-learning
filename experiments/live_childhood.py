"""A childhood for the brain of the live page (2026-11-28 11:12; Kris: "i want the trained model even if its bad").

The page's brain (organic/live.py LiveBrain: the stream brain on a 10 ms clock, with an ear born whole, typed
letters and a babbling mouth) is born when the page first wakes it, and knows nothing. Here the very same brain,
built by the very same code, lives a childhood before it is hosted: one reader's spoken captions, each heard once
on the clock, 10 ms at a time, while the photograph it describes fills the eye's view; and, as it is spoken, the
caption's letters arrive as typed (a letter about every 70 ms, as a line of subtitles would). Half a second of
silence, the photograph still in view, and the next. Nothing is told to it about words; the transcripts' letters
are an input stream like the sound, as on the page.

Kept every LEVELS captions and at the end, each a later state of the one brain (HOME/brain_s{SEED}_level{n}.pkl, and
the newest as HOME/brain_s{SEED}.pkl, which organic/live.py can host as it is), with the photographs it has seen and
their codes (HOME/childhood.npz), so that the page can show which photograph of its childhood a sound or typed
letters call up.

What differs from life on the page, and why: the photograph is 64 pixels across (all we hold), the size of the
eye's own window, so it is given to the eye whole in place of a camera frame the eye would move over (its
saccades go on over an enlarged copy, as bookkeeping only); the silence between captions is true silence.

Read at each level, nothing learning, on 1,000 photographs never seen with captions never heard: the caption among
them for its photograph from the typed letters (all 1,000) and from the sound (SOUND_TEST of them at a level, all
at the end), R@1, 5, 10 and the median rank.

    READER=top2 SEED=0 python experiments/live_childhood.py
"""
import io, json, os, pickle, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from organic.hear_stream import unit  # noqa: E402
from organic.live import LiveBrain  # noqa: E402

DIR = os.path.expanduser("~/datasets/spokencoco")
READER, SEED, TEST, MAXU = os.environ.get("READER", "top2"), int(os.environ.get("SEED", 0)), int(os.environ.get("TEST", 1000)), int(os.environ.get("MAXU", 0))
HOME, SOUND_TEST, SILENCE = os.environ.get("HOME_DIR", "out/live_raised"), int(os.environ.get("SOUND_TEST", 300)), int(os.environ.get("SILENCE", 50))
LEVELS = [int(x) for x in os.environ.get("LEVELS", "1000,2500,5000,7500").split(",")]
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731

rng = np.random.default_rng(SEED)
# (2026-11-30 00:33) only the fields used here (the whole records of 600,000 captions took gigabytes)
utts = [{k: u[k] for k in ("speaker", "image", "start", "rows", "text", "split")} for u in map(json.loads, open(os.path.join(DIR, "cochlea.jsonl"))) if u["split"] == "train" and u["rows"] >= 50]
count = {}
for u in utts:
    count[u["speaker"]] = count.get(u["speaker"], 0) + 1
order = sorted(count, key=count.get, reverse=True)
if READER == "house":
    # (2026-11-28 13:50) A household in place of one reader: HOUSE voices (the readers ranked 4th and on by how much
    # they read), EACH captions of each, heard in turns of BLOCK captions a voice; no photograph twice. Read at the
    # end on photographs never seen, in the household's voices and in as many voices never heard (VISION.md 13:50).
    HOUSE, EACH, BLOCK = int(os.environ.get("HOUSE", 30)), int(os.environ.get("EACH", 300)), int(os.environ.get("BLOCK", 20))
    by_speaker, taken = {}, set()
    for u in utts:
        by_speaker.setdefault(u["speaker"], []).append(u)

    def pick(speaker, n):
        out = []
        for i in rng.permutation(len(by_speaker[speaker])):
            u = by_speaker[speaker][i]
            if u["image"] not in taken:
                taken.add(u["image"])
                out.append(u)
                if len(out) == n:
                    break
        return out

    house, strangers = order[3: 3 + HOUSE], order[3 + HOUSE: 3 + 2 * HOUSE]
    per = -(-TEST // HOUSE)
    test_u = [u for sp in house for u in pick(sp, per)][:TEST]
    test_strange = [u for sp in strangers for u in pick(sp, per)][:TEST]
    lives = {sp: pick(sp, EACH) for sp in house}
    life_u = [u for r in range(EACH // BLOCK) for sp in rng.permutation(house) for u in lives[sp][r * BLOCK: (r + 1) * BLOCK]][: MAXU or None]
elif READER == "many":
    # (2026-11-30 00:31; LIVE.md decision 35: "the most trained brain possible ... we start with single words") Many
    # voices and a curriculum. Every speaker of SpokenCOCO but the tenth kept apart as strangers (the same 235 as
    # experiments/world/cut_words.py, never heard in raising); CAPTIONS of their captions (no photograph twice), in turns
    # of BLOCK a voice. Before them, if WORDS_FIRST: the words cut out of the raising speakers' captions
    # (~/datasets/spokencoco/words, role "train"), each heard alone with the photograph its caption describes. And among
    # the captions, the diet: after one caption in DIET_EVERY whose photograph holds a word cut, that word said alone by
    # another raising voice, the photograph still in view. Read at each level on photographs never seen: captions of
    # raising voices and of the strangers.
    import random as _random
    CAPTIONS, BLOCK = int(os.environ.get("CAPTIONS", 20000)), int(os.environ.get("BLOCK", 20))
    WORDS_FIRST, DIET_EVERY = os.environ.get("WORDS_FIRST", "1") != "0", int(os.environ.get("DIET_EVERY", 10))
    all_sp = sorted({u["speaker"] for u in map(json.loads, open(os.path.join(DIR, "cochlea.jsonl")))})
    _random.Random(0).shuffle(all_sp)
    stranger_set = set(all_sp[: len(all_sp) // 10])
    row_of0 = set(json.load(open(os.path.expanduser("~/datasets/coco_thumbs/train2017_ids.json"))))
    cuts = [json.loads(l) for l in open(os.path.join(DIR, "words", "index.jsonl"))]
    cuts = [c for c in cuts if c["role"] == "train" and c["image"] in row_of0]
    # (2026-12-01 18:30) CUTS_MAX: only the first N, as many as were cut when a life began (the index grows while the
    # cutter runs; the hosted brain's life had 12,556: LOOP.md 2026-11-30), to rebuild that life's order (DUMP_INDEX)
    cuts = cuts[: int(os.environ.get("CUTS_MAX", 0)) or None]
    for c in cuts:
        c["wav"], c["text"] = os.path.join(DIR, "words", c["word"], c["uttid"] + ".wav"), c["word"]
    used = {c["image"] for c in cuts}
    by_speaker = {}
    for u in utts:
        if u["image"] in row_of0:
            by_speaker.setdefault(u["speaker"], []).append(u)
    taken = set()

    def pick_from(sps, n, avoid):
        out = []
        for sp in sps:
            for i in rng.permutation(len(by_speaker.get(sp, []))):
                u = by_speaker[sp][i]
                if u["image"] not in taken and u["image"] not in avoid:
                    taken.add(u["image"])
                    out.append(u)
                    break
            if len(out) == n:
                break
        return out

    raisers = [sp for sp in by_speaker if sp not in stranger_set]
    strangers_l = [sp for sp in by_speaker if sp in stranger_set]
    test_u = pick_from([raisers[i] for i in rng.permutation(len(raisers))] * 3, TEST, used)
    test_strange = pick_from([strangers_l[i] for i in rng.permutation(len(strangers_l))] * 5, TEST, used)
    caps = []
    order_sp = [raisers[i] for i in rng.permutation(len(raisers))]
    while len(caps) < CAPTIONS:
        before = len(caps)
        for sp in order_sp:
            got = [u for i in rng.permutation(len(by_speaker[sp])) for u in [by_speaker[sp][i]] if u["image"] not in taken][:BLOCK]
            for u in got:
                taken.add(u["image"])
            caps += got
            if len(caps) >= CAPTIONS:
                break
        if len(caps) == before:
            break
    caps = caps[:CAPTIONS]
    words_of_img = {}
    for c in cuts:
        words_of_img.setdefault(c["word"], []).append(c)
    life_u = [cuts[i] for i in rng.permutation(len(cuts))][: int(os.environ.get("WORDS_MAX", 0)) or None] if WORDS_FIRST else []
    if os.environ.get("YT_WORDS", "0") != "0":
        # (2026-11-30 02:05) and words from captioned videos (experiments/world/youtube_words.py): every word said alone,
        # and the words that are said alone somewhere (the names of things) wherever they are said; each with the frame
        # on screen; mixed at chance among the cut words
        yt = [json.loads(l) for l in open(os.path.expanduser("~/datasets/youtube/words/index.jsonl"))]
        # (2026-11-30 04:47) TAGS=0 (the default): the automatic subtitles' sound tags ("[Music]", "[Applause]",
        # "[Laughter]", "[Foreign]", alone on their line) are not words said; they were 3,412 of the 10,115 "said alone"
        # (music 2,999), and on the typing exam "music" was typed to strangers' voices (docs/VISION.md 04:47). TAGS=1: as
        # the life organic-childhood-many had them.
        if os.environ.get("TAGS", "0") == "0":
            yt = [y for y in yt if not (y["alone"] and y["word"] in ("music", "applause", "laughter", "foreign"))]
        alone = {}
        for y in yt:
            if y["alone"]:
                alone[y["word"]] = alone.get(y["word"], 0) + 1
        names = {w for w, k in alone.items() if k >= 2 and len(w) >= 2}
        yt = [dict(y, yt=True, text=y["word"]) for y in yt if y["alone"] or y["word"] in names]
        yt = [yt[i] for i in rng.permutation(len(yt))][: int(os.environ.get("YT_MAX", 0)) or None]
        life_u = life_u + yt
        life_u = [life_u[i] for i in rng.permutation(len(life_u))]
        say(f"words from captioned videos: {len(yt)} ({sum(y['alone'] for y in yt)} said alone; {len(names)} names)")
    n_diet = 0
    for k, u in enumerate(caps):
        life_u.append(u)
        toks = set(u["text"].lower().split()) & set(words_of_img)
        if toks and k % DIET_EVERY == 0:
            w = sorted(toks)[int(rng.integers(len(toks)))]
            pool = [c for c in words_of_img[w] if c["speaker"] != u["speaker"]]
            if pool:
                c = dict(pool[int(rng.integers(len(pool)))])
                c["image"] = u["image"]  # said alone, the caption's photograph still in view
                life_u.append(c)
                n_diet += 1
    say(f"many voices: {len(set(u['speaker'] for u in caps))} raising voices, {len(caps)} captions; {len(cuts) if WORDS_FIRST else 0} cut words first; {n_diet} words said alone among the captions; {len(stranger_set)} strangers kept apart")
else:
    who = order[int(READER[3:] or 1) - 1]
    by_image = {}
    for u in utts:
        if u["speaker"] == who:
            by_image.setdefault(u["image"], []).append(u)
    images = sorted(by_image)
    images = [images[i] for i in rng.permutation(len(images))]
    test_u = [by_image[i][int(rng.integers(len(by_image[i])))] for i in images[:TEST]]
    life_u = [by_image[i][int(rng.integers(len(by_image[i])))] for i in images[TEST:]][: MAXU or None]
    test_strange = []
grams = np.memmap(os.path.join(DIR, "cochlea_64.f16"), np.float16, "r").reshape(-1, 64)
_yt_cache = {}


def _yt(vid):
    if vid not in _yt_cache:
        if len(_yt_cache) > 6:
            _yt_cache.pop(next(iter(_yt_cache)))
        z = np.load(os.path.expanduser(f"~/datasets/youtube/words/{vid}.npz"))
        _yt_cache[vid] = (z["pcm"], z["offsets"], z["frames"])
    return _yt_cache[vid]


def raw(u):
    """A caption's cochlea rows from the store; a cut word's from its own recording (LIVE.md decision 35); a video's word
    from its cut of the video's sound."""
    if "yt" in u:
        pcm, off, _ = _yt(u["video"])
        x = pcm[off[u["k"]]: off[u["k"] + 1]].astype(np.float32) / 32768
        if _ear0[0] is None:
            from organic.live import LiveEar as _LE
            _ear0[0] = _LE()
        r = np.asarray(_ear0[0].hear(x), np.float32)
        u["rows"] = len(r)
        return r
    if "wav" in u:
        import wave as _wave
        with _wave.open(u["wav"], "rb") as f:
            x = np.frombuffer(f.readframes(f.getnframes()), "<i2").astype(np.float32) / 32768
        if _ear0[0] is None:
            from organic.live import LiveEar as _LE
            _ear0[0] = _LE()
        r = np.asarray(_ear0[0].hear(x), np.float32)
        u["rows"] = len(r)
        return r
    return np.asarray(grams[u["start"]: u["start"] + u["rows"]], np.float32)


_ear0 = [None]
row_of = {i: r for r, i in enumerate(json.load(open(os.path.expanduser("~/datasets/coco_thumbs/train2017_ids.json"))))}
thumbs = np.load(os.path.expanduser("~/datasets/coco_thumbs/train2017_64.npy"), mmap_mode="r")
def thumb(u):
    """The photograph at the eye's size; a video's word: the frame on screen when it was said."""
    if "yt" in u:
        return np.asarray(_yt(u["video"])[2][u["k"]])
    return np.asarray(thumbs[row_of[u["image"]]])
say(f"reader {READER}: a childhood of {len(life_u)} captions ({sum(u.get('rows', 60) for u in life_u) / 360000:.1f} hours of speech), each once with its photograph; {len(test_u)} held out")


class Held:
    """In place of the cortex beside the clock: the eye holds the photograph whole (its code is worked out before)."""
    code, seen, took, stop = None, None, [], False

    def __call__(self, window):
        pass


os.makedirs(HOME, exist_ok=True)
if os.environ.get("DUMP_INDEX"):
    # (2026-12-01 18:30) only the life's order, one line a moment (what was said and the photograph in view), for the
    # page-like exam (experiments/page_like_exam.py: whether the recall the page shows holds the word's thing); no brain
    with open(os.environ["DUMP_INDEX"], "w") as f:
        for u in life_u:
            # secs: how long it was heard (a caption's rows; a cut word's or a video word's cut, from its index)
            secs = (u["end"] - u["start"]) if ("wav" in u or "yt" in u) else u["rows"] / 100
            f.write(json.dumps({"image": u.get("image"), "text": u.get("text"), "word": u.get("word"), "yt": bool(u.get("yt")), "secs": round(float(secs), 3)}) + "\n")
    say(f"life index written: {len(life_u)} moments")
    sys.exit(0)
for f in (f"brain_s{SEED}.pkl",):  # a childhood starts from birth
    if os.path.exists(os.path.join(HOME, f)):
        os.remove(os.path.join(HOME, f))
live = LiveBrain(seed=SEED, home=HOME, emit=lambda e: None, ear_units=os.environ.get("UNITS", ""), ear_front=os.environ.get("FRONT", ""), ear_singles=os.environ.get("SINGLES", "0") != "0")  # UNITS=grown: organic/grown.py
live.sight.stop = True
b, held = live.brain, Held()
if os.environ.get("FORMS", "0") != "0":
    b.give_word_forms(int(os.environ.get("FORMS_CAP", 4096)))  # (2026-11-30 00:42) what it will type (organic/word_forms.py)
b.sight_later = held
ear = b.kinds_ear


_cache = None
if os.path.exists(f"out/cache/eye_codes_s{SEED}.done.npy"):
    # (2026-11-30 00:37) the eye's codes worked out once for every photograph (experiments/world/eye_codes.py); the same
    # cortex and the same call, so the same codes; any not yet done are worked out here
    _done = np.load(f"out/cache/eye_codes_s{SEED}.done.npy")
    _cache = (np.memmap(f"out/cache/eye_codes_s{SEED}.f16", np.float16, "r", shape=(len(_done), 4096)), _done)


def codes(us, dtype=np.float32):
    """(2026-11-30 02:14: into one array of `dtype`; the many-voice life's 80,000 codes in float32 were 1.3 GB)"""
    out = np.zeros((len(us), 4096), dtype)
    for j, u in enumerate(us):
        r = row_of[u["image"]] if "yt" not in u else None
        if r is not None and _cache is not None and _cache[1][r]:
            out[j] = _cache[0][r]
        else:
            out[j] = np.asarray(live.cortex.whole(thumb(u).astype(np.float32) / 255, 4), np.float32)
    return out


V_life, V_test = codes(life_u, np.float16 if READER == "many" else np.float32), codes(test_u)
SOUND_TESTS = [("the household's voices" if READER == "house" else "the sound", test_u, V_test)] + ([("voices never heard", test_strange, codes(test_strange))] if test_strange else [])
say("the photographs' codes")
QUIET = np.zeros(64, np.float32)


def hear(u, v):
    """A caption on the clock with its photograph in view and its letters arriving as it is spoken; then silence."""
    G, text, events = raw(u), u["text"].lower().encode(), []
    held.code = np.asarray(v, np.float32)
    at = {int(k * len(G) / max(1, len(text))): k for k in range(len(text))}
    big = np.kron(thumb(u).astype(np.float32) / 255, np.ones((2, 2, 1), np.float32))  # for the eye's reflexes only
    for j, row in enumerate(G):
        e = b.step(big if j == 0 else None, row)
        if j in at:
            b.type(text[at[j]], e)
        events += e
    b.type(10)
    for _ in range(SILENCE):
        events += b.step(None, QUIET)
    return events


def keep(name):
    b.cortex, b.hearing, log, b.sight_later = None, None, b.log, None
    b.log = []
    try:
        pickle.dump(b, open(os.path.join(HOME, name + ".tmp"), "wb"))
        os.replace(os.path.join(HOME, name + ".tmp"), os.path.join(HOME, name))
    finally:
        b.cortex, b.hearing, b.log, b.sight_later = live.cortex, live.hearing, log, held


rec = lambda r: " ".join(f"R@{k} {np.mean(r < k):.3f}" for k in (1, 5, 10))  # noqa: E731


def ranks(R, V, mean):
    S = unit(R) @ unit(V - mean).T
    return (S > np.diag(S)[None, :]).sum(0), (S > np.diag(S)[:, None]).sum(1)


def read(n, sound_n):
    """Nothing learning. Letters: a caption's letters typed at once, what they call up. Sound: the caption heard."""
    L = b.letters
    wf_aside, b.word_forms = getattr(b, "word_forms", None), None  # the typed exam does not teach the forms
    if L.link is not None:
        kept, typed = L.trace.copy(), (b.typed, b.typed_at)
        R, none = np.zeros((len(test_u), V_test.shape[1]), np.float32), 0
        for i, u in enumerate(test_u):
            L.trace[:] = 0
            b.typed = b" "
            for byte in u["text"].lower().encode():
                b.type(byte)
            r = L.recall()
            none += r is None
            if r is not None:
                R[i] = r
        L.trace[:], (b.typed, b.typed_at) = kept, typed
        r_img, r_cap = ranks(R, V_test, (L.sight_sum / L.sight_time).astype(np.float32))
        say(f"after {n} captions, typed letters: photograph -> its caption among {len(test_u)}: {rec(r_img)}; caption -> its photograph: {rec(r_cap)}; median rank {np.median(r_img) + 1:.0f} / {np.median(r_cap) + 1:.0f} (called up nothing: {none})")
    b.word_forms = wf_aside
    for name, all_u, all_V in SOUND_TESTS:
        us, V = all_u[:sound_n], all_V[:sound_n]
        state = (ear.mu.copy(), ear.var.copy(), ear.top, b.kind_trace.copy(), b.floor, b.top)
        ear.pause()
        ear.learning = b.kind_learn = False
        R, none = np.zeros((len(us), V.shape[1]), np.float32), 0
        for i, u in enumerate(us):
            ear.mu, ear.var, ear.top = state[0].copy(), state[1].copy(), state[2]
            b.kind_trace[:] = 0
            total, events = np.zeros_like(b.kind_trace), []
            for row in raw(u):
                b._hear_kinds(row, True, events)
                total += b.kind_trace
            for what, k, *w in ear.pause():
                b.kind_trace[ear.index(what, k)] += w[0] if w else 1.0
            total += b.kind_trace * SILENCE / 2
            r = b.recall(total)
            none += r is None
            if r is not None:
                R[i] = r
        ear.mu, ear.var, ear.top = state[0], state[1], state[2]
        b.kind_trace[:], b.floor, b.top = state[3], state[4], state[5]
        ear.learning = b.kind_learn = True
        if b.sight_time > 0:
            r_img, r_cap = ranks(R, V, (b.sight_sum / b.sight_time).astype(np.float32))
            say(f"after {n} captions, {name}: photograph -> its caption among {len(us)}: {rec(r_img)}; caption -> its photograph: {rec(r_cap)}; median rank {np.median(r_img) + 1:.0f} / {np.median(r_cap) + 1:.0f}"
                f" (called up nothing: {none}; sound units founded {ear.pairs.founded} + {ear.triples.founded}; babbles so far {babbles}; its ear held {held_sound / max(1, rows_heard):.2f} of the sound's rows to be sound)")


def forms_exam(n):
    """(2026-11-30 00:42) What it would type. Strangers' cut words (speakers never heard; experiments/world/cut_words.py):
    the word heard, nothing learning; the form chosen by the sound units' trace is the word? And photographs never
    seen: the form chosen by what the eye holds is one of its caption's words?"""
    wf = getattr(b, "word_forms", None)
    if wf is None or not wf.forms:
        return
    idx_path = os.path.join(DIR, "words", "index.jsonl")
    strangers_cut = [json.loads(l) for l in open(idx_path)] if os.path.exists(idx_path) else []
    strangers_cut = [c for c in strangers_cut if c["role"] == "stranger"]
    pick = [strangers_cut[i] for i in np.random.default_rng(1).permutation(len(strangers_cut))[:300]]
    state = (ear.mu.copy(), ear.var.copy(), ear.top, b.kind_trace.copy())
    ear.learning = b.kind_learn = False
    right, said = [], {}
    for c in pick:
        c = dict(c, wav=os.path.join(DIR, "words", c["word"], c["uttid"] + ".wav"), text=c["word"])
        ear.mu, ear.var, ear.top = state[0].copy(), state[1].copy(), state[2]
        b.kind_trace[:] = 0
        total, events = np.zeros_like(b.kind_trace), []
        for row in raw(c):
            b._hear_kinds(row, True, events)
            total += b.kind_trace
        for what, k, *w in ear.pause():
            b.kind_trace[ear.index(what, k)] += w[0] if w else 1.0
        total += b.kind_trace * SILENCE / 2
        form, _ = wf.choose(sound_trace=total)
        right.append(form == c["word"])
        said[form] = said.get(form, 0) + 1
    ear.mu, ear.var, ear.top = state[0], state[1], state[2]
    b.kind_trace[:] = state[3]
    ear.learning = b.kind_learn = True
    sight_right = []
    for u, v in zip(test_u[:300], V_test[:300]):
        form, _ = wf.choose(sight=v)
        sight_right.append(form in set(u["text"].lower().split()))
    top = sorted(said.items(), key=lambda kv: -kv[1])[:6]
    say(f"after {n}, WHAT IT WOULD TYPE ({len(wf.forms)} forms): a stranger's cut word heard -> the word itself {np.mean(right) if right else float('nan'):.2f} (n={len(right)}; chance about {1 / max(1, len(set(c['word'] for c in pick))):.2f}); a photograph never seen -> a word of its caption {np.mean(sight_right):.2f}; typed most: {top}")


def level(n):
    keep(f"brain_s{SEED}.pkl")
    if n in LEVELS or n == len(life_u):
        keep(f"brain_s{SEED}_level{n}.pkl")
    jpegs = []
    from PIL import Image
    for u in life_u[:n]:
        out = io.BytesIO()
        Image.fromarray(thumb(u)).save(out, "JPEG", quality=80)
        jpegs.append(np.frombuffer(out.getvalue(), np.uint8))
    np.savez(os.path.join(HOME, "childhood.tmp.npz"), codes=V_life[:n].astype(np.float16), jpeg=np.concatenate(jpegs), ends=np.cumsum([len(j) for j in jpegs]))
    os.replace(os.path.join(HOME, "childhood.tmp.npz"), os.path.join(HOME, "childhood.npz"))
    say(f"kept at {n} captions: the brain is {b.t / 3600:.2f} hours old")


babbles = rows_heard = held_sound = 0
for n, u in enumerate(life_u, 1):
    ev = hear(u, V_life[n - 1])
    babbles += sum(e[0] == "sound" for e in ev)
    rows_heard += u["rows"]
    held_sound += u["rows"] - int(np.sum(ear.quiet[-u["rows"]:])) if len(ear.quiet) >= u["rows"] else 0
    if n in LEVELS or n == len(life_u):
        read(n, SOUND_TEST if n < len(life_u) else len(test_u))
        forms_exam(n)
        level(n)
    elif n % 250 == 0:
        keep(f"brain_s{SEED}.pkl")
        say(f"{n} captions, {b.t / 3600:.2f} hours lived, {(time.time() - t0) / n:.2f} s a caption")
