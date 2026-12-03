"""Imagery: what the brain "sees" when a sound or a word calls up a visual code, drawn back through its own feedback
(2026-12-03 18:54; Kris, 15:10: "no estamos guardando ... imagenes, el cerebro la memoria no funciona así ... sustentos
biológicos para lo evocado"; 18:40: "si arregla").

Until now the page showed an evoked code as the blend of the six kept camera thumbnails nearest to it: a library the
page kept, as a neuroscientist's decoder does (Nishimoto et al. 2011), not the brain's memory. Here no picture is kept.
The visual cortex sends its code forward; feedback synapses run back from the code to a coarse picture at the eye's
first stage, and they are learned by Hebb's covariance rule while the brain sees: each feedback synapse from code unit j
to point i grows with how the two vary together, divided by how much unit j varies (so each unit's feedback is what the
picture does on average when that unit is up: the sum of single-unit regressions, which is the joint one when the code's
units are decorrelated, as the relay makes them). Imagery is the same feedback driven by a code that came from
elsewhere: a sound, a word (mental imagery reactivates the early visual cortex through such top-down paths: Pearson
2019; sounds' content can be read in early visual cortex: Vetter, Smith & Muckli 2014). What it draws is as coarse and
as averaged as the code is.

    im = Imagery(dim=4096, res=24)
    im.learn(window_rgb, code)            # while seeing: window (H, W, 3) in [0, 1]
    picture = im.draw(code_deviation)     # (res, res, 3) in [0, 1]: a code less the usual code, drawn back
"""
import numpy as np


class Imagery:
    def __init__(self, dim, res=24, tau=20000.0):
        self.dim, self.res, self.tau = dim, res, tau
        self.n = 0
        self.mx = np.zeros(res * res * 3, np.float32)
        self.mc = np.zeros(dim, np.float32)
        self.vc = np.ones(dim, np.float32) * 1e-3
        self.C = np.zeros((res * res * 3, dim), np.float32)
        self.y_scale = 0.0  # a running size of what the feedback draws, for the display's contrast

    def small(self, window):
        from PIL import Image
        w = np.asarray(window, np.float32)
        if w.ndim == 2:
            w = np.repeat(w[..., None], 3, axis=2)
        im = Image.fromarray((np.clip(w, 0, 1) * 255).astype(np.uint8)).resize((self.res, self.res), Image.BILINEAR)
        return np.asarray(im, np.float32).ravel() / 255.0

    def learn(self, window, code, x=None):
        """While seeing: the feedback synapses follow how the picture and each code unit vary together (running
        averages, equal weights until `tau` views, then fading)."""
        x = self.small(window) if x is None else x
        c = np.asarray(code, np.float32)
        self.n += 1
        a = max(1.0 / self.n, 1.0 / self.tau)
        dx, dc = x - self.mx, c - self.mc
        self.mx += a * dx
        self.mc += a * dc
        self.vc += a * (dc * dc - self.vc)
        # C += a * (outer(dx, dc) - C), in place
        self.C *= (1 - a)
        from scipy.linalg.blas import sger
        sger(a, dc, dx, a=self.C.T, overwrite_a=1)

    def feedback(self, deviation):
        """What the feedback draws for a code's deviation from the usual code (a flat vector, the picture's deviation)."""
        return self.C @ (np.asarray(deviation, np.float32) / (self.vc + 1e-4))

    def draw(self, deviation, contrast=0.16):
        """The picture the feedback draws: the usual picture plus what the deviation adds, at a contrast fixed for the
        eye of the observer (the display's gain, as a screen's brightness)."""
        y = self.feedback(deviation)
        s = float(y.std())
        self.y_scale = s if self.y_scale == 0 else 0.99 * self.y_scale + 0.01 * s
        pic = self.mx + y * (contrast / (s + 1e-8))
        return np.clip(pic, 0, 1).reshape(self.res, self.res, 3)
