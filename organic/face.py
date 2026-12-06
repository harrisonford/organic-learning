"""An inborn, coarse answer to face-like patterns at the fovea (2026-12-06 10:36; docs/RESEARCH_VALUE_AND_COST.md 6.6).

What newborns are drawn to, as far as it is agreed: three dark blobs in a lighter patch, two side by side above one
(the "config" of Morton & Johnson 1991, Psychol Rev 98:164; Johnson et al. 1991, Cognition 40:1), which may be no
more than a bias to top-heavy patterns (Macchi Cassia, Turati & Simion 2004, Psychol Sci 15:379) and needs the
blobs dark on light (Farroni et al. 2005, PNAS 102:17245). Here: that template, at five sizes, matched near the
middle of the fovea's picture by normalised correlation. It is given, coarse, and not fitted to the room's figures
(whose mouths are mostly hidden by their bodies); it answers 0.43-0.48 to a person facing the head at 1 to 3 m,
0.20-0.26 to one seen from the side or behind, 0.32 to walls and furniture (out/tmp/probe_face2.py).

    answer = face_answer(room.fovea(eye_yaw, eye_pitch))     # 0 to 1
"""
import numpy as np
from scipy.signal import fftconvolve


def _template(w):
    s = int(round(1.3 * w)) | 1
    y, x = np.mgrid[:s, :s].astype(np.float64) - s // 2
    g = lambda cx, cy, r: np.exp(-0.5 * (((x - cx) / r) ** 2 + ((y - cy) / r) ** 2))  # noqa: E731
    oval = np.exp(-0.5 * ((x / (0.5 * w)) ** 2 + (y / (0.55 * w)) ** 2))
    t = 0.6 * oval - g(-0.18 * w, -0.12 * w, 0.09 * w) - g(0.18 * w, -0.12 * w, 0.09 * w) - 0.8 * g(0.0, 0.2 * w, 0.1 * w)
    t -= t.mean()
    return t / np.linalg.norm(t)


_TS = [_template(w) for w in (8, 11, 15, 20, 27)]


def face_answer(img):
    """The template's best normalised correlation with the picture, within its middle third."""
    img = np.asarray(img, np.float64)
    n, best = img.shape[0], 0.0
    for t in _TS:
        if t.shape[0] >= n:
            continue
        num = fftconvolve(img, t[::-1, ::-1], mode="valid")
        ones = np.ones_like(t)
        s1, s2 = fftconvolve(img, ones, mode="valid"), fftconvolve(img ** 2, ones, mode="valid")
        r = num / np.sqrt(np.maximum(s2 - s1 ** 2 / t.size, 1e-9))
        c, h = r.shape[0] // 2, max(1, n // 6)
        best = max(best, float(r[max(0, c - h): c + h + 1, max(0, c - h): c + h + 1].max()))
    return best


def face_map(img):
    """The template's best answer at every place of the picture (the same shape; 0 near the borders)."""
    img = np.asarray(img, np.float64)
    n = img.shape[0]
    out = np.zeros_like(img)
    for t in _TS:
        k = t.shape[0]
        if k >= n:
            continue
        num = fftconvolve(img, t[::-1, ::-1], mode="valid")
        ones = np.ones_like(t)
        s1, s2 = fftconvolve(img, ones, mode="valid"), fftconvolve(img ** 2, ones, mode="valid")
        r = num / np.sqrt(np.maximum(s2 - s1 ** 2 / t.size, 1e-9))
        o = k // 2
        out[o: o + r.shape[0], o: o + r.shape[1]] = np.maximum(out[o: o + r.shape[0], o: o + r.shape[1]], r)
    return out


def face_at_sites(fmap, dx, dy, half_deg):
    """The answer handed to the eye's sites: for a site `dx` degrees to the left and `dy` up of the gaze, the best
    answer within its own patch of the picture (a picture of 2 x half_deg degrees, a pinhole); 0 outside it."""
    n = fmap.shape[0]
    f = (n / 2) / np.tan(np.radians(half_deg))
    out = np.zeros(dx.shape, np.float32)
    step = max(1, int(round(f * np.tan(np.radians(2.0)))))  # half a site: about two degrees
    for i in range(dx.size):
        ax, ay = float(dx.flat[i]), float(dy.flat[i])
        if abs(ax) > half_deg - 2 or abs(ay) > half_deg - 2:
            continue
        x, y = int(round(n / 2 - f * np.tan(np.radians(ax)))), int(round(n / 2 - f * np.tan(np.radians(ay))))
        out.flat[i] = float(fmap[max(0, y - step): y + step + 1, max(0, x - step): x + step + 1].max())
    return out
