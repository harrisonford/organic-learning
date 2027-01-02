"""A film of one hunt, not an experiment: a cord grown in F19c, its brain and the free rover, in a hunt the life never had (new places).
Three pictures: what the robot's front camera sees; the fly's brain, every cell at its place in the map, lit when it fires; the room from
above. Nothing on the picture but the names of parts.

python -m experiments.fable.f19_film capture NAME FROM ARM SEED [seconds=40 skip=20]     a hunt recorded in out/fable/film/NAME.npz
python -m experiments.fable.f19_film render NAME [FILE.mp4] [start=0 end=40]            the film, out/fable/film/FILE.mp4
python -m experiments.fable.f19_film frame NAME N                                       one frame as a PNG, to look at it
"""
import subprocess
import sys
from pathlib import Path

import numpy as np

from experiments.lazo.world import STEP, wrap

OUT = Path("out/fable/film")
FPS, EVERY = 25, 2                               # one picture every EVERY steps of 20 ms
CAM = (300, 480)                                 # the front camera's picture for the film (the eye the brain gets is coarser)
CREAM, RED = "#ede6d6", "#eb2d23"                # the project's films: cream on black, the target in red
BLUE, ORANGE, AQUA = "#338ced", "#e76624", "#00a888"      # three hues that stay apart on black, also for colour-blind eyes


def capture(name, source, arm, seed, seconds=40., skip=20.):
    import mujoco as mj

    from . import f18
    from .f01 import G, ready
    from .f03 import Shared
    from .f06 import own
    from .f09 import Late
    from .f17 import body
    from .f19 import OUT as LIVES, plugs
    from .f19_caza import Prey
    ready([0])
    f, lc, dn, plug = G["fly"], G["lc"], G["dn"], plugs(arm)
    from experiments.lazo.world import Motion
    s, b, brain = np.load(LIVES / source / f"{arm}_libre_{seed}.npz")["s"], body("libre"), own(G["net"][0], 3000 + seed)
    cord = Late(len(dn), b.units, G["sign"][dn], 3000 + seed, .5, tuple(range(1, len(s) + 1))) if s.ndim == 3 else Shared(len(dn), b.units, G["sign"][dn], 3000 + seed)
    cord.s[:] = s
    b.model.vis.global_.offheight, b.model.vis.global_.offwidth = CAM
    film = mj.Renderer(b.model, height=CAM[0], width=CAM[1])
    world, eye, rover = Prey(9000 + seed, f18.FAR, 0.), Motion(G["az"][lc], G["el"][lc], f.side[lc] == "left"), b.model.body("rover").id
    cells, reserve, on, eaten = np.r_[lc, plug[0], plug[1]], 0., 0., False
    r = dict(pos=[], gaze=[], prey=[], taste=[], units=[], frames=[], fired=[], count=[])
    for i in range(round((skip + seconds) / STEP)):
        pos, head = b.d.xpos[rover][:2].copy(), np.radians(b.gaze())
        at = world.prey(pos, head, eaten)
        b.d.mocap_pos[0] = [at[0], at[1], .17]
        mouth = pos + f18.FRONT * np.array([np.cos(head), np.sin(head)])
        taste = bool(np.hypot(*(at - mouth)) <= f18.BALL + f18.REACH)
        reserve = min(1., reserve + STEP / 20.) if taste else max(0., reserve - STEP / f18.EMPTY)
        n = brain.run(STEP * 1e3, cells, np.r_[eye(b.look()) * 100., np.full(len(plug[0]), f18.RATE * (1 - reserve)), np.full(len(plug[1]), f18.RATE * taste)])
        u = cord.step(n[dn], False, False, None, True)
        b.act(u)
        on += STEP * taste
        eaten = on >= f18.EAT
        on = 0. if eaten else on
        if i >= round(skip / STEP):
            k = np.flatnonzero(n)
            r["fired"].append(k.astype("u4"))
            r["count"].append(len(k))
            for key, v in zip(("pos", "gaze", "prey", "taste", "units"), (pos, b.gaze(), at.copy(), taste, np.clip(u, 0, 1))):
                r[key].append(v)
            if (i - round(skip / STEP)) % EVERY == 0:
                film.update_scene(b.d, camera="c1")
                r["frames"].append(film.render().mean(2).astype("u1"))
    OUT.mkdir(parents=True, exist_ok=True)
    c = f.cells
    sub, cls = c.cell_sub_class.fillna("").to_numpy(str), c.cell_class.fillna("").to_numpy(str)
    w = np.maximum(0, s).sum(0) if s.ndim == 3 else np.maximum(0, s)
    np.savez_compressed(OUT / name, fired=np.concatenate(r["fired"]), count=np.array(r["count"]), pos=np.array(r["pos"], "f4"), gaze=np.array(r["gaze"], "f4"),
                        prey=np.array(r["prey"], "f4"), taste=np.array(r["taste"]), units=np.array(r["units"], "f4"), frames=np.array(r["frames"]),
                        xyz=c[["pos_x", "pos_y", "pos_z"]].to_numpy("f4"), eye=lc, need=plug[0], mouth=plug[1], dn=dn, w=w.astype("f4"))
    print(f"{name}: {len(r['count'])} steps, {len(r['frames'])} pictures, {int(np.mean(r['count']))} cells fire in a step on average, "
          f"mouth on the prey {np.mean(r['taste']):.2f} of the time", flush=True)


class Film:
    """Camera main, the brain beside it, the room below; cells light when they fire; the learned cord as still lines; names of parts only."""
    SIZE = (1920, 1080)

    def __init__(self, name, start=0., end=None):
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib import font_manager
        from matplotlib.lines import Line2D
        z = np.load(OUT / f"{name}.npz")
        z = self.z = {k: z[k] for k in z.files}                 # read once: an npz unpacks an array every time it is asked for
        self.first = round(start / STEP / EVERY)
        self.last = min(len(z["frames"]), round((end or 1e9) / STEP / EVERY))
        self.ptr = np.r_[0, np.cumsum(z["count"])]
        x, y = z["xyz"][:, 0], -z["xyz"][:, 1]
        ok = np.isfinite(x) & np.isfinite(y)
        self.x, self.y = np.where(ok, x, np.nanmedian(x)), np.where(ok, y, np.nanmedian(y))
        n = len(x)
        self.colour = np.tile(matplotlib.colors.to_rgb(CREAM), (n, 1))
        self.size = np.full(n, 5.)
        for cells, col in ((z["eye"], BLUE), (z["need"], ORANGE), (z["mouth"], AQUA)):
            self.colour[cells] = matplotlib.colors.to_rgb(col)
            self.size[cells] = 26.
        self.lit = np.zeros(n)
        font = font_manager.FontProperties(fname="out/fonts/Jost.ttf") if Path("out/fonts/Jost.ttf").exists() else font_manager.FontProperties(family="DejaVu Sans")
        label = dict(color=CREAM, fontsize=15, fontproperties=font, alpha=.8)
        fig = self.fig = plt.figure(figsize=(self.SIZE[0] / 100, self.SIZE[1] / 100), dpi=100, facecolor="black")
        px, py = 1 / self.SIZE[0], 1 / self.SIZE[1]
        # what the robot sees
        a = self.cam = fig.add_axes([.035, .43, .44, .44 * 16 / 9 * CAM[0] / CAM[1]], facecolor="black")
        self.im = a.imshow(z["frames"][0], cmap="gray", vmin=0, vmax=255, aspect="auto", interpolation="bilinear")
        fig.text(.035, .43 + .44 * 16 / 9 * CAM[0] / CAM[1] + 12 * py, "robot camera", va="bottom", **label)
        # the room from above, one still window over the whole stretch
        w, h = .44, .30
        a = self.room = fig.add_axes([.035, .05, w, h], facecolor="black")
        steps = slice(self.first * EVERY, self.last * EVERY)
        pts = np.r_[z["pos"][steps], z["prey"][steps]]
        mid, span = (pts.min(0) + pts.max(0)) / 2, pts.max(0) - pts.min(0) + .5
        tall = max(span[1], span[0] / (w * 16 / (h * 9)))
        wide = tall * w * 16 / (h * 9)
        a.set_xlim(mid[0] - wide / 2, mid[0] + wide / 2), a.set_ylim(mid[1] - tall / 2, mid[1] + tall / 2)
        for g in np.arange(-20, 20.01, .5):                     # the floor, a line every half metre
            a.axhline(g, color=CREAM, lw=.6, alpha=.09), a.axvline(g, color=CREAM, lw=.6, alpha=.09)
        self.trail, = a.plot([], [], color=CREAM, lw=1.2, alpha=.35)
        self.gaze, = a.plot([], [], color=CREAM, lw=1.2, alpha=.6)
        self.rover, = a.plot([], [], color=CREAM, lw=7, solid_capstyle="round")
        self.ball = plt.Circle((0, 0), .12, fc=RED, ec="none")
        a.add_patch(self.ball)
        fig.text(.035, .05 + h + 12 * py, "room from above", va="bottom", **label)
        # the brain: every cell of the map as a faint shade, the ones that fire as points
        bx, by, bw = .515, .45, .45
        ratio = (self.y.max() - self.y.min()) / (self.x.max() - self.x.min())
        bh = bw * 16 / 9 * ratio
        a = self.brain = fig.add_axes([bx, by, bw, bh], facecolor="black")
        hist, xe, ye = np.histogram2d(self.x, self.y, bins=(480, round(480 * ratio)))
        shade = (np.log1p(hist.T) / np.log1p(hist.max())) ** .8
        a.imshow(shade, origin="lower", extent=(xe[0], xe[-1], ye[0], ye[-1]), cmap=matplotlib.colors.LinearSegmentedColormap.from_list("b", ["#000000", "#46443d"]),
                 aspect="auto", interpolation="bilinear")
        a.set_xlim(xe[0], xe[-1]), a.set_ylim(ye[0], ye[-1])
        self.cells = a.scatter([], [], s=[], linewidths=0, zorder=3)
        fig.text(bx, .43 + .44 * 16 / 9 * CAM[0] / CAM[1] + 12 * py, "fly brain", va="bottom", **label)
        # the two wheels under it, and the cord this life grew: each strong contact a still line from its cell to its wheel
        self.track = []
        fig.canvas.draw()
        to_fig = lambda cx, cy: fig.transFigure.inverted().transform(a.transData.transform((cx, cy)))
        wy, wh = .12, .14
        for k, (wx, text) in enumerate(((bx + bw * .30, "left wheel"), (bx + bw * .70, "right wheel"))):
            fig.add_artist(Line2D([wx, wx], [wy, wy + wh], color=CREAM, lw=1, alpha=.3))
            fig.add_artist(Line2D([wx - 14 * px, wx + 14 * px], [wy + wh / 2] * 2, color=CREAM, lw=1, alpha=.5))
            bar = plt.Rectangle((wx - 5 * px, wy + wh / 2), 10 * px, 0, transform=fig.transFigure, fc=CREAM, ec="none")
            fig.add_artist(bar)
            self.track.append((bar, wy + wh / 2, wh / 2))
            fig.text(wx, wy - 34 * py, text, ha="center", va="bottom", **label)
            wk = z["w"][2 * k] + z["w"][2 * k + 1]
            for c in np.argsort(wk)[-40:]:
                fx, fy = to_fig(self.x[z["dn"][c]], self.y[z["dn"][c]])
                fig.add_artist(Line2D([fx, wx], [fy, wy + wh + 6 * py], color=CREAM, lw=.6, alpha=float(np.clip(.05 + .3 * wk[c] / wk.max(), 0, .35)), zorder=1))
        # the names of what is coloured, in one row over the brain
        at = bx
        for col, text in ((BLUE, "eye cells"), (ORANGE, "hunger (walking command)"), (AQUA, "sugar taste (mouth)"), (None, "learned cord")):
            if col:
                fig.add_artist(Line2D([at + 7 * px], [by + bh + 28 * py], marker="o", ms=9, color=col, lw=0))
            else:
                fig.add_artist(Line2D([at, at + 16 * px], [by + bh + 28 * py] * 2, color=CREAM, lw=1, alpha=.6))
            t = fig.text(at + 26 * px, by + bh + 28 * py, text, va="center", **label)
            at += (26 + t.get_window_extent(fig.canvas.get_renderer()).width + 34) * px
        for ax in (self.cam, self.room, self.brain):
            ax.set_xticks([]), ax.set_yticks([])
            for sp in ax.spines.values():
                sp.set_visible(False)
        for sp in self.cam.spines.values():
            sp.set_visible(True), sp.set_color("#2a2926")

    def draw(self, k):
        z, step = self.z, k * EVERY
        self.im.set_data(z["frames"][k])
        self.lit *= .45
        for st in range(step, min(step + EVERY, len(z["count"]))):
            self.lit[z["fired"][self.ptr[st]:self.ptr[st + 1]]] = 1.
        on = np.flatnonzero(self.lit > .08)
        on = on[np.argsort(self.size[on], kind="stable")]              # the named cells are drawn over the others
        self.cells.set_offsets(np.c_[self.x[on], self.y[on]])
        self.cells.set_facecolors(np.c_[self.colour[on], self.lit[on]])
        self.cells.set_sizes(self.size[on])
        pos, head, at = z["pos"][step], np.radians(z["gaze"][step]), z["prey"][step]
        d = np.array([np.cos(head), np.sin(head)])
        back = max(self.first * EVERY, step - 400)
        self.trail.set_data(z["pos"][back:step + 1, 0], z["pos"][back:step + 1, 1])
        self.rover.set_data([pos[0] - .08 * d[0], pos[0] + .08 * d[0]], [pos[1] - .08 * d[1], pos[1] + .08 * d[1]])
        self.gaze.set_data([pos[0] + .1 * d[0], pos[0] + .45 * d[0]], [pos[1] + .1 * d[1], pos[1] + .45 * d[1]])
        self.ball.center = (at[0], at[1])
        u = z["units"][step:step + EVERY].mean(0)
        for (bar, mid, half), v in zip(self.track, (u[0] - u[1], u[2] - u[3])):
            bar.set_y(mid + min(0., half * float(v)))
            bar.set_height(abs(half * float(v)))
        self.fig.canvas.draw()
        pic = np.asarray(self.fig.canvas.buffer_rgba())[:, :, :3]
        fade = min(1., (k - self.first + 1) / (.5 * FPS), (self.last - k) / (.7 * FPS))
        return pic if fade >= 1 else (pic * max(0., fade)).astype("u1")

    def __len__(self):
        return self.last - self.first


if __name__ == "__main__":
    mode, name = sys.argv[1], sys.argv[2]
    opt = {k: float(v) for k, v in (x.split("=") for x in sys.argv[3:] if "=" in x)}
    rest = [x for x in sys.argv[3:] if "=" not in x]
    if mode == "capture":
        capture(name, rest[0], rest[1], int(rest[2]), **opt)
    elif mode == "frame":
        import matplotlib.image
        film, n = Film(name), int(rest[0])
        for k in range(max(0, n - 8), n + 1):                  # the glow of a cell depends on the pictures before
            pic = film.draw(k)
        matplotlib.image.imsave(OUT / f"{name}_{n}.png", pic)
    else:
        film, file = Film(name, opt.get("start", 0.), opt.get("end")), OUT / (rest[0] if rest else f"{name}.mp4")
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % Film.SIZE, "-r", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-movflags", "+faststart", str(file)], stdin=subprocess.PIPE)
        for k in range(film.first, film.last):
            ff.stdin.write(film.draw(k).tobytes())
        ff.stdin.close()
        ff.wait()
        print(file, len(film), "pictures")
