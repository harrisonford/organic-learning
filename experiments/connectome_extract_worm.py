"""The adult hermaphrodite's wiring (Cook et al. 2019, through the open cect package) written as plain arrays
(2026-12-12; docs/RESEARCH_CONNECTOME.md section 3). The package lives in its own environment, apart from the
project's (so that nothing the lives import changes):

    python3 -m venv out/venvs/cect && out/venvs/cect/bin/pip install cect
    cd out/tmp/cect_work && ../../venvs/cect/bin/python ../../../experiments/connectome_extract_worm.py \
        /home/<you>/organic-learning/out/data/connectome/celegans_cook2019_herm

Writes <name>.npz (chem, gap: 473 x 473, chem[i, j] from cell i to cell j) and <name>.json (the cells' names and
kinds). out/ is not in git.
"""
import json, sys
import numpy as np
from cect.readers.Cook2019HermReader import get_instance
import cect.Cells as C
c = get_instance()
nodes = list(c.nodes)
cs, gj = np.asarray(c.connections["Generic_CS"], float), np.asarray(c.connections["Generic_GJ"], float)
kind = []
for n in nodes:
    k = "other"
    for name, lst in (("sensory", "SENSORY_NEURONS_COOK"), ("inter", "INTERNEURONS_COOK"), ("motor", "MOTORNEURONS_COOK"), ("muscle", "ALL_PREFERRED_MUSCLE_NAMES"), ("pharyngeal", "PHARYNGEAL_NEURONS")):
        if hasattr(C, lst) and n in getattr(C, lst):
            k = name if k == "other" else k + "+" + name
    kind.append(k)
out = sys.argv[1]
np.savez_compressed(out + ".npz", chem=cs, gap=gj)
json.dump({"nodes": nodes, "kind": kind, "source": "Cook et al. 2019 Nature 571:63 (SI 5, corrected July 2020), hermaphrodite; read with cect 0.3.5 (MIT); chem[i, j]: from node i to node j"}, open(out + ".json", "w"))
from collections import Counter
print(Counter(kind))
print([a for a in dir(C) if a.isupper()][:80])
