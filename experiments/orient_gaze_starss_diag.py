"""Where the person's head's learning goes wrong in the real rooms (2026-12-04 14:10): the eyes' life, recording by
recording: the reflex's prediction against the true neck turn within that recording, the models' sizes, the eye's
model, the neck's gain, and how much there is to see (mean change between consecutive frames at the eye's sites).

    SEED=2 FLOOR=0.004 python experiments/orient_gaze_starss_diag.py
"""
import glob, os, sys, time
import numpy as np
sys.path.insert(0, os.getcwd())
import experiments.orient_starss as ST  # noqa: E402
import experiments.orient_gaze_starss as GS  # noqa: E402
from organic.gaze_head import GazeHead  # noqa: E402

E = os.environ.get
SEED = int(E("SEED", 2))
vids = {os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(ST.D, "video_dev", "**", "*.mp4"), recursive=True)}
stems = sorted({os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(ST.D, "metadata_dev", "**", "*.csv"), recursive=True)} & vids)
rng = np.random.default_rng(SEED)
stems = [stems[i] for i in rng.permutation(len(stems))]
train = stems[8: 8 + int(E("N_TRAIN", 40))]
h = GazeHead(seed=SEED)
h.follow = E("FOLLOW", "smooth")
if E("FLOOR"):
    h.re_n.floor = h.eye.reaff.floor = float(E("FLOOR"))
h.eye.vision, h.eye.hearing = True, False
t0 = time.time()
for i, st in enumerate(train):
    rec = ST.Room(st)
    room = GS.AsRoom(rec)
    h.prev, h.floor, pred, slips = None, None, [], []
    for t in range(room.steps):
        y0 = h.neck_yaw
        h.step(room, learn=True)
        d = ST.wrap(h.neck_yaw - y0)
        if abs(d) > 0.2:
            pred.append((d, float(h.re_n.s[0])))
            slips.append(float(h.re_n.slip[0]))
    P = np.array(pred) if len(pred) > 20 else None
    see = float(np.mean(np.abs(rec.F[1:60:5].astype(np.float32) - rec.F[0:59:5].astype(np.float32))))
    k = h.knowledge()
    print(f"[{time.time() - t0:5.0f}s] {i:2d} {st[-22:]:22s} steps {room.steps:5d} seen-change {see:.4f} neck-steps {len(pred):4d} reflex {np.polyfit(P[:, 0], P[:, 1], 1)[0] if P is not None else float('nan'):6.2f} |Fn| {np.abs(h.re_n.F).sum():6.2f} |Fe| {np.abs(h.eye.reaff.F).sum():6.2f} eye-model {k['eye_model_slope']} eye-map {k['eye_map_slope_yaw']} neck-gain {k['neck_gain_yaw']} neck-pitch {h.neck_pitch:5.1f} moves {h.neck_moves}", flush=True)
