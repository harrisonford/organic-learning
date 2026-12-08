"""(kept from out/tmp/docv2/gen.py, 2026-12-07) Build update_doc requests that bring the paper's Google Doc to docs/paper/DRAFT_EMERGENCE.md, in place.
Idempotent: run on a fresh read_doc JSON; prints the operations still needed, highest index first, up to a budget.
    python gen.py DOC.json [budget_chars] > req.json
"""
import difflib, json, re, sys

DRAFT = "/home/archkris/organic-learning/docs/paper/DRAFT_EMERGENCE.md"
doc = json.load(open(sys.argv[1]))
budget = int(sys.argv[2]) if len(sys.argv) > 2 else 14000
if isinstance(doc, list):  # a saved tool result: [{"type": "text", "text": "..."}]
    doc = json.loads(doc[0]["text"])
if isinstance(doc.get("content"), dict):
    doc = doc["content"]
if "tabs" in doc:
    body = doc["tabs"][0]["documentTab"]["body"]["content"]
else:
    body = doc["body"]["content"]
rev = doc.get("revisionId")


def u16(s):
    return len(s.encode("utf-16-le")) // 2


def md_runs(s):
    """markdown inline -> (plain text, [(start, end, 'bold'|'italic')]) in UTF-16 units; backticks dropped."""
    s = s.replace("`", "")
    out, spans, i, bold_at, ital_at = [], [], 0, None, None
    pos = 0
    while i < len(s):
        if s.startswith("**", i):
            if bold_at is None:
                bold_at = pos
            else:
                spans.append((bold_at, pos, "bold")); bold_at = None
            i += 2
            continue
        if s[i] == "*" and (ital_at is not None or (i + 1 < len(s) and s[i + 1] != " ")):
            if ital_at is None:
                ital_at = pos
            else:
                spans.append((ital_at, pos, "italic")); ital_at = None
            i += 1
            continue
        out.append(s[i]); pos += u16(s[i]); i += 1
    return "".join(out), spans


# ---------------------------------------------------------------- the draft, as blocks
lines = open(DRAFT).read().split("\n")
blocks, i = [], 0
while i < len(lines):
    l = lines[i]
    if not l.strip():
        i += 1; continue
    if l.startswith("#"):
        blocks.append(("h", l.lstrip("#").strip())); i += 1; continue
    if l.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].startswith("|"):
            cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            if not all(set(c) <= set("-: ") for c in cells):
                rows.append(cells)
            i += 1
        blocks.append(("t", rows)); continue
    m = re.match(r"^(\d+\.|-) +(.*)", l)
    if m:
        txt = [m.group(2)]; i += 1
        while i < len(lines) and lines[i].startswith("  ") and lines[i].strip():
            txt.append(lines[i].strip()); i += 1
        blocks.append(("li", " ".join(txt))); continue
    txt = [l.strip()]; i += 1
    while i < len(lines) and lines[i].strip() and not lines[i].startswith(("#", "|")) and not re.match(r"^(\d+\.|-) +", lines[i]):
        txt.append(lines[i].strip()); i += 1
    blocks.append(("p", " ".join(txt)))

fixed = []
for k, v in blocks:
    if k in ("p", "li"):
        v = v.replace(" [the two-hour reading is running]", "")
        if v.startswith("**Draft 2 of the emergence paper"):
            v = ("**Draft 2 of the emergence paper, 2026-12-07: every number run again on the standard head of 2026-12-06. Not for circulation.** "
                 "The frame of the paper (the ladder now begins with prey and hunger) is still to be rewritten; this draft changes the numbers and what is said to be given. "
                 "The figures are still those of draft 1 and are to be redrawn. The dated record is docs/EXPERIMENT_ORIENTING.md and docs/PAPER_DATA_V2.md; what may be claimed is kept in docs/PUBLISH.md.")
        assert "[running" not in v and "[Running" not in v, v[:80]
    fixed.append((k, v))
blocks = fixed
i0 = next(k for k, b in enumerate(blocks) if b[0] == "h" and b[1] == "Abstract")
head_note = blocks[1]
blocks = [blocks[0], ("p", "Draft 2, 2026-12-07"), head_note] + blocks[i0:]

# ---------------------------------------------------------------- the Doc, as elements
els = []
prev_img = False
for e in body:
    if "paragraph" in e:
        p = e["paragraph"]
        text = "".join(r.get("textRun", {}).get("content", "") for r in p["elements"])
        img = any("inlineObjectElement" in r for r in p["elements"])
        style = p.get("paragraphStyle", {}).get("namedStyleType", "NORMAL_TEXT")
        kind = "h" if style.startswith("HEADING") or style == "TITLE" else ("li" if "bullet" in p else "p")
        first_bold = bool(p["elements"][0].get("textRun", {}).get("textStyle", {}).get("bold")) if p["elements"] else False
        els.append({"kind": "img" if img else ("cap" if prev_img else kind), "text": text.rstrip("\n"), "s": e["startIndex"], "e": e["endIndex"], "bold0": first_bold})
        prev_img = img
    elif "table" in e:
        rows = []
        for tr in e["table"]["tableRows"]:
            row = []
            for tc in tr["tableCells"]:
                ps = [c for c in tc["content"] if "paragraph" in c]
                t = "".join(r.get("textRun", {}).get("content", "") for c in ps for r in c["paragraph"]["elements"]).rstrip("\n")
                b0 = bool(ps[0]["paragraph"]["elements"][0].get("textRun", {}).get("textStyle", {}).get("bold"))
                row.append({"text": t, "s": ps[0]["startIndex"], "e": ps[-1]["endIndex"], "bold0": b0, "npar": len(ps)})
            rows.append(row)
        els.append({"kind": "t", "rows": rows, "s": e["startIndex"], "e": e["endIndex"]})
        prev_img = False
    else:
        prev_img = False

norm = lambda s: re.sub(r"[‘’]", "'", re.sub(r"[“”]", '"', s))


def key_d(b):
    return "TABLE" if b[0] == "t" else norm(md_runs(b[1])[0])[:28]


def key_e(x):
    return "TABLE" if x["kind"] == "t" else norm(x["text"])[:28]


# the references are left as they are (one a paragraph, set by hand in the Doc), and so are empty paragraphs
iref = next((k for k, x in enumerate(els) if x["kind"] == "h" and x["text"].startswith("References")), len(els))
els = els[:iref]
jref = next((k for k, b in enumerate(blocks) if b[0] == "h" and b[1].startswith("References")), len(blocks))
blocks = blocks[:jref]
live = [x for x in els if x["kind"] not in ("img", "cap") and (x["kind"] == "t" or x["text"].strip())]
sm = difflib.SequenceMatcher(None, [key_e(x) for x in live], [key_d(b) for b in blocks], autojunk=False)
ops = []  # (index it acts at, description, requests)


def style_reqs(start, text, spans, base_bold=False):
    n = u16(text)
    if n == 0:
        return []
    r = [{"updateTextStyle": {"range": {"startIndex": start, "endIndex": start + n}, "textStyle": {"bold": base_bold, "italic": False}, "fields": "bold,italic"}}]
    for a, b, kind in spans:
        if b > a:
            r.append({"updateTextStyle": {"range": {"startIndex": start + a, "endIndex": start + b}, "textStyle": {kind: True}, "fields": kind}})
    return r


def replace_par(x, mdtext, heading=False):
    text, spans = md_runs(mdtext)
    if norm(text) == norm(x["text"]):
        return None
    if "--diff" in sys.argv:
        A, B = norm(x["text"]), norm(text)
        k = next((q for q in range(min(len(A), len(B))) if A[q] != B[q]), min(len(A), len(B)))
        sys.stderr.write("  DIFF at %d | doc: %r | draft: %r\n" % (x["s"], A[max(0, k - 30):k + 60], B[max(0, k - 30):k + 60]))
    reqs = []
    if x["e"] - 1 > x["s"]:
        reqs.append({"deleteContentRange": {"range": {"startIndex": x["s"], "endIndex": x["e"] - 1}}})
    reqs.append({"insertText": {"location": {"index": x["s"]}, "text": text}})
    if not heading:
        reqs += style_reqs(x["s"], text, spans)
    return (x["s"], "replace: " + text[:50], reqs)


def table_ops(x, rows):
    out = []
    R, C = len(x["rows"]), len(x["rows"][0])
    if C != len(rows[0]):
        return [(x["s"], "TABLE WITH OTHER COLUMNS: by hand", [])]
    if R < len(rows):  # add rows at the end, one a round
        return [(x["s"], f"table: add {len(rows) - R} row(s)", [{"insertTableRow": {"tableCellLocation": {"tableStartLocation": {"index": x["s"]}, "rowIndex": R - 1, "columnIndex": 0}, "insertBelow": True}}] * (len(rows) - R))]
    if R > len(rows):
        return [(x["s"], "table: delete a row", [{"deleteTableRow": {"tableCellLocation": {"tableStartLocation": {"index": x["s"]}, "rowIndex": R - 1, "columnIndex": 0}}}])]
    for r in range(R - 1, -1, -1):
        for c in range(C - 1, -1, -1):
            cell = x["rows"][r][c]
            text, spans = md_runs(rows[r][c])
            if norm(text) == norm(cell["text"]):
                continue
            reqs = []
            if cell["e"] - 1 > cell["s"]:
                reqs.append({"deleteContentRange": {"range": {"startIndex": cell["s"], "endIndex": cell["e"] - 1}}})
            if text:
                reqs.append({"insertText": {"location": {"index": cell["s"]}, "text": text}})
                hdr = x["rows"][0][0]["bold0"] if r == 0 else False
                if hdr or spans or cell["bold0"]:
                    reqs += style_reqs(cell["s"], text, spans, base_bold=hdr)
            out.append((cell["s"], f"cell {r},{c}: " + text[:30], reqs))
    return out


def new_table(at, rows, bold_header):
    R, C = len(rows), len(rows[0])
    reqs = [{"insertTable": {"rows": R, "columns": C, "location": {"index": at}}},
            {"updateParagraphStyle": {"range": {"startIndex": at + 3 + R * (2 * C + 1), "endIndex": at + 4 + R * (2 * C + 1)}, "paragraphStyle": {"namedStyleType": "NORMAL_TEXT"}, "fields": "namedStyleType"}}]
    for r in range(R - 1, -1, -1):
        for c in range(C - 1, -1, -1):
            text, spans = md_runs(rows[r][c])
            if not text:
                continue
            idx = at + 4 + r * (2 * C + 1) + 2 * c
            reqs.append({"insertText": {"location": {"index": idx}, "text": text}})
            reqs += style_reqs(idx, text, spans, base_bold=(bold_header and r == 0))
    return reqs


def insert_blocks(after, before, new):
    """new draft blocks between two live Doc elements: paragraphs first (as one insert before `before`), a table when it is next."""
    if not new:
        return []
    if new[0][0] == "t":
        if after is None or after["kind"] == "t":
            return [(0, "A TABLE WITH NO PARAGRAPH BEFORE IT: by hand", [])]
        return [(after["e"] - 1, "new table", new_table(after["e"] - 1, new[0][1], bold_header=False))]
    pars = []
    for b in new:
        if b[0] == "t":
            break
        pars.append(b)
    at = before["s"]
    reqs, pos, text_all = [], at, ""
    styles = []
    for b in pars:
        text, spans = md_runs(b[1])
        styles.append((pos, text, spans))
        text_all += text + "\n"
        pos += u16(text) + 1
    reqs.append({"insertText": {"location": {"index": at}, "text": text_all}})
    reqs.append({"updateParagraphStyle": {"range": {"startIndex": at, "endIndex": pos}, "paragraphStyle": {"namedStyleType": "NORMAL_TEXT"}, "fields": "namedStyleType"}})
    reqs.append({"updateTextStyle": {"range": {"startIndex": at, "endIndex": pos - 1}, "textStyle": {"weightedFontFamily": {"fontFamily": "EB Garamond", "weight": 400}}, "fields": "weightedFontFamily"}})  # new paragraphs take the Doc's font (set before bold and italic)
    for (p0, text, spans), b in zip(styles, pars):
        if b[0] == "h":  # a new heading: its style, and its own bold
            reqs.append({"updateParagraphStyle": {"range": {"startIndex": p0, "endIndex": p0 + u16(text) + 1}, "paragraphStyle": {"namedStyleType": "HEADING_2"}, "fields": "namedStyleType"}})
        else:
            reqs += style_reqs(p0, text, spans)
    return [(at, f"insert {len(pars)} paragraph(s): " + md_runs(pars[0][1])[0][:40], reqs)]


for tag, a0, a1, b0, b1 in sm.get_opcodes():
    if tag == "equal":
        for x, b in zip(live[a0:a1], blocks[b0:b1]):
            if b[0] == "t":
                ops += table_ops(x, b[1])
            else:
                o = replace_par(x, b[1], heading=(b[0] == "h"))
                if o:
                    ops.append(o)
    else:
        xs, bs = live[a0:a1], blocks[b0:b1]
        n = min(len(xs), len(bs))
        pair_ok = all((x["kind"] == "t") == (b[0] == "t") for x, b in zip(xs[:n], bs[:n]))
        if not pair_ok:
            ops.append((xs[0]["s"] if xs else 0, "MISALIGNED (table against text): by hand: " + str([key_e(x) for x in xs]) + " / " + str([key_d(b) for b in bs]), []))
            continue
        for x, b in zip(xs[:n], bs[:n]):
            if b[0] == "t":
                ops += table_ops(x, b[1])
            else:
                o = replace_par(x, b[1], heading=(b[0] == "h"))
                if o:
                    ops.append(o)
        if len(bs) > n:
            after = xs[n - 1] if n else (live[a0 - 1] if a0 else None)
            before = live[a1] if a1 < len(live) else None
            if before is None:
                ops.append((0, "INSERT AT THE END: by hand", []))
            else:
                # an image or caption may sit between: insert right after `after` when the next Doc element is not `before`
                ops += insert_blocks(after, before, bs[n:])
        for x in xs[n:]:
            if x["kind"] == "t":
                ops.append((x["s"], "delete a table", [{"deleteContentRange": {"range": {"startIndex": x["s"], "endIndex": x["e"]}}}]))
            else:
                ops.append((x["s"], "delete: " + x["text"][:50], [{"deleteContentRange": {"range": {"startIndex": x["s"], "endIndex": x["e"]}}}]))

ops.sort(key=lambda o: (-o[0], 0 if o[1].startswith(("replace", "cell")) else 1))
todo = [o for o in ops if o[2]]
hand = [o for o in ops if not o[2]]
chosen, size = [], 0
for o in todo:
    s = len(json.dumps(o[2]))
    if chosen and size + s > budget:
        break
    chosen.append(o); size += s
sys.stderr.write(f"revision {rev}\nops still needed: {len(todo)} (by hand: {len(hand)}); this batch: {len(chosen)}, {size} chars\n")
for o in hand:
    sys.stderr.write("  BY HAND at %d: %s\n" % (o[0], o[1]))
for o in chosen:
    sys.stderr.write("  %6d %s\n" % (o[0], o[1]))
if "--all" in sys.argv:
    for o in todo:
        sys.stderr.write("  ALL %6d %s\n" % (o[0], o[1]))
print(json.dumps({"requests": [r for o in chosen for r in o[2]], "writeControl": {"requiredRevisionId": rev}}, ensure_ascii=False, separators=(",", ":")))
