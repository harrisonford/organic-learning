"""The film's one look (2026-12-05; Kris's review: plain names, no small print, nothing dated): colours, type and the
few drawing helpers shared by the clips' overlays, the charts and the picture of the architecture."""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1280, 720
BG, FG, MUTED, FAINT = (10, 11, 13), (244, 245, 248), (150, 156, 168), (34, 37, 43)
BLUE, ORANGE = (77, 150, 255), (255, 122, 61)
FONTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out", "film", "fonts")  # static weights of the system's Adwaita Sans


def font(size, weight="Regular"):
    p = os.path.join(FONTS, f"FilmSans-{weight}.ttf")
    return ImageFont.truetype(p if os.path.exists(p) else "/usr/share/fonts/liberation/LiberationSans-Regular.ttf", size)


def hexc(c):
    return "#%02x%02x%02x" % c


def mix(c, a, base=BG):
    a = float(np.clip(a, 0, 1))
    return tuple(int(base[i] + (c[i] - base[i]) * a) for i in range(3))


def ease(t):
    t = float(np.clip(t, 0, 1))
    return t * t * (3 - 2 * t)


def layer(scale=2):
    """A transparent sheet drawn at twice the size (smooth edges once brought down by `down`)."""
    im = Image.new("RGBA", (W * scale, H * scale), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def down(im, glow=0.0, radius=10):
    """The sheet at the film's size; with `glow`, a blurred copy of it laid underneath."""
    small = im.resize((W, H), Image.LANCZOS)
    if glow:
        g = small.filter(ImageFilter.GaussianBlur(radius))
        g.putalpha(g.getchannel("A").point(lambda v: int(v * glow)))
        return Image.alpha_composite(g, small)
    return small


def scrim(top=150, bottom=230, strength=0.72):
    """Darkening toward the top and bottom edges, so type reads over footage without boxes."""
    a = np.zeros((H, W), np.float32)
    a[:top] = np.linspace(strength * 0.8, 0, top)[:, None] ** 1.0
    a[H - bottom:] = np.maximum(a[H - bottom:], (np.linspace(0, strength, bottom)[:, None]) ** 1.3)
    im = Image.new("RGBA", (W, H), BG + (0,))
    im.putalpha(Image.fromarray((a * 255).astype(np.uint8)))
    return im


def rounded(im, radius):
    """`im` with rounded corners (an RGBA picture)."""
    s = 3
    m = Image.new("L", (im.width * s, im.height * s), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, m.width - 1, m.height - 1], radius * s, fill=255)
    out = im.convert("RGBA")
    out.putalpha(m.resize(im.size, Image.LANCZOS))
    return out


def mpl():
    """matplotlib set to the same look."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    fam = "DejaVu Sans"
    for w in ("Regular", "Medium", "SemiBold", "Bold"):
        p = os.path.join(FONTS, f"FilmSans-{w}.ttf")
        if os.path.exists(p):
            font_manager.fontManager.addfont(p)
            fam = "Film Sans Regular"
    plt.rcParams.update({"figure.facecolor": hexc(BG), "axes.facecolor": hexc(BG), "savefig.facecolor": hexc(BG), "text.color": hexc(FG),
                         "axes.labelcolor": hexc(MUTED), "xtick.color": hexc(MUTED), "ytick.color": hexc(MUTED), "axes.edgecolor": hexc(FAINT),
                         "font.size": 19, "font.family": fam, "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 1.2,
                         "xtick.major.size": 0, "ytick.major.size": 0, "xtick.major.pad": 10, "ytick.major.pad": 10, "axes.labelpad": 12})
    return plt
