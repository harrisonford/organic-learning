"""The figure added for draft 13 of the paper (2026-11-29): what the brain does when a person uses it.

    .venv/bin/python experiments/paper_figures13.py

fig_page   left: the page exam on the brain the page hosted (a word typed, in a question, a sentence in the raising
           voice, in other voices, a stranger's single word); middle: where a stranger's word is lost, stage by stage;
           right: what moves a stranger's single word (six designs of the layer, the diet, one person naming a thing).

Every number is from a log in out/bench and is written here with the log it comes from (docs/VISION.md 2026-11-28
22:53 to 2026-11-29 03:13). Colours as in paper_figures12.py; nothing is told by colour alone.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

INK, MUTED, GRID, SURFACE = "#0b0b0b", "#52514e", "#e6e5e0", "#fcfcfb"
BLUE, ORANGE, GREEN, GREY = "#2a78d6", "#eb6834", "#1baf7a", "#8a8984"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.5, "axes.edgecolor": MUTED, "axes.linewidth": 0.6, "pdf.fonttype": 42})


def clean(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="x", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)


def bars(ax, rows, chance, title, xlabel, xmax=1.0):
    """Horizontal bars, the first row on top, each with its value written at its end; a dashed line at chance."""
    for i, (label, value, colour) in enumerate(rows):
        y = len(rows) - 1 - i
        ax.barh(y, value, height=0.62, color=colour, edgecolor=SURFACE, linewidth=2)
        ax.text(value + 0.015 * xmax, y, f"{value:.2f}", va="center", ha="left", color=INK, fontsize=8)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r[0] for r in rows][::-1], color=INK)
    ax.axvline(chance, color=MUTED, linewidth=0.9, linestyle=(0, (4, 3)))
    ax.text(chance + 0.01 * xmax, len(rows) - 0.42, "chance", color=MUTED, fontsize=7.5, va="bottom")
    ax.set_xlim(0, xmax)
    ax.set_ylim(-0.6, len(rows) - 0.1)
    ax.set_xlabel(xlabel, color=MUTED)
    ax.set_title(title, loc="left", fontsize=9.5, color=INK, pad=8)
    ax.tick_params(axis="y", length=0)
    clean(ax)


fig, ax = plt.subplots(1, 3, figsize=(12.6, 3.7), facecolor=SURFACE, gridspec_kw={"width_ratios": [1.0, 1.0, 1.15]})
# out/bench/page_exam_live_raised_s0.log (ten words; the hosted brain as raised on one reader)
bars(ax[0], [("a word, typed", 0.90, BLUE), ("typed in a question", 0.50, BLUE), ("a sentence,\nthe raising voice", 0.52, BLUE),
             ("a sentence,\nvoices never heard", 0.21, ORANGE), ("one word,\nvoices never heard", 0.18, ORANGE)],
     0.16, "What the hosted brain finds", "first five photographs hold the thing (share)")
# out/bench/voice_gap2_live_raised_s0.log; experiments/front_end_lab.py (600 single words, sixty strangers a word)
bars(ax[1], [("cochlea, loudness let go,\nbands smoothed", 0.75, GREEN), ("cochlea, as it comes", 0.54, GREY), ("the ear's learned code", 0.47, GREY),
             ("what the sound units are given", 0.40, GREY), ("the sound units, a set of 100", 0.34, GREY), ("the sound units, one winner", 0.19, ORANGE)],
     0.10, "Where a stranger's word is lost", "nearest clip, another speaker, is the same word (share)")
# out/bench/word_lab_{one,many}_g*.log (six designs: 0.13-0.24); word_lab_diet6_strict_s{0,1,2}.log; word_lab_teach{1,3}_t*.log;
# out/bench/teach_exam_graft{0,1}_each{0,1}.log (the hosted brain's own code, three namings)
bars(ax[2], [("six designs of the layer\n(best of them)", 0.24, GREY), ("the diet: a word said alone,\nits thing in view (3 seeds)", 0.64, GREEN),
             ("one person names it once:\nthat person's word", 0.64, BLUE), ("one person names it\nthree times", 0.90, BLUE),
             ("the hosted brain,\nthree namings", 0.15, ORANGE), ("the same with single-stretch\nunits and per-unit recall", 1.00, BLUE)],
     0.17, "What moves a single spoken word", "first five photographs hold the thing (share)", xmax=1.12)
fig.tight_layout(w_pad=2.2)
fig.savefig("docs/paper/fig_page.pdf", facecolor=SURFACE)
fig.savefig("docs/paper/fig_page.png", dpi=170, facecolor=SURFACE)
print("fig_page")
