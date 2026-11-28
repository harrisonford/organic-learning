"""The mouth, observed the way infants and marmosets are (2026-11-28 12:28; docs/RESEARCH_TURNS.md, "A check that
needs no new mechanism"; docs/VISION.md 11:19). Observations, never targets.

A raised brain of the live page (a level kept by experiments/live_childhood.py; nothing is saved back) is watched:
  alone      ALONE minutes of silence with a photograph in view: sounds a minute, the share of time it is vocalising,
             the time from one sound's start to the next (median, and how regular: the spread over the mean), how many
             come in a bout (sounds less than BOUT seconds apart)
  spoken to  N captions of its reader never heard, GAP seconds of silence between them: the share of its sounds that
             start while the voice sounds, beside the share of the time the voice sounds (and the same count with the
             voice's track turned by half its length: a control); sounds a minute while the voice sounds and in the
             gaps; from the voice's end to its next sound (median, and the share within one second)
What infants and marmosets give (the survey): about 4 sounds a minute alone and 5-7% of the time vocalising, in
bouts (Oller 2019; Iyer 2016); a third of sounds overlapping the mother's in the first months (Hilbrink 2015);
marmosets 92% of calls in the silent gaps and 2% interrupted (Roy 2011; Grijseels 2024).

    LEVEL=out/live_raised/brain_s0_level2500.pkl python experiments/mouth_turns_check.py
"""
import json, os, shutil, sys, tempfile, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from organic.live import LiveBrain  # noqa: E402

DIR = os.path.expanduser("~/datasets/spokencoco")
LEVEL, SEED = os.environ.get("LEVEL", "out/live_raised/brain_s0_level2500.pkl"), int(os.environ.get("SEED", 0))
ALONE, N, GAP, BOUT = float(os.environ.get("ALONE", 10)), int(os.environ.get("N", 150)), float(os.environ.get("GAP", 3)), float(os.environ.get("BOUT", 1.5))
READER, SAID = os.environ.get("READER", "top2"), 0.2  # a gesture sounds for 200 ms (organic/stream.py)
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731

home = tempfile.mkdtemp(dir="out/tmp")
shutil.copy(LEVEL, os.path.join(home, f"brain_s{SEED}.pkl"))
if os.path.exists("out/live/hearing_s0.pkl"):
    shutil.copy("out/live/hearing_s0.pkl", os.path.join(home, f"hearing_s{SEED}.pkl"))
live = LiveBrain(seed=SEED, home=home, emit=lambda e: None)
live.sight.stop = True
b = live.brain


class Held:
    code, seen, took, stop = None, None, [], False

    def __call__(self, window):
        pass


held = Held()
b.sight_later = held
# (2026-11-28 12:38) DRIVE=choi: the mouth opens only when a drive reaches its threshold (organic/stream.py `voice_drive`)
if os.environ.get("DRIVE") == "choi":
    b.voice_drive = dict(D=0.0, A=0.0, until=-1.0)
rng = np.random.default_rng(SEED)
utts = [u for u in map(json.loads, open(os.path.join(DIR, "cochlea.jsonl"))) if u["split"] == "train" and u["rows"] >= 50]
count = {}
for u in utts:
    count[u["speaker"]] = count.get(u["speaker"], 0) + 1
who = sorted(count, key=count.get, reverse=True)[int(READER[3:] or 1) - 1]
by_image = {}
for u in utts:
    if u["speaker"] == who:
        by_image.setdefault(u["image"], []).append(u)
images = sorted(by_image)
images = [images[i] for i in rng.permutation(len(images))]
test_u = [by_image[i][int(rng.integers(len(by_image[i])))] for i in images[:1000]][:N]  # never heard in the childhood
grams = np.memmap(os.path.join(DIR, "cochlea_64.f16"), np.float16, "r").reshape(-1, 64)
row_of = {i: r for r, i in enumerate(json.load(open(os.path.expanduser("~/datasets/coco_thumbs/train2017_ids.json"))))}
thumbs = np.load(os.path.expanduser("~/datasets/coco_thumbs/train2017_64.npy"), mmap_mode="r")
QUIET = np.zeros(64, np.float32)
say(f"{LEVEL}: a brain {b.t / 3600:.2f} hours old")


def show(u):
    t = np.asarray(thumbs[row_of[u["image"]]])
    held.code = live.cortex.whole(t.astype(np.float32) / 255, 4)
    return np.kron(t.astype(np.float32) / 255, np.ones((2, 2, 1), np.float32))


calls, offset = [], [0]  # with a drive: the steps (from the first) at which the mouth opened for a call


def run(rows, frame=None):
    """The steps of these rows; the steps at which a sound of the mouth began."""
    onsets = []
    for j, row in enumerate(rows):
        ev = b.step(frame if j == 0 else None, row)
        if any(e[0] == "sound" for e in ev):
            onsets.append(j)
        calls.append(j + offset[0]) if any(e[0] == "call" for e in ev) else None
    offset[0] += len(rows)
    return onsets


def pace(onsets, steps, name):
    on = np.asarray(onsets) / 100.0
    if len(on) < 3:
        say(f"{name}: {len(on)} sounds in {steps / 6000:.1f} minutes")
        return
    gaps = np.diff(on)
    bouts = np.split(on, np.nonzero(gaps > BOUT)[0] + 1) if len(on) else []
    say(f"{name}: {len(on) / (steps / 6000):.1f} sounds a minute; vocalising {100 * len(on) * SAID / (steps / 100):.0f}% of the time; from one sound's start to the next: median {np.median(gaps):.2f} s, "
        f"spread over mean {gaps.std() / gaps.mean():.2f} (1 for sounds at random moments, 0 for a clock); longest silence {gaps.max():.1f} s; "
        f"bouts (sounds under {BOUT:g} s apart): {len(bouts)}, median {np.median([len(x) for x in bouts]):.0f} sounds each")


# alone
frame = show(test_u[0])
alone = run([QUIET] * int(ALONE * 6000), frame)
pace(alone, int(ALONE * 6000), f"alone, {ALONE:g} minutes of silence")
if calls:
    say(f"alone: the mouth opened {len(calls)} times, {len(calls) / ALONE:.1f} a minute; from one opening to the next: median {np.median(np.diff(calls)) / 100 if len(calls) > 1 else float('nan'):.1f} s")
n_alone = len(calls)

# spoken to
voice, onsets, ends, step = [], [], [], 0
for u in test_u:
    G = np.asarray(grams[u["start"]: u["start"] + u["rows"]], np.float32)
    rows = list(G) + [QUIET] * int(GAP * 100)
    onsets += [step + j for j in run(rows, show(u))]
    voice += [True] * len(G) + [False] * int(GAP * 100)
    ends.append(step + len(G))
    step += len(rows)
voice, onsets = np.asarray(voice), np.asarray(onsets, int)
pace(onsets, step, f"spoken to, {len(test_u)} captions with {GAP:g} s between")
inside = voice[onsets].mean()
turned = np.roll(voice, len(voice) // 2)[onsets].mean()
in_voice, in_gap = voice[onsets].sum() / (voice.sum() / 6000), (~voice[onsets]).sum() / ((~voice).sum() / 6000)
after = np.array([(onsets[onsets >= e][0] - e) / 100.0 for e in ends if (onsets >= e).any()]) if len(onsets) else np.array([np.nan])
inside = inside if len(onsets) else float("nan")
say(f"its sounds that start while the voice sounds: {100 * inside:.0f}% (the voice sounds {100 * voice.mean():.0f}% of the time; with the voice's track turned by half: {100 * turned:.0f}%); "
    f"sounds a minute while the voice sounds {in_voice:.1f}, in the gaps {in_gap:.1f}; from the voice's end to its next sound: median {np.median(after):.2f} s, within one second {100 * np.mean(after <= 1.0):.0f}%")
if len(calls) > n_alone:
    c = np.asarray(calls[n_alone:]) - int(ALONE * 6000)
    say(f"spoken to: the mouth opened {len(c)} times, {len(c) / (step / 6000):.1f} a minute; {100 * voice[c].mean():.0f}% of the openings while the voice sounds")
shutil.rmtree(home)
