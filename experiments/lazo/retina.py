"""Where each visual cell looks, read from the wiring. Positions start at the photoreceptor terminals in the lamina."""
import numpy as np
from scipy import sparse

FIRST = ["L1", "L2", "L3"]
COLUMN = ["Mi1", "Tm1", "Tm2", "Tm3", "Tm9", "Mi4", "Mi9", "T1", "C3", "C2", "L4", "L5"]
SPAN = (-15., 155.)       # deg, nasal edge to temporal edge of one eye. Given.
LIFT = (70., -70.)        # deg, dorsal to ventral. Given.


def views(f, counts):
    """azimuth (deg, + = to that eye's own side) and elevation for every optic cell that can be traced to the lamina."""
    w = sparse.csc_matrix((np.abs(counts.data), counts.indices, counts.indptr), shape=counts.shape)  # post x pre
    w = w.tocsr()
    where = np.full((f.n, 2), np.nan)
    pos = f.cells[["pos_x", "pos_y", "pos_z"]].to_numpy(float) * [4, 4, 40]
    for s in ("left", "right"):
        r = f.pick("R1-6", s)
        p = pos[r]
        # lamina is a curved sheet: vertical is y, horizontal is the main axis of what is left
        up = p[:, 1]
        flat = p[:, [0, 2]] - p[:, [0, 2]].mean(0)
        axis = np.linalg.svd(flat, full_matrices=False)[2][0]
        axis *= np.sign(axis[1])                       # grows towards posterior
        for k, val in enumerate((flat @ axis, up)):
            where[r, k] = val.argsort().argsort() / (len(r) - 1)
    # Lamina cells first. Part of the left lamina lacks photoreceptors in the reconstruction, so the medulla
    # position of every Mi1 (one per column) is mapped to the lamina by a quadratic fit on the columns that have them.
    def carry(ix, known):
        m = w[ix][:, np.flatnonzero(known)]
        tot = m.sum(1).A1
        ok = tot >= 5
        where[ix[ok]] = (m @ where[known])[ok] / tot[ok, None]
    known = np.isin(f.type, ["R1-6"])
    carry(np.flatnonzero(np.isin(f.type, FIRST)), known)
    known = np.isin(f.type, FIRST) & ~np.isnan(where[:, 0])
    fit = {}
    for s in ("left", "right"):
        mi = f.pick("Mi1", s)
        carry(mi, known)
        q = (pos[mi] - pos[mi].mean(0)) / pos[mi].std(0)
        q = np.c_[np.ones(len(q)), q, q[:, 1:2] * q[:, 2:3], q[:, 1:] ** 2]
        ok = ~np.isnan(where[mi, 0])
        beta = np.linalg.lstsq(q[ok], where[mi][ok], rcond=None)[0]
        err = np.abs(q[ok] @ beta - where[mi][ok]).mean(0)
        guess = q @ beta
        fit[s] = (int(ok.sum()), len(mi), err.round(3).tolist())
        for k in (0, 1):
            where[mi, k] = guess[:, k].argsort().argsort() / (len(mi) - 1)
    known = f.type == "Mi1"
    for layer in (np.isin(f.type, [c for c in COLUMN if c != "Mi1"]),
                  (f.kind == "optic") & ~np.isin(f.type, FIRST + COLUMN + ["R1-6", "R7", "R8"]),
                  f.kind == "visual_projection"):
        carry(np.flatnonzero(layer), known)
        known = known | (layer & ~np.isnan(where[:, 0]))
    az = SPAN[0] + (SPAN[1] - SPAN[0]) * where[:, 0]
    el = LIFT[0] + (LIFT[1] - LIFT[0]) * where[:, 1]
    return az, el, fit
