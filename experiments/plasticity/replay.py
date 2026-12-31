"""Rebuild the R86 frozen replay from a read-only snapshot. No training or motor commands."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import sparse

from .audit import GROUPS, MODES, Snapshot, checked

ANNOTATIONS = "b214970b55d2fbe0853bba536fdcb9e28730f4eb7ab06f600491df795da683cd"
FOLDERS = {0: "r84", 4901: "r80", 4902: "r81", 4903: "r82"}


def edges(matrix, sources, targets):
    slots = np.concatenate([np.arange(matrix.indptr[i], matrix.indptr[i+1]) for i in targets])
    return slots[np.isin(matrix.indices[slots], sources)]


def signed_graph(data, annotations, signs, seed, read):
    ids = np.load(data.path("r01b/ids.npy"), allow_pickle=False)
    graph = sparse.load_npz(data.path("r01b/counts.npz"))
    cells = pd.read_csv(checked(annotations, ANNOTATIONS), sep="\t",
                        usecols=["root_id", "cell_type", "top_nt"]).set_index("root_id").reindex(ids)
    typ = cells.cell_type.fillna("").to_numpy()
    tx = cells.top_nt.fillna("unknown").str.lower().to_numpy()
    tx[typ == "R1-6"] = "gaba"
    sign = np.isin(tx, ["acetylcholine", "dopamine", "serotonin", "octopamine", "glutamate"]).astype("f4")
    sign[tx == "gaba"] = -1
    scale = np.maximum(1, graph.sum(axis=1).A1)
    graph.data *= np.repeat(sign / scale, np.diff(graph.indptr))
    graph.eliminate_zeros()

    # Transmitter and pathway signs belong to outgoing slots before rewiring.
    background, terminal = signs.split("_")
    glut = tx == "glutamate"
    if background == "mixed":
        for source, targets in (("Mi9", ["T4a", "T4b", "T4c", "T4d"]), ("L1", ["Mi1"])):
            ix = edges(graph, np.flatnonzero(np.isin(typ, targets)),
                       np.flatnonzero(glut & (typ == source)))
            graph.data[ix] *= -1
    if background == "minus":
        graph.data[np.repeat(glut, np.diff(graph.indptr))] *= -1
    term = edges(graph, read[2:4], np.flatnonzero(glut))
    graph.data[term] = (1 if terminal == "plus" else -1) * abs(graph.data[term])
    post = np.load(data.path(f"r38/{seed}.npy"), allow_pickle=False) if seed else graph.indices
    mat = sparse.csr_matrix((graph.data, post, graph.indptr), shape=graph.shape).T.tocsr()
    return mat, tx == "acetylcholine"


def parts_for(mat, chol, restricted):
    if restricted:
        return [mat.copy()]
    mask = chol[mat.indices]
    parts = [mat.copy(), mat.copy()]
    for part, remove in zip(parts, (~mask, mask)):
        part.data[remove] = 0
        part.eliminate_zeros()
    return parts


def patch(mat, sites, acc):
    dst = sites[67:]
    emit = np.unique(np.r_[mat[dst].indices, sites])
    block = mat[dst][:, emit].astype(float)
    loc = edges(block, np.searchsorted(emit, sites[:67]), np.arange(len(dst)))
    if len(loc) != 2595 or not np.all(block.data[loc] < 0):
        raise ValueError("Unexpected restricted pathway")
    block.data[loc] *= np.exp(-acc)
    return block, dst, emit, np.searchsorted(emit, dst)


def replay(mat, chol, io, state, frames, restricted, reset, steps):
    """Yield 18 channels in archived order for one branch at age 198 s."""
    h = state["h"].copy()
    y = np.tanh(h)
    reserve = state["reserve"].item()
    parts = parts_for(mat, chol, restricted)
    if restricted:
        acc = np.zeros_like(state["acc"]) if reset else state["acc"]
        block, dst, emit, epg = patch(mat, io["sites"], acc)
        eh = state["eh"].copy()
        ey = np.tanh(eh)
        y[dst] = ey
    else:
        gain = np.ones_like(state["gain"]) if reset else state["gain"]
    selected = []
    for part in parts:
        ix = edges(part, io["dm"], io["pn"])
        selected.append((part, ix, part.data[ix].astype(float)))
    if sum(len(ix) for _, ix, _ in selected) != 135:
        raise ValueError("Unexpected regulation mask")
    ears = np.split(io["ears"], [48])
    observed = np.r_[io["pn"], io["read"], io["cells"]]
    for j in range(steps):
        for part, ix, w in selected:
            part.data[ix] = w * (2.0 - reserve)
        if restricted:
            incoming = y[emit].astype(float)
            incoming[epg] = ey
            x = parts[0] @ y
        else:
            x = (gain * (parts[0] @ y) + (parts[1] @ y)).astype("f4")
        # No intake or stimulus pulse falls in this window.
        x[io["cells"][8:]] += 0.01 * (1.0 - reserve)
        x[io["odor"]] += 0.01
        x[io["eyes"]] += frames["retina"][j // 5]
        for group, level in zip(ears, frames["levels"][j]):
            x[group] += level
        reserve -= 0.003 * 0.01
        h = 0.5*h + 0.5*np.tanh(x)
        y = np.tanh(h)
        if restricted:
            eh = 0.5*eh + 0.5*np.tanh(block @ incoming)
            ey = np.tanh(eh)
            h[dst], y[dst] = eh, ey
        yield y[observed]


def verify(data, annotations, steps):
    io = {**data.arrays("r37/mapping.npz"), **data.arrays("r37/olfactory.npz"),
          "sites": data.arrays("r37/sites.npz")["cells"],
          "cells": data.arrays("r37/population.npz")["cells"]}
    records = map(json.loads, data.path("r86/rows.jsonl").read_text().splitlines())
    hashes = {r["prefix"]: r["hashes"][0] for r in records if r["kind"] == "group"}
    for scene, signs, seed in GROUPS:
        prefix = f"{scene}_{signs}_{seed:04d}"
        mat, chol = signed_graph(data, annotations, signs, seed, io["read"])
        digest = hashlib.sha256()
        for buf in (mat.indptr, mat.indices, mat.data):
            digest.update(buf)
        if digest.hexdigest() != hashes[prefix]:
            raise ValueError(f"Wrong graph for {prefix}")
        frames = data.arrays(f"r86/{scene}_input.npz")
        for arm in "FPCG":
            key = f"{prefix}_{arm}"
            origin = key.replace("_0000_", "_")
            state = data.arrays(f"{FOLDERS[seed]}/19800/{origin}_19800.npz")
            for mode in MODES:
                expected = data.arrays(f"r86/{mode}/{key}_trace.npz")["activity"][:steps]
                actual = list(replay(mat, chol, io, state, frames, arm in "FP", mode == "reset", steps))
                np.testing.assert_array_equal(actual, expected, err_msg=f"{key} {mode}")
                print(key, mode, steps, "matched", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", required=True, type=Path)
    parser.add_argument("--annotations", required=True, type=Path)
    parser.add_argument("--steps", type=int, default=400)
    args = parser.parse_args()
    if not 1 <= args.steps <= 400:
        parser.error("Expected 1 to 400 steps")
    verify(Snapshot(args.data), args.annotations, args.steps)
