"""The ideas line's register of sources and attempts (docs/loops/REGISTRO.md).
Sources: reads docs/loops/ideas/*.md and writes FUENTES.md there: every source the pages cite, where, and how each page says it was read. The card of each
DOI (authors, year, title, journal) comes from Crossref and is kept in fuentes.json; a card fetched so is not a reading. Which sources the line itself looked
up in PubMed (metadata and abstract) is cotejo.json, taken from the session's own log of tool results (DOI -> local day of the first call that returned it).
Attempts: writes INTENTOS.md: each program of experiments/ideas with its first and last commit, the pages that name it and its raw outputs kept in salidas/.
    fuentes.py            rebuilds both pages from the pages, the cards and the log already kept          fuentes.py fetch      also asks Crossref for missing cards
    fuentes.py fake       checks the reading of a made-up page
"""
import json
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parents[2] / "docs" / "loops" / "ideas"
LINK = re.compile(r"\[([^\]]+)\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)")
HOW = re.compile(r"(según PubMed[^.;()\]]*|de memoria[^.;()\]]*|sin verificar[^.;()\]]*|textos? (?:completos?|enteros?)[^.;()\]]*|solo el resumen|resúmenes|resumen|según la línea de [^.;()\]]*|leído por [^.;()\]]*|extracto[^.;()\]]*)", re.I)
OURS = ("github.com/harrisonford/organic-learning", "claude.ai")
MADE = ("FUENTES.md", "INTENTOS.md")
UNSAID = "no lo dice la página"
ALIAS = {"h6": "recorte"}          # outputs named after the idea and not after its program


def doi(url):
    m = re.match(r"https?://(?:dx\.)?doi\.org/(.+)", url)
    return urllib.parse.unquote(m.group(1)).lower() if m else None


def cites(name, text):
    """[(url, label, page, section, how the page says it was read)]"""
    got, section, lead = [], "", ""
    for line in text.split("\n"):
        if line.startswith("#"):
            section, lead = line.lstrip("# ").strip(), ""
            continue
        links = [(label, url) for label, url in LINK.findall(line) if not any(o in url for o in OURS)]
        said = HOW.findall(LINK.sub("", line))
        if not links:
            if said and re.search(r"según PubMed|de memoria", line, re.I):
                lead = "; ".join(dict.fromkeys(s.strip() for s in said))          # a line such as "According to PubMed, abstracts." heads what follows in its section
            continue
        how = "; ".join(dict.fromkeys(s.strip() for s in said)) or (f"{lead} (lo dice el encabezado de la sección)" if lead else UNSAID)
        got += [(url, label, name, section, how) for label, url in links]
    return got


def card(d):
    """authors, year, title, journal of a DOI, from Crossref"""
    req = urllib.request.Request("https://api.crossref.org/works/" + urllib.parse.quote(d, safe="/"), headers={"User-Agent": "research-register/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        m = json.load(r)["message"]
    who = [a.get("family") or a.get("name") or "?" for a in m.get("author", [])]
    year = (m.get("issued", {}).get("date-parts") or [[None]])[0][0]
    where = m.get("container-title") or [i.get("name", "?") for i in m.get("institution", [])] or ["?"]
    return dict(authors=who[:3] + (["et al."] if len(who) > 3 else []), year=year, journal=where[0],
                title=re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", (m.get("title") or ["?"])[0])).strip())


def short(c):
    a = c["authors"]
    return f"{a[0] if a else '?'}{' y ' + a[1] if len(a) == 2 else ' y otros' if len(a) > 2 else ''} {c['year']}"


def long(c):
    return f"{', '.join(c['authors'])} ({c['year']}). {c['title']}. *{c['journal']}*".replace("|", "/")


def page(rows, cards, checked):
    by = {}
    for url, label, name, section, how in rows:
        e = by.setdefault(doi(url) or url, dict(url=url, labels=[], where={}))
        e["labels"].append(re.sub(r"\s+", " ", label))
        e["where"].setdefault(name, []).append(how)
    name = lambda k: short(cards[k]) if k in cards else sorted(by[k]["labels"], key=len)[-1]
    told = sum(1 for k, e in by.items() if k not in checked and any("pubmed" in h.lower() for hs in e["where"].values() for h in hs))
    unused = sorted(set(checked) - set(by))
    out = ["# Fuentes de la línea de ideas", "",
           "Registro pedido por [REGISTRO.md](../REGISTRO.md). Lo arma `experiments/ideas/fuentes.py` desde las páginas de esta carpeta: cada fuente citada, dónde, y **cómo dice la página que se leyó**.", "",
           "- **Ficha:** autores, año, título y revista vienen de Crossref, pedidos por programa a partir del DOI (`fuentes.json`). Una ficha así no es una lectura.",
           "- **Cómo se leyó:** las palabras de la propia página (\"según PubMed, resumen\", \"de memoria\"). Si la página no lo dice, queda dicho aquí y está pendiente.",
           "- **Consulta registrada:** el día en que una consulta a PubMed o bioRxiv de esta línea devolvió los metadatos y el resumen de ese DOI (`cotejo.json`, sacado del registro de la propia sesión; hora de Chile). "
           "Esta línea no abrió ningún texto entero: todo lo suyo son resúmenes.",
           "- Lo que leyó otra línea se cita como de esa línea en la página que lo usa.", "",
           f"**{len(by)} fuentes** en {len({n for _, _, n, _, _ in rows})} páginas. {sum(k in checked for k in by)} con consulta registrada. "
           f"**Pendientes:** {sum(UNSAID in hs for e in by.values() for hs in e['where'].values())} usos en que la página no dice cómo se leyó "
           f"({sum(UNSAID in hs for k, e in by.items() if k not in checked for hs in e['where'].values())} de ellos sin consulta registrada), "
           f"y {told} fuentes que la página da como de PubMed sin consulta registrada en esta sesión.", "",
           "| Fuente | Ficha (Crossref, automática) | Dónde se usa y cómo dice la página que se leyó | Consulta registrada |", "|---|---|---|---|"]
    for k in sorted(by, key=lambda k: name(k).lower()):
        e = by[k]
        where = "<br>".join(f"[{n[:-3]}]({n}): " + " / ".join(dict.fromkeys(h)) for n, h in sorted(e["where"].items(), key=lambda kv: (len(kv[0]), kv[0])))
        out.append(f"| [{name(k)}]({e['url']}) | {long(cards[k]) if k in cards else 'pendiente' if doi(e['url']) else 'no es un DOI: enlace directo'} | {where.replace('|', '/')} | {checked.get(k, '')} |")
    if unused:
        out += ["", "## Buscadas y no citadas", "", "Una consulta las devolvió y ninguna página las usa: se miraron y se dejaron, o sirvieron solo para descartar algo.", "",
                "| Fuente | Ficha (Crossref, automática) | Consulta registrada |", "|---|---|---|"]
        out += [f"| [{short(cards[k]) if k in cards else k}](https://doi.org/{k}) | {long(cards[k]) if k in cards else 'pendiente'} | {checked[k]} |" for k in sorted(unused, key=lambda k: checked[k])]
    return "\n".join(out) + "\n", by


def attempts(pages, scripts, outputs, log):
    """the index of programs: commits, pages that name each, raw outputs kept (an output belongs to the program with the longest name its own name starts with)"""
    owner = {o: max((s for s in scripts if o.split(".")[0] == s or o.startswith(s + "_") or re.fullmatch(re.escape(s) + r"\d*\.\w+", o)), key=len, default=None) for o in outputs}
    owner.update({o: ALIAS[o.split("_")[0]] for o in outputs if owner[o] is None and ALIAS.get(o.split("_")[0]) in scripts})
    out = ["# Intentos de la línea de ideas", "",
           "Registro pedido por [REGISTRO.md](../REGISTRO.md). Lo arma `experiments/ideas/fuentes.py`. Un intento de esta línea es una cuenta chica con un programa de `experiments/ideas`.", "",
           "- **La pregunta, la predicción, lo que la mata y la hora** están en la página de la idea, escritas y subidas antes de mirar. El commit de esa subida es el de la página (`git log` de su archivo).",
           "- **El comando** está en el encabezado de cada programa; las semillas, dentro del programa.",
           "- **El resultado** está en la misma página, con lo que falló. Las ideas muertas quedan en el [README](README.md).",
           "- **La salida cruda** de cada cuenta está en [`salidas/`](salidas/), copiada del directorio de trabajo con las rutas privadas reemplazadas.", "",
           "| Programa | Primer commit | Último commit | Páginas que lo nombran | Salidas crudas |", "|---|---|---|---|---|"]
    for s in scripts:
        named = [f"[{n[:-3]}]({n})" for n, t in pages.items() if re.search(r"\b" + re.escape(s) + r"\.py\b", t)]
        mine = [f"[`{o}`](salidas/{o})" for o in outputs if owner[o] == s]
        out.append(f"| `{s}.py` | {log[s][-1]} | {log[s][0]} | {', '.join(named) or 'ninguna'} | {' '.join(mine) or 'no se guardó'} |")
    loose = [o for o in outputs if owner[o] is None]
    out += ["", "## Lagunas", "",
            f"- **{len(loose)} salidas sin programa emparejado por el nombre.** Son de las primeras cuentas (H1 a H6), cuyos archivos se nombraron por tanda y no por programa. "
            "Los números que importan están en las páginas de esas ideas: " + " ".join(f"[`{o}`](salidas/{o})" for o in loose),
            f"- **{sum(1 for s in scripts if not any(owner[o] == s for o in outputs))} programas sin salida guardada:** su resultado quedó solo en la página.",
            "- Hasta el 2 de enero de 2027 las salidas vivían en un directorio temporal. Desde ahora se copian a `salidas/` al cerrar cada cuenta.",
            "- Los resultados de robot que cito son de las otras líneas; sus datos están en sus ramas, y cada página dice de cuál."]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    if sys.argv[1:] == ["fake"]:
        text = "## Biología\n\nSegún PubMed, resúmenes.\n\n- Uno ([A y B 2003](https://doi.org/10.1016/s0896-6273(03)00641-x)).\n- Otro, de memoria ([C 2001](https://arxiv.org/abs/1)).\n## Otra\n- Suelto ([D](https://doi.org/10.1/x)) y [la línea](https://github.com/harrisonford/organic-learning/pull/1)."
        got = cites("H0.md", text)
        assert [(doi(u), h) for u, _, _, _, h in got] == [("10.1016/s0896-6273(03)00641-x", "Según PubMed, resúmenes (lo dice el encabezado de la sección)"), (None, "de memoria"), ("10.1/x", UNSAID)], got
        md, by = page(got, {"10.1/x": dict(authors=["D", "E"], year=2001, title="T", journal="J"), "10.9/z": dict(authors=["Z"], year=1999, title="U", journal="K")}, {"10.1/x": "2027-01-02", "10.9/z": "2027-01-01"})
        assert len(by) == 3 and "| [D y E 2001](https://doi.org/10.1/x) | D, E (2001). T. *J* |" in md and "| 2027-01-02 |" in md and "pendiente" in md, md
        assert "1 usos en que la página no dice cómo se leyó (0 de ellos sin consulta registrada)" in md and "1 fuentes que la página da como de PubMed sin consulta" in md and "## Buscadas y no citadas" in md and "[Z 1999](https://doi.org/10.9/z)" in md, md
        md = attempts({"H0.md": "corre `uno.py fake` y uno_dos.py"}, ["uno", "uno_dos", "tres"], ["uno.out", "uno_why.out", "uno_dos.out", "uno2.out", "x_1.txt"], {s: ["b 2", "a 1"] for s in ("uno", "uno_dos", "tres")})
        assert "| `uno.py` | a 1 | b 2 | [H0](H0.md) | [`uno.out`](salidas/uno.out) [`uno_why.out`](salidas/uno_why.out) [`uno2.out`](salidas/uno2.out) |" in md, md
        assert "| `uno_dos.py` | a 1 | b 2 | [H0](H0.md) | [`uno_dos.out`](salidas/uno_dos.out) |" in md and "| `tres.py` | a 1 | b 2 | ninguna | no se guardó |" in md and "**1 salidas sin programa" in md and "**1 programas sin salida" in md, md
        sys.exit(print("fake: as expected"))
    cards = json.loads((HERE / "fuentes.json").read_text()) if (HERE / "fuentes.json").exists() else {}
    checked = json.loads((HERE / "cotejo.json").read_text()) if (HERE / "cotejo.json").exists() else {}
    pages = {p.name: p.read_text() for p in sorted(HERE.glob("*.md"), key=lambda p: (len(p.name), p.name)) if p.name not in MADE}
    rows = [c for n, t in pages.items() for c in cites(n, t)]
    if sys.argv[1:] == ["fetch"]:
        for d in sorted(({doi(u) for u, *_ in rows if doi(u)} | set(checked)) - set(cards)):
            try:
                cards[d] = card(d)
            except Exception as e:
                print(f"no card for {d}: {type(e).__name__}", flush=True)
            time.sleep(.2)
        (HERE / "fuentes.json").write_text(json.dumps(cards, indent=1, ensure_ascii=False, sort_keys=True) + "\n")
    md, by = page(rows, cards, checked)
    (HERE / "FUENTES.md").write_text(md)
    code = HERE.parents[2] / "experiments" / "ideas"
    scripts = sorted(p.stem for p in code.glob("*.py"))
    git = lambda *a: subprocess.run(("git", "-C", str(HERE), *a), capture_output=True, text=True).stdout.strip().split("\n")
    log = {s: [x or "sin commit aún" for x in git("log", "--format=%h %ad", "--date=format:%Y-%m-%d %H:%M", "--follow", "--", str(code / f"{s}.py"))] for s in scripts}
    (HERE / "INTENTOS.md").write_text(attempts(pages, scripts, sorted(p.name for p in (HERE / "salidas").glob("*")), log))
    dois = [k for k in by if doi(by[k]["url"])]
    print(f"{len(by)} sources ({len(dois)} with a DOI, {sum(k in cards for k in dois)} with a card, {sum(k in checked for k in by)} with a recorded lookup, {len(set(checked) - set(by))} looked up and not cited); "
          f"{len(rows)} citations, {sum(h == UNSAID for *_, h in rows)} where the page does not say how it was read; {len(scripts)} programs")
