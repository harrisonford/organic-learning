"""The partner's talk measured against caregivers' (2026-11-30 16:55; docs/CHILDHOOD_DATA.md section 2: the local chat model
as a caregiver is held to real child-directed speech's statistics; the first partner session took up the child's word
once in eleven turns, VISION.md 09:53).

World side only: no brain. For SCENES pictures (their captions stand for what the partner sees) and three cases (the
child typed a word that is in the picture, a word that is not, nothing), the partner says a turn with the old
instructions (experiments/partner_session.py as of 09:53) and with new ones: the same rules plus EXAMPLES utterances of
real talk to young children from AO-CHILDES (the youngest part of the age-ordered file, drawn afresh for every turn).
Measured: words a turn, single-word turns, questions, the child's word taken up when it fits (a recast or expansion),
and when it does not (the partner should then name what is there). The targets are the caregivers' numbers
(docs/RESEARCH_CHILDHOOD_INPUT.md: about 3.5-4 words an utterance at 12-18 months, about 9% single words, a third to a
half questions; recasts of the child's word are the rule in contingent talk).

    python experiments/partner_prompt_lab.py
"""
import json, os, random, re, sys, urllib.request

E = os.environ.get
SCENES, EXAMPLES, YOUNG = int(E("SCENES", 30)), int(E("EXAMPLES", 12)), int(E("YOUNG", 15000))
VERSIONS = E("VERSIONS", "old,new").split(",")
URL = E("PARENT_URL", "http://127.0.0.1:8791/v1/chat/completions")
r = random.Random(0)

text = " ".join(l.strip() for i, l in enumerate(open(os.path.expanduser("~/datasets/childes_text/aochildes_100M.txt"))) if i < YOUNG)
utts = [u.strip() for u in re.split(r"(?<=[.?!])\s+", text) if 1 <= len(u.split()) <= 12]
caps = []
for l in open(os.path.expanduser("~/datasets/spokencoco/cochlea.jsonl")):
    if r.random() < 0.0005:
        caps.append(json.loads(l)["text"].lower())
caps = caps[:SCENES * 2]
NOUNS = set("dog cat horse bird cow sheep elephant bear zebra giraffe pizza cake banana apple orange sandwich donut broccoli carrot train bus car truck boat airplane plane bicycle bike motorcycle skateboard surfboard kite umbrella bench bed couch chair table toilet laptop phone clock vase book teddy frisbee ball tennis skis snow beach kitchen man woman boy girl baby street water tree grass food plate cup".split())

OLD = ("You are a warm parent looking at a picture with your baby (about 15 months old). The picture shows: {scene}. "
       "Speak the way parents talk to babies: one short turn, 1 to 6 words, sometimes just a word or 'look!'. "
       "{child} Talk about what is in the picture. Lower case, no quotes, no emojis, no stage directions.")
OLD_TAKE = "Your baby just typed the word '{w}'. If it fits the picture, take it up happily and add a little (yes, a dog! a big dog). If not, gently name something in the picture."
OLD_NONE = "Your baby has not said anything yet. Say something new about the picture."
NEW = ("You are the main caregiver of a baby of about 15 months, looking at a picture together. The picture shows: {scene}. "
       "Here is how real parents talk to babies this age (from recordings):\n{examples}\n"
       "Say ONE turn the way they do: short (usually 2 to 5 words, sometimes a single word), often a question (what's that? "
       "where's the ...?), about what is in the picture. {child} Lower case. No quotes, no emojis, no actions in brackets.")
NEW_TAKE = ("Your baby just said '{w}'. If '{w}' is in the picture, say '{w}' back to the baby and add one thing about it "
            "(a dog! a big brown dog. or: yes, the dog. is he sleeping?). If it is not in the picture, name what is there instead.")
NEW_NONE = "Your baby is quiet, looking. Draw its attention to one thing in the picture, or ask about it."


def ask(system, recent, user=None):
    body = {"messages": [{"role": "system", "content": system},
                         {"role": "user", "content": user or ("you said before: " + (" / ".join(recent[-3:]) or "-") + ". say your next turn now")}],
            "max_tokens": 24, "temperature": 0.9}
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    t = json.load(urllib.request.urlopen(req, timeout=30))["choices"][0]["message"]["content"]
    return " ".join("".join(c for c in t.lower() if c.isalpha() or c in " '!?,.").split())[:80]


NEW2 = ("You are the main caregiver of a baby of about 15 months. You are looking at a picture together; it shows: {scene}. "
        "You talk the way parents talk to babies: one short turn, usually 2 to 5 words, sometimes one word, sometimes a "
        "question. When the baby says a word for something in the picture, you say that word back and add a little "
        "(baby: dog. you: a dog! a big dog.). When the baby says something that is not there, you name what is there "
        "(baby: cat. you: that's a horse.). When the baby is quiet, you show it one thing in the picture (look, a train!) "
        "or ask (where's the ball?). A few things real parents said to babies this age: {examples}. "
        "Lower case. Only your words: no quotes, no emojis, no actions.")


NEW3 = NEW2.replace("When the baby is quiet, you show it one thing in the picture (look, a train!) or ask (where's the ball?). ",
                    "When the baby is quiet, you show it one thing that is in this picture, or ask about one. ")


def turn(version, scene, w):
    if version == "new3":  # (16:54) no literal phrases for the quiet case: they were said back word for word
        ex = " / ".join(r.sample(utts, 4))
        user = f"baby: {w}." if w else "(the baby is quiet, looking at the picture)"
        return ask(NEW3.format(scene=scene, examples=ex), [], user=user)
    if version == "new2":  # (16:53) the child's word as the user's message; four real examples in the instructions
        ex = " / ".join(r.sample(utts, 4))
        user = f"baby: {w}." if w else "(the baby is quiet, looking at the picture)"
        return ask(NEW2.format(scene=scene, examples=ex), [], user=user)
    if version == "old":
        child = OLD_TAKE.format(w=w) if w else OLD_NONE
        return ask(OLD.format(scene=scene, child=child), [])
    child = NEW_TAKE.format(w=w) if w else NEW_NONE
    ex = "\n".join("- " + u for u in r.sample(utts, EXAMPLES))
    return ask(NEW.format(scene=scene, examples=ex, child=child), [])


rows = []
for i in range(SCENES):
    scene = caps[i]
    present = [x for x in scene.split() if x in NOUNS]
    absent = [x for x in NOUNS if x not in scene.split()]
    cases = [("fits", present[0] if present else None), ("not", r.choice(sorted(absent))), ("none", None)]
    for version in VERSIONS:
        for case, w in cases:
            if case == "fits" and not w:
                continue
            said = turn(version, scene, w)
            words = re.findall(r"[a-z']+", said)
            rows.append(dict(version=version, case=case, w=w, scene=scene, said=said, n=len(words), q="?" in said,
                             took=bool(w) and w in words, named=any(x in words for x in present)))
            print(json.dumps(rows[-1]), flush=True)

real = [len(u.split()) for u in utts]
print(f"REAL (AO-CHILDES youngest {YOUNG} lines): words an utterance {sum(real) / len(real):.2f}; single {sum(x == 1 for x in real) / len(real):.2f}; "
      f"questions {sum('?' in u for u in utts) / len(utts):.2f}")
for v in VERSIONS:
    R = [x for x in rows if x["version"] == v]
    fits = [x for x in R if x["case"] == "fits"]
    nots = [x for x in R if x["case"] == "not"]
    print(f"{v.upper()}: words a turn {sum(x['n'] for x in R) / len(R):.2f}; single {sum(x['n'] == 1 for x in R) / len(R):.2f}; "
          f"questions {sum(x['q'] for x in R) / len(R):.2f}; the child's word taken up when it fits {sum(x['took'] for x in fits) / max(1, len(fits)):.2f} "
          f"(n={len(fits)}); when it does not, a thing in the picture named {sum(x['named'] for x in nots) / max(1, len(nots)):.2f}")
