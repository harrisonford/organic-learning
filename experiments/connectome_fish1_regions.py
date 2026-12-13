"""Region-to-region wiring of the larval zebrafish from the open tables of the 2025 correlated light and electron
microscopy volume ("Fish1", Petkova et al. 2025; https://storage.googleapis.com/fish1-public/tables/agg241003/,
no registration; cite the resource paper) (2026-12-13; docs/RESEARCH_CONNECTOME.md section 8).

A synapse of the table joins two automatically segmented objects. An object that carries exactly one cell body is
taken as that cell, in the region its body lies in; objects with no body (fragments) or several (merge errors) are
left out, and how many synapses that leaves is counted. For each pair of regions (the atlas's 31 and 70 regions) the
synapses from cells of the one onto cells of the other are counted, apart for those the volume's classifier calls
exciting and inhibiting. The tables are the automatic output, not proofread: this is a first reading of which
regions talk to which, not a wiring diagram of cells.

The 96 shards of the synapse table (1.85 GiB) are fetched one at a time and removed after reading. Run with the
separate environment that has the parquet reader, from the data's own directory:

    cd out/data/untrusted/fish1 && ../../../venvs/cect/bin/python -I ../../../../experiments/connectome_fish1_regions.py \
        /home/<you>/organic-learning/out/data/connectome/zebrafish_fish1_regions
"""
import json, os, subprocess, sys

import numpy as np
import pyarrow.parquet as pq

BASE = "https://storage.googleapis.com/fish1-public/tables/agg241003"
out = sys.argv[1]
N = int(os.environ.get("SHARDS", 96))


def fetch(path, dst):
    subprocess.run(["curl", "-sL", "--retry", "5", "-A", "Mozilla/5.0", "-o", dst, f"{BASE}/{path}"], check=True)


if not os.path.exists("somas.parquet"):
    fetch("somas/part-000000000000.parquet", "somas.parquet")
so = pq.read_table("somas.parquet", columns=["hires_id_agglo", "mece1", "mece2"]).to_pandas()
so = so[so["hires_id_agglo"] > 0]
cnt = so.groupby("hires_id_agglo").size()
one = so[so["hires_id_agglo"].isin(cnt[cnt == 1].index)].set_index("hires_id_agglo")
names = {}
for lv in (1, 2):
    m = json.load(open(f"mece{lv}_info.json"))["inline"]
    names[lv] = {int(i): n for i, n in zip(m["ids"], m["properties"][0]["values"])}
ids = {lv: sorted(names[lv]) for lv in (1, 2)}
pos = {lv: {r: k for k, r in enumerate(ids[lv])} for lv in (1, 2)}
C = {lv: np.zeros((2, len(ids[lv]), len(ids[lv])), np.int64) for lv in (1, 2)}  # [0 exciting, 1 inhibiting][from, to]
# a second, less demanding reading: from cells whose body lies in a region (the sending object has one body) to the
# region where the synapse itself lies, whatever it lands on: where each region's cells send their output
P = {lv: np.zeros((2, len(ids[lv]), len(ids[lv])), np.int64) for lv in (1, 2)}
tot = both = sent = 0
r1, r2 = one["mece1"].to_dict(), one["mece2"].to_dict()
for k in range(N):
    f = f"shard_{k:03d}.parquet"
    fetch(f"synapses_axde/part-{k:012d}.parquet", f)
    t = pq.read_table(f, columns=["pre_neuron_id", "post_neuron_id", "type", "post_mece1", "post_mece2"]).to_pandas()
    os.remove(f)
    tot += len(t)
    s = t[t["pre_neuron_id"].isin(one.index)]
    sent += len(s)
    for lv, rr in ((1, r1), (2, r2)):
        a = s["pre_neuron_id"].map(rr).map(pos[lv]); b = s[f"post_mece{lv}"].map(pos[lv])
        ok = a.notna() & b.notna()
        for ty, z in ((2, 0), (1, 1)):
            sel = ok & (s["type"] == ty)
            np.add.at(P[lv][z], (a[sel].astype(int).values, b[sel].astype(int).values), 1)
    t = t[t["pre_neuron_id"].isin(one.index) & t["post_neuron_id"].isin(one.index)]
    both += len(t)
    for lv, rr in ((1, r1), (2, r2)):
        a = t["pre_neuron_id"].map(rr).map(pos[lv]); b = t["post_neuron_id"].map(rr).map(pos[lv])
        ok = a.notna() & b.notna()
        for ty, z in ((2, 0), (1, 1)):
            sel = ok & (t["type"] == ty)
            np.add.at(C[lv][z], (a[sel].astype(int).values, b[sel].astype(int).values), 1)
    print(f"shard {k + 1} of {N}: {tot} synapses read, {both} between two cells with one body each, {sent} sent by a cell with one body", flush=True)
np.savez_compressed(out + ".npz", level1=C[1], level2=C[2], sent1=P[1], sent2=P[2])
json.dump({"level1": [names[1][i] for i in ids[1]], "level2": [names[2][i] for i in ids[2]], "synapses": int(tot), "between cells with one body": int(both), "sent by a cell with one body": int(sent),
           "cells with one body": int(len(one)), "bodies in the table": int(len(so)), "shards": N,
           "source": "Fish1 frozen tables agg241003 (exported 2026-12-02), Petkova et al. 2025; counts[0 exciting, 1 inhibiting][from region, to region], regions by the cell bodies' places"}, open(out + ".json", "w"))
print("DONE", tot, both, sent, flush=True)
