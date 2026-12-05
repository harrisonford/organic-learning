"""DRAFT_EMERGENCE.md -> out/paper/emergence_draft.pdf (pandoc and pdflatex), the figures put after the paragraph that
first points to each. The PDF is not kept in the repository. AUTHOR, if given, is set here and nowhere else.
    .venv/bin/python docs/paper/fig_emergence.py && python docs/paper/build_emergence.py
"""
import os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
src = open(os.path.join(HERE, "DRAFT_EMERGENCE.md"), encoding="utf-8").read()
CAP = {"fig_ladder.png": "Neurons, and what animals do with them. This paper's head, counted in units, is the white point.",
       "fig_dark.png": "Six lives. Share of talk time with the gaze within 15 degrees of the talker: camera dark (blue), the control that hears another room (grey), at birth (small).",
       "fig_swap.png": "Ears swapped. Gaze on the talker in the dark at the ages examined, three lives. The band is the controls' range.",
       "fig_geometry.png": "The reflex's learned strength by how high the gaze points, three lives, and the cosine the geometry gives.",
       "fig_size.png": "Gaze on the talker in the dark (blue) and the control (grey) for heads of several sizes.",
       "fig_architecture.png": "The head. Grey: given at birth. Blue: learned by a local rule. Orange: what teaches each learned part.",
       "fig_escape.png": "Heads put into the state that trapped lives: how many of six leave it."}
paras, out, done = src.split("\n\n"), [], set()
for p in paras:
    out.append(p)
    for f in re.findall(r"`emergence/(fig_\w+\.png)`", p):
        if f not in done and os.path.exists(os.path.join(HERE, "emergence", f)):
            done.add(f)
            out.append(f"![{CAP.get(f, '')}]({os.path.join(HERE, 'emergence', f)}){{width=85%}}")
md = "\n\n".join(out)
title = re.match(r"# (.*)\n", md).group(1)
md = md[md.index("\n") + 1:]
os.makedirs(os.path.join(ROOT, "out", "paper"), exist_ok=True)
tmp = os.path.join(ROOT, "out", "paper", "emergence_draft.md")
open(tmp, "w", encoding="utf-8").write(md)
dst = os.path.join(ROOT, "out", "paper", "emergence_draft.pdf")
cmd = ["pandoc", tmp, "-o", dst, "--pdf-engine=pdflatex", "-V", "geometry:margin=2.3cm", "-V", "fontsize=10.5pt", "-V", "colorlinks=true",
       "-M", f"title={title}", "-M", f"author={os.environ.get('AUTHOR', '')}", "-M", "date=Draft, 2026-12-05"]
print(subprocess.run(cmd, capture_output=True, text=True).stderr[-1500:])
print("written", dst, os.path.getsize(dst) // 1024, "kB")
