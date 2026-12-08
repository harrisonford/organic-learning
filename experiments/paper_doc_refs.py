"""Bring the Doc's reference list (one reference a paragraph) to hold the entries below: build one guarded batch from
a fresh read_doc JSON. Idempotent: an entry whose first words are already a paragraph of the list is skipped.
    python refs.py DOC.json > refreq.json 2> refplan.txt
"""
import json, re, sys

NEW = [
    "Budick & O'Malley 2000, J Exp Biol 203:2565 (the larval zebrafish's swimming, turning and prey capture).",
    "Caron, Ruta, Abbott & Axel 2013, Nature 497:113 (random convergence of inputs in the fly's mushroom body).",
    "Cook et al. 2019, Nature 571:63 (the connectomes of both sexes of *C. elegans*).",
    "Goodman, Hall, Avery & Lockery 1998, Neuron 20:763 (graded signals in the neurons of *C. elegans*).",
    "Hige, Aso, Modi, Rubin & Turner 2015, Neuron 88:985 (plasticity gated by dopamine at the Kenyon cells' output synapses).",
    "Liu, Kidd, Dobosiewicz & Bargmann 2018, Cell 175:57 (calcium action potentials in a neuron of *C. elegans*).",
    "Oldfield et al. 2020, eLife 9:e56619 (experience and prey capture in the larval zebrafish).",
    "Randi, Sharma, Dvali & Leifer 2023, Nature 623:406 (how signals travel between the neurons of *C. elegans*).",
    "Sasakura & Mori 2013, Curr Opin Neurobiol 23:92 (learning and memory in *C. elegans*).",
    "Schlegel et al. 2024, Nature 634:139 (the cell types of the fly's brain).",
    "Witvliet et al. 2021, Nature 596:257 (the worm's brain wired across development, eight animals).",
]
REPLACE = {"Dorkenwald et al. 2024": "Dorkenwald et al. 2024, Nature 634:124 (the wiring diagram of an adult fly's brain)."}

doc = json.load(open(sys.argv[1]))
if isinstance(doc, list):
    doc = json.loads(doc[0]["text"])
if isinstance(doc.get("content"), dict):
    doc = doc["content"]
body = doc["tabs"][0]["documentTab"]["body"]["content"] if "tabs" in doc else doc["body"]["content"]
rev = doc.get("revisionId")
u16 = lambda s: len(s.encode("utf-16-le")) // 2


def plain(s):
    """markdown *italic* -> (text, [(start, end)] in UTF-16 units)"""
    out, spans, pos, at = "", [], 0, None
    for ch in s:
        if ch == "*":
            if at is None:
                at = pos
            else:
                spans.append((at, pos)); at = None
            continue
        out += ch; pos += u16(ch)
    return out, spans


paras, inref = [], False
for e in body:
    if "paragraph" not in e:
        continue
    p = e["paragraph"]
    text = "".join(r.get("textRun", {}).get("content", "") for r in p["elements"])
    style = p.get("paragraphStyle", {}).get("namedStyleType", "NORMAL_TEXT")
    if style.startswith("HEADING"):
        inref = text.strip().startswith("References")
        continue
    if inref and text.strip():
        paras.append({"text": text.rstrip("\n"), "s": e["startIndex"], "e": e["endIndex"]})
assert len(paras) > 10, "the reference list was not found as paragraphs"
key = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("ö", "o").replace("è", "e"))
ops = []  # (index, description, requests)
for old, new in REPLACE.items():
    hit = [p for p in paras if p["text"].startswith(old)]
    if hit and hit[0]["text"] != new:
        p = hit[0]
        ops.append((p["s"], f"replace: {p['text'][:50]}", [{"deleteContentRange": {"range": {"startIndex": p["s"], "endIndex": p["e"] - 1}}},
                                                          {"insertText": {"location": {"index": p["s"]}, "text": new}}]))
for md in NEW:
    text, spans = plain(md)
    if any(p["text"][:24] == text[:24] for p in paras):
        continue
    before = [p for p in paras if key(p["text"]) < key(text)]
    assert before, text
    before = [max(before, key=lambda p: key(p["text"]))]  # the entry it follows in the alphabet, wherever notes sit in the list
    at = before[-1]["e"] - 1  # the end of the paragraph before, ahead of its newline
    s0 = at + 1
    reqs = [{"insertText": {"location": {"index": at}, "text": "\n" + text}},
            {"updateTextStyle": {"range": {"startIndex": s0, "endIndex": s0 + u16(text)}, "textStyle": {"italic": False, "bold": False, "weightedFontFamily": {"fontFamily": "EB Garamond"}},
                                 "fields": "italic,bold,weightedFontFamily"}}]
    for a, b in spans:
        reqs.append({"updateTextStyle": {"range": {"startIndex": s0 + a, "endIndex": s0 + b}, "textStyle": {"italic": True}, "fields": "italic"}})
    ops.append((at, f"insert after '{before[-1]['text'][:40]}': {text[:50]}", reqs, key(text)))
ops.sort(key=lambda o: (o[0], o[3] if len(o) > 3 else ""), reverse=True)  # highest index first; at one index the later in the alphabet first
for o in ops:
    print(o[0], o[1], file=sys.stderr)
print(f"reference paragraphs: {len(paras)}; ops still needed: {len(ops)}", file=sys.stderr)
print(json.dumps({"requests": [r for o in ops for r in o[2]], "writeControl": {"requiredRevisionId": rev}}))
