"""A look: which of the cells this line uses does the map's own annotation table flag? Its column `status` marks `outlier_seg` (a cell with segmentation issues: part of it may be missing)
and `outlier_bio` (a cell that differs from its twin of the other side or from the other mapped fly). The right MBON32, the thin side of the learning centre (L140), is flagged outlier_seg.
For every flagged cell in use: the contacts it makes and receives, beside its twins of the other side.
python -m experiments.lazo.look_flagged FOLDER_OF_F03_LIVES"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from . import l02, l55, l68, l98, l129
from .brain import TABLE

G = l02.G

if __name__ == "__main__":
    G["folder"] = sys.argv[1]
    l68.ready()
    l98.setup("steady")
    f, b = G["fly"], G["net"][0]
    status = pd.read_csv(TABLE, sep="\t", usecols=["root_id", "status"], low_memory=False).set_index("root_id").reindex(f.ids).status.fillna("").to_numpy(str)
    kinds, side = f.type.astype(str), f.side.astype(str)
    with np.load(next(Path(G["folder"]).glob("repartida_quieto_eje_invertido_*.npz"))) as z:
        dn = z["dn"]
    named = lambda *p: np.flatnonzero(np.any([np.char.startswith(kinds, q) for q in p], 0))
    groups = {"output cells the cord reads": dn, "output cells that steer (L129)": np.concatenate(list(l129.steers().values())),
              "cells that search (L55)": np.flatnonzero(np.isin(kinds, l55.TURNS)), "Kenyon cells": named("KC"), "output cells of the learning centre": named("MBON"),
              "dopamine cells of the learning centre": named("PAM", "PPL1"), "hunger (CL210)": np.flatnonzero(kinds == "CL210")}
    made, got = np.zeros(b.n), np.zeros(b.n)
    np.add.at(made, np.repeat(np.arange(b.n), np.diff(b.ptr)), np.abs(b.w) / .275)
    np.add.at(got, b.dst, np.abs(b.w) / .275)
    print(f"the whole map: {len(status)} cells, flagged outlier_seg {int((status == 'outlier_seg').sum())}, outlier_bio {int((status == 'outlier_bio').sum())}")
    for name, cells in groups.items():
        cells = np.unique(cells)
        bad = cells[status[cells] != ""]
        print(f"{name}: {len(cells)} cells, flagged {len(bad)}")
        for c in bad:
            twin = np.flatnonzero((kinds == kinds[c]) & (side != side[c]) & (kinds[c] != ""))
            t = f"its {len(twin)} twins make {made[twin].mean():.0f} and receive {got[twin].mean():.0f} each" if len(twin) else "no twin by name"
            print(f"    {kinds[c] or '(no name)':<12} {side[c]:<5} {status[c]:<11} makes {made[c]:.0f} contacts, receives {got[c]:.0f} | {t}")
