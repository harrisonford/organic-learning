"""Records real runs of the kept heads for the web films (2026-12-12; out/web_videos/): every step of the room
(20 a second), each cell's activity, and where things are. Nothing is drawn here; experiments/web_render.py draws.

    .venv/bin/python experiments/web_capture.py stage1 std4_s10_born dark 9000 60 out/web_videos/work/s1_born.npz
    .venv/bin/python experiments/web_capture.py stage1 std4_s10_adult dark 9000 60 out/web_videos/work/s1_adult.npz
    .venv/bin/python experiments/web_capture.py stage2 young 7 1 180 out/web_videos/work/s2_young.npz
    .venv/bin/python experiments/web_capture.py stage2 learned 7 1 180 out/web_videos/work/s2_learned.npz

stage1: a kept head of the standard life (out/heads/gaze_<name>.pkl), learning off, in a room it never lived in;
`dark`: the camera dark, ears only (the paper's exam). stage2: the kept hour-old hunter of the adult's seed with the
standard's parts (two eyes, the turn without advance beyond 15 degrees, the hold before the strike), learning off, in
the fleeing world; `young`: the strike's synapses as they are at the start of its four-hour life (all at a half);
`learned`: as that same life left them after 240 minutes (out/bench/orient_hunt44.jsonl, kind flee_hold).
"""
import copy, json, os, pickle, sys

import numpy as np

mode = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.environ.setdefault("MUJOCO_GL", "egl")
os.environ.setdefault("SIM_HEADLIGHT", "0")
DT = 0.05
CAM_W, CAM_H = 1056, 576  # the robot's camera as the film shows it: the eye's own picture (264 x 144) drawn four times finer


def display(room):
    """A second renderer on the room's own camera ("eye"), for the film's main picture: the same view the eye gets,
    drawn finer (the eye's picture is 264 x 144 points; this one 1056 x 576), grey as the eye's is."""
    g = room.m.vis.global_
    g.offwidth, g.offheight = max(int(g.offwidth), CAM_W), max(int(g.offheight), CAM_H)
    r = room.mj.Renderer(room.m, CAM_H, CAM_W)

    def shot():
        room.mj.mj_forward(room.m, room.d)
        r.update_scene(room.d, camera="eye")
        return r.render().astype(np.float32).mean(axis=2).astype(np.uint8)
    return shot


def cam_window():
    """CAM="from,to" (seconds of the run): the stretch whose camera pictures are kept (beside the run, <name>_cam.npz)."""
    if not os.environ.get("CAM"):
        return None
    a, b = [float(x) for x in os.environ["CAM"].split(",")]
    return int(round(a / DT)), int(round(b / DT))


def stage1(name, cond, room_seed, seconds, dst):
    # the room and the head exactly as the life's exam has them (experiments/orient_gaze.py `test`). The voices walk:
    # where each stands is recorded at every step (the first captures, 2026-12-12, kept only where they stood at the
    # end, and the adult seemed to score at its control; found and mended 2026-12-13 before any film was made)
    os.environ["JOINT"] = "1"; os.environ["HEAD_CENTRED"] = "1"
    import experiments.orient_gaze as G
    from organic.sim_room import HEAD, ROOM
    h = pickle.load(open(f"{ROOT}/out/heads/gaze_{name}.pkl", "rb"))
    e = h.eye
    e.vision, e.hearing = cond in ("both", "deaf"), cond != "deaf"
    h.neck_yaw, h.prev, e.sac_count, h.neck_moves = float(os.environ.get("START", 0.0)), None, 0, 0  # START: where the neck points at the start (the exam's two starts: 0 and 180)
    room = G.Room(room_seed)
    cap = {}
    sal0, dir0 = e.salience, e.dir_cells

    def sal1(change_map, ild):
        o = sal0(change_map, ild)
        cap["sal"], cap["snd"] = np.array(o[0], float), np.array(o[1], float)
        return o

    def dir1(ild):
        s = dir0(ild)
        if s is None:
            cap["dir"], cap["ears"] = None, None
        else:
            sm = getattr(e, "s_mean", None)
            cap["dir"] = np.abs(np.array(s[:32], float) - (np.array(sm[:32], float) if sm is not None else 0.0))
            lv = np.asarray(ild, float)[:16]
            cap["ears"] = np.concatenate([np.maximum(lv, 0.0), np.maximum(-lv, 0.0)])
        return s

    e.salience, e.dir_cells = sal1, dir1
    n = int(seconds / DT)
    R = {k: [] for k in ("sal", "snd", "dir", "ears", "model", "vor", "eye_v", "neck_v", "gaze", "neck", "pitch", "talk", "sac", "pos", "err", "taz", "tel")}
    win, shot, cam = cam_window(), None, []
    if win:
        shot = display(room)
    z = lambda x, m: np.zeros(m) if x is None else np.asarray(x, float).ravel()[:m]
    for i in range(n):
        cap["dir"], cap["ears"] = None, None
        c0 = getattr(e, "sac_count", 0)
        h.step(room, learn=False)
        R["sal"].append(z(cap.get("sal"), e.n) if e.vision else np.zeros(e.n)); R["snd"].append(z(cap.get("snd"), e.n))
        R["dir"].append(z(cap.get("dir"), 32)); R["ears"].append(z(cap.get("ears"), 32))
        R["model"].append(np.abs(np.asarray(e.reaff.u, float)).ravel()); R["vor"].append(np.abs(np.asarray(h.re_n.u, float)).ravel())
        R["eye_v"].append(np.asarray(e.v, float).copy()); R["neck_v"].append(np.asarray(h.vn, float).copy())
        R["gaze"].append(float(h.neck_yaw + e.yaw)); R["neck"].append(float(h.neck_yaw)); R["pitch"].append(float(e.pitch))
        R["talk"].append(int(room.talking_now)); R["sac"].append(int(getattr(e, "sac_count", 0) > c0))
        R["pos"].append([[float(p[0]), float(p[1])] for p in room.pos])
        tk = [p for p in room.people_from_head() if p[2]]  # the exam's own measure: the sounding voice's bearing from where the eye's mount points, against the eye's turn
        R["err"].append(float(tk[0][0] - e.yaw) if tk else np.nan)
        R["taz"].append(float(tk[0][0]) if tk else np.nan); R["tel"].append(float(tk[0][1]) if tk else np.nan)  # where the sounding voice is in the camera's picture
        if win and win[0] <= i < win[1]:
            cam.append(shot())
    err = np.array(R["err"])
    on = (np.abs(err[~np.isnan(err)]) <= 15.0).tolist()
    np.savez_compressed(dst, **{k: np.array(v, np.float32) for k, v in R.items()}, head=np.array(HEAD[:2], float), room=np.array(ROOM[:2], float),
                        A=np.asarray(e.A, np.float32), M=np.asarray(e.M, np.float32), grid=np.array(e.grid), cell_dx=np.asarray(e.cell_dx, np.float32), cell_dy=np.asarray(e.cell_dy, np.float32),
                        f=np.array(float(room.f) * CAM_W / room.W),
                        meta=json.dumps({"stage": 1, "head": name, "cond": cond, "room_seed": room_seed, "seconds": seconds, "gaze_on_voice": round(float(np.mean(on)), 3) if on else None, "talk_steps": len(on),
                                         "units": int(e.n + 32 + 32 + len(e.reaff.u) + len(h.re_n.u) + 4)}))
    if win:
        np.savez_compressed(dst.replace(".npz", "_cam.npz"), cam=np.array(cam, np.uint8), i0=np.array(win[0]))
    w = int(15 / DT)  # the best and the worst 15 seconds, to choose a stretch by
    hit = np.where(np.isnan(err), np.nan, (np.abs(err) <= 15.0).astype(float))
    sc = [(float(np.nanmean(hit[k: k + w])), k * DT) for k in range(0, max(1, len(hit) - w), 10) if np.sum(~np.isnan(hit[k: k + w])) > w * 0.6]
    if sc:
        print("  15 s stretches by focus: best", [(round(a, 2), b) for a, b in sorted(sc)[-3:]], "worst", [(round(a, 2), b) for a, b in sorted(sc)[:3]])
    print("stage1", name, cond, "gaze on the voice", round(float(np.mean(on)), 3) if on else None, "of", len(on), "talk steps; saccades", int(np.sum(R["sac"])))


def stage2(state, seed, j, seconds, dst):
    os.environ["SECONDS"] = str(seconds)
    import experiments.orient_hunt_film as F
    import experiments.orient_hunt_film_arch as A
    from organic.sim_room import ROOM
    from organic.hunt_room import BOUT
    w_learned = None
    for l in open(f"{ROOT}/out/bench/orient_hunt44.jsonl"):
        r = json.loads(l)
        if r["kind"] == "flee_hold" and r["adult"] == f"prey3f_s{seed}" and r["stage"] == "after 240 min":
            w_learned = np.array(r["strike_synapses"], float)
    hunter0 = F.hunter

    def hunter(kind, sd):
        h = hunter0("hold", sd)
        h.trunk["strike"]["w"] = np.full(22, 0.5) if state == "young" else w_learned.copy()
        return h

    F.hunter = hunter
    ORDER = [("sal", 160), ("snd", 160), ("mem", 160), ("far", 12), ("size", 8), ("binoc", 22), ("dir", 32), ("ear", 32), ("model", 8), ("vor", 8), ("state", 1), ("gen", 4), ("genv", 1),
             ("strike", 1), ("touch", 2), ("hunger", 1), ("m_eye", 2), ("m_neck", 2), ("m_body", 2)]
    REC = {"cells": [], "room": [], "cam": []}
    META = {}
    win, SHOT = cam_window(), {}

    def frame_of(room, h, title, st, t, cap, lv):
        e, b = h.eye, h.trunk
        v = {}
        v["sal"], v["snd"] = lv["sal"](cap.get("sal")), lv["snd"](cap.get("snd"))
        mem = getattr(e, "mem", None)
        v["mem"] = lv["mem"](mem.get("m")) if mem is not None else np.zeros(e.n)
        fr = getattr(h, "far", None)
        v["far"] = lv["far"](fr.get("resp")) if fr is not None else np.zeros(12)
        sz, bn, sk = b.get("size") or {}, b.get("binoc"), b.get("strike") or {}
        v["size"] = lv["size"](sz.get("ans") if st["fresh_size"] else None)
        v["binoc"] = lv["binoc"](bn.get("ans") if (bn is not None and st["fresh_binoc"]) else None)
        v["dir"], v["ear"] = lv["dir"](cap.get("dir")), lv["ild"](cap.get("ears"))
        v["model"], v["vor"] = lv["model"](np.abs(e.reaff.u)), lv["vor"](np.abs(h.re_n.u))
        v["state"] = [float(np.clip((b.get("state") or {}).get("x", 0.0), 0, 1))]
        gen = b.get("gen") or {}
        v["gen"] = lv["gen"](np.abs(np.asarray(gen.get("pair", [0, 0, 0, 0]), float)))
        v["genv"] = [float(np.clip(gen.get("v", 0.0), 0, 1))]
        hot = st["strike_t"] is not None and t - st["strike_t"] < 0.3
        v["strike"] = [1.0 if hot else 0.0]
        v["touch"] = lv["touch"](getattr(room, "touch", (0.0, 0.0)))
        v["hunger"] = [float(np.clip(getattr(e, "hunger", 0.0), 0, 1))]
        felt = getattr(room, "felt", (0.0, 0.0))
        v["m_eye"] = [max(0.0, -float(e.v[0])) / 200.0, max(0.0, float(e.v[0])) / 200.0]
        v["m_neck"] = [max(0.0, -float(h.vn[0])) / 40.0, max(0.0, float(h.vn[0])) / 40.0]
        v["m_body"] = [min(1.0, abs(float(felt[0])) / 4.0), min(1.0, float(felt[1]) / 0.02)]
        if not META:
            META.update({"stage": 2, "state": state, "seed": seed, "room": j, "seconds": seconds, "order": ORDER, "room_size": list(ROOM[:2]), "edge": BOUT["edge"], "furniture": st["furniture"],
                         "units": int(st["cells"]), "w": [float(x) for x in sk["w"]], "binoc_m": [float(x) for x in (0.09 / np.tan(np.radians(np.asarray(bn["alpha"], float))))]})
        REC["cells"].append(np.concatenate([np.clip(np.asarray(v[k], float).ravel()[:m], 0, 1) for k, m in ORDER]).astype(np.float32))
        live = [k for k in range(room.n) if room.gone[k] <= 0]
        px, py = (float(room.pos[live[0]][0]), float(room.pos[live[0]][1])) if live else (np.nan, np.nan)
        REC["room"].append([float(room.head[0]), float(room.head[1]), float(room.heading), float(room.heading + h.neck_yaw + float(e.yaw)), px, py, int(st["caught"]), int(st["flights"]),
                            int(getattr(room, "strikes", 0)), float(np.hypot(px - room.head[0], py - room.head[1])) if live else np.nan])
        pf = room.people_from_head()
        REC["room"][-1] += [float(e.yaw), float(e.pitch), float(pf[live[0]][0]) if live else np.nan, float(pf[live[0]][1]) if live else np.nan]  # the eye in its orbit; the prey in the camera's picture
        if win:
            if "f" not in SHOT:
                SHOT["f"], META["cam_f"] = display(room), float(room.f) * CAM_W / room.W
            k = len(REC["room"]) - 1
            if win[0] <= k < win[1]:
                REC["cam"].append(SHOT["f"]())
        return np.zeros((1, 1, 3), np.uint8)

    class Sink:
        class stdin:
            @staticmethod
            def write(x):
                pass

    A.frame_of = frame_of
    c, f = A.scene("hold", "", seed, j, Sink)
    room = np.array(REC["room"], np.float32)
    np.savez_compressed(dst, cells=np.array(REC["cells"], np.float32), room=room, meta=json.dumps(META))
    if win:
        np.savez_compressed(dst.replace(".npz", "_cam.npz"), cam=np.array(REC["cam"], np.uint8), i0=np.array(win[0]))
    strikes = np.flatnonzero(np.diff(room[:, 8]) > 0) + 1
    catches = np.flatnonzero(np.diff(room[:, 6]) > 0) + 1
    flights = np.flatnonzero(np.diff(room[:, 7]) > 0) + 1
    print("stage2", state, "caught", c, "flights", f, "strikes", len(strikes), "| strike distances (m):", [round(float(room[i - 1, 9]), 2) for i in strikes][:60])
    print("  catches at (s):", [round(i * DT, 1) for i in catches], "| flights at (s):", [round(i * DT, 1) for i in flights][:40], "| strikes at (s):", [round(i * DT, 1) for i in strikes][:80])


if __name__ == "__main__":
    os.makedirs(os.path.dirname(sys.argv[-1]), exist_ok=True)
    if mode == "stage1":
        stage1(sys.argv[2], sys.argv[3], int(sys.argv[4]), float(sys.argv[5]), sys.argv[6])
    else:
        stage2(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), sys.argv[6])
