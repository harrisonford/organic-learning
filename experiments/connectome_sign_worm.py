"""The predicted sign of each chemical connection (Fenyves et al. 2020, S5 Data, the sheet for Cook et al. 2019's
wiring) joined to the extracted wiring. Where the receptors give a sign (+ or -) it is taken; where they give none
or both ("no pred", "complex"), the sign usual for the source's transmitter (their transmitter-only rule:
acetylcholine and glutamate +, GABA -); a source with no listed transmitter: +, and counted."""
import sys, json, collections, openpyxl
import re
import numpy as np


def canon(n):
    """One spelling for a cell's name: the table writes the cord's motor neurons DA01, the wiring DA1."""
    m = re.fullmatch(r"([A-Z]+)0(\d)", str(n))
    return m.group(1) + m.group(2) if m else str(n)

xl, base = sys.argv[1], sys.argv[2]
wb = openpyxl.load_workbook(xl, read_only=True, data_only=True)
rows = [r for r in wb["5. Sign prediction (Cook)"].iter_rows(values_only=True)][2:]
nt = {canon(r[0]): str(r[1]) for r in wb["1. NT expr"].iter_rows(values_only=True) if r[0] and r[0] != "Class member"}
d = json.load(open(base + ".json")); z = np.load(base + ".npz")
ix = {n: i for i, n in enumerate(d["nodes"])}
cs = z["chem"]; S = np.zeros_like(cs); how = collections.Counter(); seen = set()
pred = {}
for r in rows:
    if r[0] and r[3] and str(r[5]) == "chemical":
        pred[(canon(r[0]), canon(r[3]))] = str(r[16])
neur = [i for i, k in enumerate(d["kind"]) if k in ("sensory", "inter", "motor")]
for i in neur:
    for j in range(len(d["nodes"])):
        if cs[i, j] <= 0: continue
        a, b = d["nodes"][i], d["nodes"][j]
        p = pred.get((a, b))
        if p in ("+", "-"):
            S[i, j] = 1 if p == "+" else -1; how["receptors"] += 1
        else:
            t = nt.get(a, "")
            if "GABA" in t: S[i, j] = -1; how["transmitter: GABA"] += 1
            elif t in ("ACh", "Glu") or "ACh" in t or "Glu" in t: S[i, j] = 1; how["transmitter: ACh or Glu"] += 1
            else: S[i, j] = 1; how["no transmitter listed (+)"] += 1; seen.add(t)
np.savez_compressed(base + "_sign.npz", sign=S)
json.dump({"transmitter": {n: nt.get(n) for n in d["nodes"]}, "how": dict(how), "source": "Fenyves et al. 2020 PLoS Comput Biol 16:e1007974, S5 Data (CC BY 4.0)"}, open(base + "_sign.json", "w"))
print(dict(how), "other transmitters:", sorted(seen)[:12])
nn = np.ix_(neur, neur); print("among the 280 neurons: + %d, - %d of %d connections" % ((S[nn] > 0).sum(), (S[nn] < 0).sum(), (cs[nn] > 0).sum()))
print("table rows", len(pred), "matched to the wiring", sum(1 for (a, b) in pred if a in ix and b in ix and cs[ix[a], ix[b]] > 0))
