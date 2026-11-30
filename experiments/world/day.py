"""A child's day, made of activities, by age (2026-11-30 15:20; docs/CHILDHOOD_DATA.md section 1; LIVE.md decision 37).

The plan of one simulated day for an age band: when the child is awake and asleep, and, while awake, a sequence of
activities (play, meals, bath and dressing, outings, a book, songs, screens, adults talking to each other nearby), each
with its length, who is there, how much is said to the child and how much is overheard, how much of it is quiet, and
what kind of thing is in view. Nothing here is a lesson: the talk comes from the activity (and, when the childhood is
lived, from what the learner does); what it learns is read afterwards. The numbers are docs/RESEARCH_CHILDHOOD_INPUT.md
section 8 (graded there), the table of CHILDHOOD_DATA.md 1.1, taken at the middle of each range.

This file only plans. experiments/childhood.py (to come) lives the plan: it turns each block into sound, pictures and
partner turns from the sources of CHILDHOOD_DATA.md section 2, with the quiet stretches and the nights shortened to
markers (section 1.2).

    python experiments/world/day.py 12-18m 0       # print one day's plan for the age band, seed 0
"""
import json
import sys

import numpy as np

BANDS = ["0-3m", "3-6m", "6-9m", "9-12m", "12-18m", "18-24m", "24-36m"]

# CHILDHOOD_DATA.md 1.1, the middle of each range. words: adult words heard a day; to_child: share of them said to the
# child (the rest overheard); turns: conversational turns a day; single, questions, routines: shares of the utterances
# said to the child; utt: words an utterance; faces: share of the awake time with a face in view; joint: share of
# naming with joint attention; named_in_view: a named thing in view when a noun is said; music, screens, books: minutes.
BUDGET = {
    "0-3m":   dict(awake=9.5, naps=3.5, words=15000, to_child=0.45, turns=270, single=0.11, questions=0.35, routines=0.30, utt=3.5, faces=0.25, joint=0.00, named_in_view=0.40, music=55, screens=5, books=3, absent=0.00),
    "3-6m":   dict(awake=10.5, naps=3.0, words=14500, to_child=0.50, turns=300, single=0.11, questions=0.30, routines=0.27, utt=3.5, faces=0.20, joint=0.00, named_in_view=0.45, music=50, screens=22, books=10, absent=0.00),
    "6-9m":   dict(awake=11.0, naps=2.0, words=14500, to_child=0.55, turns=320, single=0.09, questions=0.30, routines=0.25, utt=3.75, faces=0.15, joint=0.02, named_in_view=0.50, music=45, screens=35, books=13, absent=0.00),
    "9-12m":  dict(awake=11.3, naps=2.0, words=14000, to_child=0.60, turns=340, single=0.09, questions=0.35, routines=0.20, utt=3.75, faces=0.08, joint=0.03, named_in_view=0.50, music=45, screens=38, books=13, absent=0.02),
    "12-18m": dict(awake=11.4, naps=1.5, words=13500, to_child=0.625, turns=400, single=0.09, questions=0.42, routines=0.14, utt=3.75, faces=0.07, joint=0.075, named_in_view=0.60, music=45, screens=45, books=22, absent=0.03),
    "18-24m": dict(awake=11.4, naps=1.0, words=12500, to_child=0.65, turns=440, single=0.07, questions=0.40, routines=0.12, utt=4.25, faces=0.06, joint=0.19, named_in_view=0.76, music=40, screens=52, books=24, absent=0.08),
    "24-36m": dict(awake=12.0, naps=1.0, words=13000, to_child=0.65, turns=540, single=0.05, questions=0.35, routines=0.10, utt=4.5, faces=0.05, joint=0.30, named_in_view=0.76, music=35, screens=105, books=30, absent=0.15),
}

# Activities (awake share at 6-12 months: play 48%, meals 22%, outings 12%, screens 6%, bath and dressing 3%, books 2%;
# the rest overheard adult time and transitions). Lengths in minutes (low, high) for one block; what is in view; who
# talks; how dense the talk to the child is relative to the day's mean; the share of the block without speech.
ACTIVITIES = {
    "play":     dict(share=0.48, length=(10, 40), view="toys, animals, balls, people at play", density=1.2, quiet=0.25),
    "meal":     dict(share=0.22, length=(15, 30), view="food, cups, plates, a table", density=1.1, quiet=0.25),
    "outing":   dict(share=0.12, length=(30, 90), view="streets, parks, shops, vehicles, animals", density=0.6, quiet=0.40),
    "bath":     dict(share=0.03, length=(10, 20), view="a bathroom, water, towels, clothes", density=1.4, quiet=0.15),
    "book":     dict(share=0.02, length=(5, 15), view="a page of a picture book", density=1.6, quiet=0.10),
    "overheard": dict(share=0.07, length=(10, 30), view="a room, adults", density=0.1, quiet=0.30),
    "screen":   dict(share=0.06, length=(10, 30), view="a screen: a programme for small children", density=0.2, quiet=0.10),
}
VOICES = dict(main=0.70, second=0.20, occasional=0.10)  # shares of the talk to the child (main 60-80%)


def plan(band, seed=0):
    """One day for an age band: a list of blocks, each a dict (kind, start and minutes from waking, and what it holds)."""
    B, rng = BUDGET[band], np.random.default_rng(seed)
    awake_min = B["awake"] * 60
    # minutes for each activity: books and screens from the band's own numbers; songs ride inside play and bath
    want = {k: v["share"] * awake_min for k, v in ACTIVITIES.items()}
    want["book"], want["screen"] = B["books"], B["screens"]
    scale = (awake_min - want["book"] - want["screen"]) / sum(v for k, v in want.items() if k not in ("book", "screen"))
    for k in want:
        if k not in ("book", "screen"):
            want[k] *= scale
    blocks, left = [], dict(want)
    while sum(left.values()) > 5:
        kinds = [k for k, v in left.items() if v > 2]
        p = np.array([left[k] for k in kinds])
        k = kinds[int(rng.choice(len(kinds), p=p / p.sum()))]
        lo, hi = ACTIVITIES[k]["length"]
        m = float(min(left[k], rng.uniform(lo, hi)))
        blocks.append(dict(kind=k, minutes=round(m, 1)))
        left[k] -= m
    # naps: after the densest blocks, spread over the day (naps come after dense exchanges)
    n_naps = int(round(B["naps"]))
    nap_total = (24 - B["awake"]) * 60 - 600  # the night is about ten hours; the rest is naps
    if n_naps:
        dense = sorted(range(len(blocks)), key=lambda i: -ACTIVITIES[blocks[i]["kind"]]["density"])
        cut = sorted(rng.choice(np.array(dense[: max(n_naps * 3, n_naps)]), n_naps, replace=False), reverse=True)
        for i in cut:
            blocks.insert(int(i) + 1, dict(kind="nap", minutes=round(nap_total / n_naps, 1)))
    # the talk: words said to the child and overheard, shared out by minutes times density
    to_child, overheard = B["words"] * B["to_child"], B["words"] * (1 - B["to_child"])
    weight = np.array([0.0 if b["kind"] == "nap" else b["minutes"] * ACTIVITIES[b["kind"]]["density"] for b in blocks])
    over_w = np.array([0.0 if b["kind"] == "nap" else b["minutes"] * (3.0 if b["kind"] == "overheard" else 1.0 if b["kind"] in ("outing", "meal") else 0.3) for b in blocks])
    t = 0.0
    for i, b in enumerate(blocks):
        b["start"] = round(t, 1)
        t += b["minutes"]
        if b["kind"] == "nap":
            continue
        a = ACTIVITIES[b["kind"]]
        b["words_to_child"] = int(round(to_child * weight[i] / weight.sum()))
        b["words_overheard"] = int(round(overheard * over_w[i] / over_w.sum()))
        b["utterances_to_child"] = int(round(b["words_to_child"] / B["utt"]))
        b["turns"] = int(round(B["turns"] * weight[i] / weight.sum()))
        b["quiet"] = a["quiet"]
        b["in_view"] = a["view"]
        b["voices"] = VOICES
        b["shares"] = {k: B[k] for k in ("single", "questions", "routines", "faces", "joint", "named_in_view", "absent")}
        b["song_minutes"] = round(B["music"] * b["minutes"] / awake_min * (2.0 if b["kind"] in ("play", "bath") else 0.3), 1)
    blocks.append(dict(kind="night", start=round(t, 1), minutes=600.0))
    return blocks


def summary(blocks):
    awake = [b for b in blocks if b["kind"] not in ("nap", "night")]
    return {"awake_hours": round(sum(b["minutes"] for b in awake) / 60, 1),
            "blocks": len(awake), "naps": sum(b["kind"] == "nap" for b in blocks),
            "words_to_child": sum(b["words_to_child"] for b in awake),
            "words_overheard": sum(b["words_overheard"] for b in awake),
            "turns": sum(b["turns"] for b in awake),
            "minutes_by_kind": {k: round(sum(b["minutes"] for b in awake if b["kind"] == k)) for k in ACTIVITIES}}


if __name__ == "__main__":
    band, seed = (sys.argv[1] if len(sys.argv) > 1 else "12-18m"), int(sys.argv[2]) if len(sys.argv) > 2 else 0
    day = plan(band, seed)
    for b in day:
        print(json.dumps({k: v for k, v in b.items() if k not in ("voices", "shares", "in_view")}))
    print(json.dumps(summary(day)))
