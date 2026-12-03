"""Raise an orienting head in the synthetic world and keep it (2026-12-03 04:14; docs/EXPERIMENT_ORIENTING.md), to be
carried into another body (the page's camera: experiments/gaze_exam.py ORIENT=<pickle>, kid-a live ORIENT=<pickle>).
Eyes only, learning on, MIN simulated minutes (experiments/orient_lab2.py's world). BABBLE_SACCADES=1: babbling as
turns and holds.

    SEED=0 MIN=30 OUT=out/live/orient_head_s0.pkl python experiments/orient_raise.py
"""
import os, pickle, sys
sys.path.insert(0, os.getcwd())
from organic.orient import CollicularHead  # noqa: E402

E = os.environ.get
SEED, MIN, OUT = int(E("SEED", 0)), float(E("MIN", 30)), E("OUT", "out/live/orient_head_s0.pkl")
os.environ.update(VISION_MIN="0", SOUND_MIN="0", RELEARN_MIN="0", TEST="1")
lab = {}
exec(open("experiments/orient_lab2.py").read().split("test_min = TEST")[0], lab)
h = CollicularHead(n_bands=16, seed=SEED, babble=120.0)
h.hearing = False
h.babble_saccades = E("BABBLE_SACCADES", "0") == "1"
h.fixation_hold = E("FIXATION", "0") == "1"  # (05:09) the fovea's pool holds the gaze
h.ei_map = E("EI_MAP", "0") == "1"  # (15:05) the map's competition as an excitatory-inhibitory circuit
lab["run"](h, lab["World"](SEED + 2), MIN, learn=True)
print("calibration (gain x, gain y, r):", lab["calibration"](h), flush=True)
h.cmd_hist, h.patch_hist = [], []
pickle.dump(h, open(OUT, "wb"))
print("kept in", OUT, flush=True)
