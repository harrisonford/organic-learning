"""The line's permanent record, as docs/loops/REGISTRO.md asks: the sources its pages cite and every run the system's journal keeps.
Both tables are made by this programme from what is already written (the pages, git, the journal); they add no reading and no result.
python -m experiments.lazo.record sources    # docs/loops/plasticidad/FUENTES.md: every DOI in the pages, its title from Crossref, which pages cite it and what they say of how it was read
python -m experiments.lazo.record attempts   # docs/loops/plasticidad/INTENTOS.md: every unit of this line in the journal: when, how long, memory, how it ended, the order, the commit before it, its page"""
import datetime
import json
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

DOCS, CACHE, BRANCH = Path("docs/loops/plasticidad"), Path("out/lazo/record/crossref.json"), "loop/plasticidad/lazo-cerrado"
MADE = ("FUENTES.md", "INTENTOS.md")
NONE = "no lo dice"
DOI = re.compile(r"https://doi\.org/(?:[^\s()>\]\"`]|\([^\s()]*\))+")      # a DOI may hold a pair of brackets, as 10.1016/s0896-6273(03)00641-x
sh = lambda *a: subprocess.run(a, capture_output=True, text=True).stdout
number = lambda p: (int(re.sub(r"\D", "", p.stem) or 0), p.stem)
pages = lambda: sorted((p for p in DOCS.glob("*.md") if p.name not in MADE), key=number)
cell = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).replace("|", "/").strip()


def read(near):
    """what the words around a citation say of how it was read"""
    whole = re.search(r"textos? (entero|completo|abierto)s?|le[ií]d[oa] (enter|complet)[oa]|le[ií]d[oa] por partes|PMC\d", near, re.I)
    if whole:
        return "texto completo" + (", por un ayudante" if "ayudante" in near else "")
    if re.search(r"res[uú]men(es)?|abstract", near, re.I):
        return "resumen"
    return "PubMed, sin decir cuánto" if re.search("pubmed", near, re.I) else NONE


def crossref(dois):
    got = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    for d in dois:
        if d in got:
            continue
        try:
            q = urllib.request.Request("https://api.crossref.org/works/" + urllib.parse.quote(d, safe="/"), headers={"User-Agent": "bibliography-check/1.0"})
            m = json.load(urllib.request.urlopen(q, timeout=20))["message"]
            got[d] = dict(title=(m.get("title") or [""])[0], where=(m.get("container-title") or [m.get("institution", [{}])[0].get("name", "") if m.get("institution") else m.get("publisher", "")])[0],
                          year=(m.get("issued", {}).get("date-parts") or [[None]])[0][0], names=[a.get("family") or a.get("name", "") for a in m.get("author", [])], kind=m.get("type", ""))
        except Exception as e:                                       # not in Crossref (an arXiv DOI), or no network: left pending
            got[d] = dict(error=type(e).__name__)
        time.sleep(.1)
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(got, indent=1, ensure_ascii=False))
    return got


def sources():
    cited, first, day = {}, {}, None
    for p in pages():
        lines, head = p.read_text().split("\n"), 0
        for i, line in enumerate(lines):
            if line.startswith(("#", "**")):
                head = i                                              # where the section or the paragraph with a bold lead begins
            for m in DOI.finditer(line):
                d = m.group().rstrip(".,;:")[len("https://doi.org/"):]
                label = re.search(r"\[([^\]]+)\]\($", line[:m.start()]) or re.search(r"([A-ZÁÉÍÓÚ][\w-]+(?: y otros| y [A-ZÁÉÍÓÚ][\w-]+)?,? \d{4})[^.]{0,60}$", line[:m.start()])
                how = read(line[max(0, m.start() - 250):m.end() + 250])
                how = read(line) if how == NONE else how
                if how == NONE and read(" ".join(lines[max(head, i - 12):i])) != NONE:
                    how = read(" ".join(lines[max(head, i - 12):i])) + " (lo dice su sección, no la cita)"
                cited.setdefault(d, []).append((p.stem, cell(label.group(1)) if label else "", how))
    for line in sh("git", "log", "--reverse", "-p", "--format=@@@%cs", "--", str(DOCS)).split("\n"):
        if line.startswith("@@@"):
            day = line[3:]
        elif line.startswith("+"):
            for m in DOI.finditer(line):
                first.setdefault(m.group().rstrip(".,;:")[len("https://doi.org/"):], day)
    meta, rows = crossref(sorted(cited)), []
    for d, uses in cited.items():
        m, how = meta[d], {}
        for page, _, r in uses:
            if page not in how.setdefault(r, []):
                how[r].append(page)
        if "error" in m:
            names = sorted({u[1] for u in uses if u[1]})
            who, what = (names[0] if names else "pendiente"), "pendiente: el DOI no está en Crossref"
        else:
            n = [x for x in m["names"] if x]
            who = f"{n[0] if len(n) == 1 else n[0] + ' y ' + n[1] if len(n) == 2 else n[0] + ' y otros' if n else 'pendiente'}, {m['year'] or 'pendiente'}"
            what = f"{cell(m['title']) or 'pendiente'}. *{cell(m['where']) or 'pendiente'}*" + (" (sin revisión de pares)" if m["kind"] == "posted-content" else "")
        rows.append((who.lower(), f"| {who} | {what} | [{d}](https://doi.org/{d}) | {first.get(d, 'pendiente')} | " + " · ".join(f"{r}: {', '.join(v)}" for r, v in sorted(how.items())) + " |"))
    text = f"""# Fuentes de la línea de plasticidad

Cada fuente que citan las páginas de esta carpeta, como pide el [registro común](../REGISTRO.md). La hace un programa ([`record.py`](../../../experiments/lazo/record.py)) a partir de las páginas: no agrega lecturas.

- **Fuente, título y publicación** vienen de Crossref por el DOI. Son datos de catálogo, recogidos por programa: no dicen que la fuente se haya leído. El año es el de la primera publicación; puede diferir en uno del que usa la página (el del volumen).
- **Citada desde** es el día del primer commit de esta carpeta que trae el DOI.
- **Cómo se leyó** sale de las palabras de la página: las que rodean la cita (250 letras a cada lado), si no su párrafo, y si no las líneas anteriores de su sección (hasta 12; ahí lo marca). Dice *texto completo*, *resumen*, *PubMed, sin decir cuánto* o *no lo dice*. "No lo dice" queda pendiente de cotejo: la página no permite saber cuánto se leyó. Las citas de otra línea que una página repite cuentan como cita de esa página.
- El pasaje, la figura o la afirmación que se usó está en la página que cita, junto a la cita.

{len(rows)} fuentes en {len({u[0] for v in cited.values() for u in v})} páginas.

| Fuente | Título y publicación | DOI | Citada desde | Cómo se leyó, y en qué páginas |
|---|---|---|---|---|
""" + "\n".join(r for _, r in sorted(rows)) + "\n"
    (DOCS / "FUENTES.md").write_text(text)
    print(len(rows), "sources |", sum("error" in meta[d] for d in cited), "not in Crossref |", sum(any(u[2] == NONE for u in v) for v in cited.values()), "with a page that does not say how it was read")


def order(text):
    """the command of a run, without this machine's paths"""
    text = re.sub(r"^\[systemd-run\] ", "", text).rstrip(".")
    text = re.sub(r"\S*/bin/python3?( -B)?", "python", text)
    text = re.sub(r"/\S*/f03/f03\b", "CARPETA", text)
    return re.sub(r"(?<![\w.])/(home|tmp|run|srv)/\S+", "RUTA", text)


def attempts():
    runs, last = [], {}
    for line in sh("journalctl", "--user", "--no-pager", "-o", "json", "-u", "organic-plasticidad-*").split("\n"):
        if not line:
            continue
        d = json.loads(line)
        m, unit = d.get("MESSAGE"), d.get("USER_UNIT") or d.get("UNIT") or ""
        if not isinstance(m, str) or not unit.startswith("organic-plasticidad-"):
            continue
        when = datetime.datetime.fromtimestamp(int(d["__REALTIME_TIMESTAMP"]) / 1e6).astimezone()
        if m.startswith("Started "):
            last[unit] = dict(unit=unit[len("organic-plasticidad-"):-len(".service")], start=when, order=order(m[len("Started "):]), end="", wall="", peak="")
            runs.append(last[unit])
        elif unit in last:
            r, m = last[unit], m.split(": ", 1)[-1]
            if m.startswith("Consumed"):
                r["wall"] = (re.search(r"over (.+?) wall clock", m) or [0, ""])[1]
                r["peak"] = (re.search(r", (\S+) memory peak", m) or [0, ""])[1]
                r["end"] = r["end"] or "terminó"
            elif "oom-kill" in m or "OOM killer" in m:
                r["end"] = "interrumpida: pasó su tope de memoria"
            elif "runtime time limit" in m or "result 'timeout'" in m:
                r["end"] = "interrumpida: llegó a su límite de tiempo"
            elif "code=exited" in m:
                r["end"] = "falló: el programa salió con error " + (re.search(r"status=(\d+)", m) or [0, "?"])[1]
            elif "code=killed" in m and not r["end"]:
                r["end"] = "interrumpida: detenida con una señal " + (re.search(r"status=(\d+/\w+)", m) or [0, "?"])[1]
    texts, born = {p: p.read_text() for p in pages() if p.stem[0] == "L" and p.stem[1:].isdigit()}, {}
    for p in texts:
        born[p] = (sh("git", "log", "--diff-filter=A", "--format=%cI", "--", str(p)).split() or [""])[-1]
    rows = []
    for r in runs:
        mods = re.findall(r"experiments\.lazo\.(\w+)", r["order"]) + (re.findall(r'"(\w+) ', r["order"]) if "lazo.batch" in r["order"] else [])
        n = re.fullmatch(r"vuelta(\d+)", r["unit"])
        page = [p for p, t in texts.items() if n and re.search(rf"vuelta{n[1]}\b", t)] if n else []
        for mod in mods:
            k = re.fullmatch(r"l(\d+)\w?", mod)
            page = page or [p for p in texts if k and p.stem in (f"L{k[1]}", f"L{int(k[1])}", f"L{int(k[1]):02d}")]
        page = page or [p for p in texts if any(m != "batch" and re.search(rf"\b{m}\b", texts[p]) for m in mods)][:1]
        commit = sh("git", "log", "-1", f"--before={r['start'].isoformat()}", "--format=%h", BRANCH).strip() or "—"
        before = [f"[{p.stem}]({p.name})" + ("" if born[p] and born[p] < r["start"].isoformat() else " (página posterior a la corrida)") for p in page[:3]]
        alive = not r["end"] and sh("systemctl", "--user", "is-active", f"organic-plasticidad-{r['unit']}.service").strip() == "active"
        rows.append(f"| {r['unit']} | {r['start']:%d-%m %H:%M} | {r['wall'] or '—'} | {r['peak'] or '—'} | {r['end'] or ('corriendo' if alive else 'sin cierre en el registro')} | `{cell(r['order'])}` | {commit} | {', '.join(before) or '—'} |")
    assert not any(re.search(r"/home/|/tmp/", x) for x in rows), "a path of this machine is left in an order"
    text = f"""# Intentos de la línea de plasticidad

Cada corrida de esta línea que guarda el registro del sistema de la máquina, como pide el [registro común](../REGISTRO.md): también las que fallaron, las que se interrumpieron y los ensayos cortos. La hace un programa ([`record.py`](../../../experiments/lazo/record.py)); no agrega resultados.

- **Empezó, duró, memoria y cómo terminó** vienen del registro del sistema (día-mes y hora local). "Terminó" dice que el programa llegó al final, no que la predicción se cumpliera: eso está en la página. Una interrupción no cuenta como evidencia.
- **Orden** es lo que se corrió, con `CARPETA` en lugar de la carpeta de vidas de la línea Fable y `python` por el intérprete. Las semillas (cordones) van en la orden; cuando no van, son las que el programa trae por defecto y la página las dice.
- **Commit antes** es el último commit de la rama de trabajo de esta línea (`{BRANCH}`, en su clon de la máquina compartida) antes de empezar. Lo que corrió es el árbol de trabajo de ese momento. La rama publicada es la del PR, que recibe los mismos archivos después, con otros commits.
- **Página** es la que nombra esa corrida o su programa; ahí están la pregunta, la predicción, el resultado contra ella y lo que quedó sin medir. Si el primer commit de la página es posterior a la corrida, lo dice.
- Los datos por corrida quedan en el clon de la línea, en `out/lazo/<programa>/` (no se publican). Los ensayos cortos escriben en `out/tmp/` y se borran al revisarlos: su resultado es la línea que la página cita.
- Lo que se pidió y no llegó a empezar (una orden detenida mientras esperaba memoria, o que no partió porque su commit no estaba) no está en el registro del sistema y no aparece aquí.

{len(rows)} corridas desde el {runs[0]['start']:%d-%m-%Y}.

| Intento | Empezó | Duró | Memoria | Cómo terminó | Orden | Commit antes | Página |
|---|---|---|---|---|---|---|---|
""" + "\n".join(rows) + "\n"
    (DOCS / "INTENTOS.md").write_text(text)
    ends = {}
    for r in rows:
        ends[r.split(" | ")[4].split(":")[0]] = ends.get(r.split(" | ")[4].split(":")[0], 0) + 1
    print(len(rows), "runs |", ends, "| without a page:", sum(r.endswith("| — |") for r in rows))


if __name__ == "__main__":
    dict(sources=sources, attempts=attempts)[sys.argv[1]]()
