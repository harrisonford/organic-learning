"""Where the change that a turn leaves comes from (2026-12-04 07:05; docs/EXPERIMENT_ORIENTING.md). An honest-eye head
is raised 30 minutes (eyes), then lives 10 more minutes in a new room, acting on its own honest eye, while each step
three pictures of change are taken of the same pair of frames:
  gift    both frames from one pose (only what the world did)
  true    the previous frame read where the TRUE turn says (what a perfect sense of its own turn would leave)
  model   the previous frame read where its learned forward model says (what it has)
Read: the model's predicted shift against the true turn (slope, r, the error's size); the change left by each as a share
of the raw change; and, while someone talks 15-60 degrees off the middle, how often the strongest site of each picture
lies on the talker's side and within 15 degrees of the talker.

    SEED=0 SIM_HEADLIGHT=0 REAFF=1 python experiments/orient_leftover.py
"""
import json, os, sys
import numpy as np
os.environ.setdefault("MUJOCO_GL", "egl")
os.environ["REAFF"] = "1"
sys.path.insert(0, os.getcwd())
from organic.sim_room import SimRoom  # noqa: E402
import experiments.orient_sim as OS  # noqa: E402

E = os.environ.get
SEED = int(E("SEED", 0))
h = OS.make_head()
OS.live(h, SimRoom(seed=SEED), float(E("RAISE_MIN", 30)), learn=True, hearing=False)
room, re = SimRoom(seed=SEED + 60), h.reaff
h.learning, h.vision, h.hearing = False, True, False
dx, dy = h.cell_dx.ravel(), h.cell_dy.ravel()
prev, prev_pose, rows, loci = None, None, [], []
wrap = lambda a: (a + 180.0) % 360.0 - 180.0
for _ in range(int(float(E("TEST_MIN", 10)) * 60 / OS.DT)):
    room.set_head(h.yaw, h.pitch)
    before, after = room.step()
    S = lambda fr: (lambda a, b: room.sample(fr, a, b, smooth=True, mask=True))
    if prev is None:
        cm = np.zeros(h.cell_dx.shape, np.float32)
    else:
        d = np.array([wrap(h.yaw - prev_pose[0]), h.pitch - prev_pose[1]])
        s = re.s.copy()
        cm_flat = re.change(S(after), S(prev), dx, dy, False)
        cm = cm_flat.reshape(h.cell_dx.shape)
        now, m1 = S(after)(dx, dy)
        pt, mt = S(prev)(dx + d[0], dy + d[1])
        pr, mr = S(prev)(dx, dy)
        g1, mg = S(before)(dx, dy)
        true_c, raw_c, gift_c = np.abs(now - pt) * (m1 & mt), np.abs(now - pr) * (m1 & mr), np.abs(now - g1) * (m1 & mg)
        mean = lambda c, m: float(c.sum() / max(1, m.sum()))
        rows.append((d[0], d[1], s[0], s[1], mean(gift_c, m1 & mg), mean(true_c, m1 & mt), re.left, mean(raw_c, m1 & mr)))
        talk = [p for p in room.people_from_head() if p[2]]
        if talk and 15 < abs(talk[0][0]) < 60:
            # the same with wider receptive fields (each point pools about a degree around it)
            from scipy.ndimage import gaussian_filter
            Aw, Pw, Bw = gaussian_filter(after, 1.2), gaussian_filter(prev, 1.2), gaussian_filter(before, 1.2)
            nw, w1 = S(Aw)(dx, dy)
            tw, wt = S(Pw)(dx + d[0], dy + d[1])
            gw, wg = S(Bw)(dx, dy)
            loci.append((talk[0][0], float(np.hypot(d[0], d[1]))) + tuple(float(dx[int(np.argmax(c))]) for c in (gift_c, true_c, cm_flat, np.abs(nw - gw) * (w1 & wg), np.abs(nw - tw) * (w1 & wt))))
    prev, prev_pose = after, (h.yaw, h.pitch)
    sal, snd, sc = h.salience(cm, None)
    cmd = h.act(sal, snd)
    re.sent(cmd)
R, L = np.array(rows), np.array(loci)
mv = np.hypot(R[:, 0], R[:, 1]) > 0.25
err = np.hypot(R[:, 2] - R[:, 0], R[:, 3] - R[:, 1])
out = {"seed": SEED, "fixed_lamps": E("SIM_HEADLIGHT", "1") == "0", "steps": len(R), "moving_share": round(float(mv.mean()), 3),
       "turn_deg_per_step_median_p90": [round(float(np.median(np.hypot(R[mv, 0], R[mv, 1]))), 2), round(float(np.percentile(np.hypot(R[mv, 0], R[mv, 1]), 90)), 2)],
       "model_yaw_slope": round(float(np.polyfit(R[mv, 0], R[mv, 2], 1)[0]), 2), "model_yaw_r": round(float(np.corrcoef(R[mv, 0], R[mv, 2])[0, 1]), 3),
       "model_error_deg_median_p90": [round(float(np.median(err[mv])), 2), round(float(np.percentile(err[mv], 90)), 2)],
       "while moving: change, mean": {k: round(float(R[mv, i].mean()), 4) for k, i in (("gift", 4), ("true", 5), ("model", 6), ("raw", 7))},
       "at rest: change, mean": {k: round(float(R[~mv, i].mean()), 4) for k, i in (("gift", 4), ("true", 5), ("model", 6), ("raw", 7))} if (~mv).sum() > 5 else None}
if len(L) > 20:
    for name, w in (("all", np.ones(len(L), bool)), ("moving", L[:, 1] > 0.25), ("at rest", L[:, 1] <= 0.25)):
        if w.sum() < 10:
            continue
        out["talker off the middle, " + name] = {"n": int(w.sum()), **{k: {"same_side": round(float(np.mean(np.sign(L[w, i]) == np.sign(L[w, 0]))), 2),
                                                                         "within_15": round(float(np.mean(np.abs(L[w, i] - L[w, 0]) <= 15)), 2)} for k, i in (("gift", 2), ("true", 3), ("model", 4), ("gift, wide fields", 5), ("true, wide fields", 6))}}
print(json.dumps(out, indent=1), flush=True)
open("out/bench/orient_leftover.jsonl", "a").write(json.dumps(out) + "\n")
