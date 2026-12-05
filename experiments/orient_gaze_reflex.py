"""The person's head's reflex and neck gain read minute by minute through a life (2026-12-04 23:40;
docs/EXPERIMENT_ORIENTING.md).

Why: the reflex (the eye turned back by what the neck's command is predicted to do to the view) learns slowly in
Isaac Sim's room and the real rooms, does not relearn a weaker neck or a stronger eye, and in one life of six with the
head-centred sound map (seed 1, `organic-gaze-v6-s1`) the body learned in the eyes' life came apart in the life with
ears (the neck's gain -0.97, the eye's model -0.15, then no movement at all). Nothing is changed here; the same life
is lived and read each simulated minute:

  taught       steps on which the reflex's model was taught (the neck's command traces alive, the eye's quiet)
  neck_moving  steps with the neck turning faster than 5 degrees a second
  following    steps with the neck following the eye
  edge         steps with the eye within a degree of its orbit's edge (yaw)
  reflex       slope of the reflex's predicted shift against the neck's true turn, over the minute's steps
  slip_along   mean slip on taught steps, signed by the neck's turn (positive: the view slips as if the reflex were
               too weak ... the sign is read from the data, not assumed: see `slip_vs_gain` below)
  neck_gain    the neck's learned gain (1 = a command that recentres the eye)
  moves        neck movements ended in the minute; `against`: those whose command and measured turn disagree in sign
  eye_model    slope of the eye's forward model against its own turns

    SEED=1 HEAD_CENTRED=1 .venv/bin/python experiments/orient_gaze_reflex.py
"""
import json, os, sys, time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from organic.sim_room import SimRoom  # noqa: E402
from organic.gaze_head import GazeHead  # noqa: E402

E = os.environ.get
SEED, DT = int(E("SEED", 1)), 0.05
EYES_MIN, EARS_MIN = float(E("EYES_MIN", 30)), float(E("EARS_MIN", 30))
T0 = time.time()


def say(*a):
    print(f"[{time.time() - T0:6.0f}s]", *a, flush=True)


STEPS = []  # every step, for reading afterwards (DUMP=1): see the names in `COLS`
COLS = ("life", "neck_yaw", "neck_pitch", "vn_yaw", "vn_pitch", "turn", "predicted", "predicted_pitch", "slip_yaw", "slip_pitch", "taught",
        "eye_traces", "neck_traces", "eye_yaw", "eye_pitch", "following", "steady_gain_before", "steady_gain_after", "neck_gain")


def steady(h):
    """The reflex's model read directly: the shift a step it predicts for a steady command, over the neck's true turn a
    step for that command (1 = the eye is turned back exactly as far as the head turns, the neck level)."""
    return float(h.re_n.F[0, 0::2].sum() / (60.0 * h.neck_gain * DT))


def live(h, room, minutes, hearing, tag, rows):
    h.eye.vision, h.eye.hearing = True, hearing
    per = int(60 / DT)
    for minute in range(int(minutes)):
        c = {"taught": 0, "neck_moving": 0, "following": 0, "edge": 0, "moves": 0, "against": 0}
        pred, slips, ends = [], [], []
        for _ in range(per):
            y0, mv = h.neck_yaw, h.move
            quiet = (float(np.linalg.norm(h.eye.v)) < 5.0 and getattr(h.eye, "sac_left", 0.0) <= 1e-9) if h.teach_reflex == "eye at rest" else float(h.eye.reaff.u @ h.eye.reaff.u) < 1e-4
            teach = h.prev is not None and float(h.re_n.u @ h.re_n.u) > 1e-6 and quiet
            v0, g0, eu, nu = float(h.vn[0]), steady(h), float(h.eye.reaff.u @ h.eye.reaff.u), float(h.re_n.u @ h.re_n.u)
            h.step(room, learn=True)
            d = (h.neck_yaw - y0 + 180.0) % 360.0 - 180.0
            if E("DUMP") == "1":
                STEPS.append((float(hearing), h.neck_yaw, h.neck_pitch, h.vn[0], h.vn[1], d, h.re_n.s[0], h.re_n.s[1], h.re_n.slip[0], h.re_n.slip[1],
                              float(teach), eu, nu, h.eye.yaw, h.eye.pitch, float(h.following), g0, steady(h), h.Wn[0, 0] * 60.0 * h.neck_gain * h.T_NECK))
            if teach:
                c["taught"] += 1
                if abs(v0) > 5.0:
                    slips.append(float(h.re_n.slip[0]) * np.sign(v0))
            c["neck_moving"] += float(np.linalg.norm(h.vn)) >= 5.0
            c["following"] += bool(h.following)
            c["edge"] += abs(h.eye.yaw) >= h.orbit[0] - 1.0
            if abs(d) > 0.2:
                pred.append((d, float(h.re_n.s[0])))
            if mv is not None and h.move is not mv:
                D, C = -mv["D"], mv["C"] * DT / h.T_NECK
                if float(np.hypot(D[0], D[1])) > 2.0:
                    c["moves"] += 1
                    c["against"] += bool(D[0] * C[0] < 0 and abs(D[0]) > 1.0)
                    ends.append((round(float(D[0]), 1), round(float(C[0] * 60 * h.T_NECK), 1)))
        P = np.array(pred) if len(pred) > 30 else None
        k = h.knowledge()
        row = {"life": tag, "minute": minute + 1, **{a: int(b) for a, b in c.items()},
               "reflex": round(float(np.polyfit(P[:, 0], P[:, 1], 1)[0]), 2) if P is not None else None,
               "slip_along": round(float(np.mean(slips)), 3) if len(slips) > 10 else None,
               "neck_gain": k["neck_gain_yaw"], "eye_model": k["eye_model_slope"], "eye_map": k["eye_map_slope_yaw"],
               "steady_gain": round(steady(h), 2), "F_norm": round(float(np.linalg.norm(h.re_n.F)), 3), "neck_yaw_speed": round(float(abs(h.vn[0])), 1),
               "last_moves_turn_vs_asked": ends[-3:]}
        if getattr(h.re_n, "field", None) is not None:  # each set's strength for a steady pan (1 = the whole turn)
            row["reflex_by_elevation"] = [round(float(f[0, 0::2].sum() / (60.0 * h.neck_gain * DT)), 2) for f in h.re_n.Fg]
        rows.append(row)
        say(json.dumps(row))


if __name__ == "__main__":
    h = GazeHead(seed=SEED, head_centred=E("HEAD_CENTRED", "1") == "1", born_reflex=float(E("BORN_REFLEX")) if E("BORN_REFLEX") else None)
    h.follow = E("FOLLOW", "smooth")
    h.feel_turn = E("FEEL_TURN", "1") == "1"  # (2026-12-05 04:02) 0: followings ended only by the reflex, as through 03:50
    if E("MEND", "0") != "7":  # 7: the head as it is now (all mends, the reflex's rate 0.01); 0: as through 2026-12-04
        h.old_reflex()
    if E("MEND", "0") not in ("0", "7"):
        # (2026-12-04 23:55) 1: the reflex taught whenever the eye itself is at rest; 2: also motion detectors that
        # answer nothing on a still picture (the reflex's and the eye's own); 3: only the detectors
        if E("MEND") in ("1", "2"):
            h.teach_reflex = "eye at rest"
        if E("MEND") in ("2", "3"):
            h.re_n.still_is_still = h.eye.reaff.still_is_still = True
        # (2026-12-05 00:52) 4: mirrored motion detectors (organic/orient.py `mirror`) and the reflex taught whenever the eye is
        # at rest; 5: mirrored detectors alone
        # (01:08) 6: as 4, and no shift of its own counted for an eye felt at rest (organic/gaze_head.py `rest_is_rest`)
        if E("MEND") in ("4", "5", "6"):
            h.re_n.mirror = h.eye.reaff.mirror = True
        if E("MEND") in ("4", "6"):
            h.teach_reflex = "eye at rest"
        h.rest_is_rest = E("MEND") == "6"
    if E("RATE"):
        h.re_n.rate = float(E("RATE"))  # the reflex's rate of learning (0.03 as the eye's own model)
    if E("FORGET"):
        h.re_n.forget = float(E("FORGET"))  # the fading of the reflex's model (2e-4 a step in use)
    h.neck_latency, h.eye_free = float(E("NECK_LAT", 0)), E("EYE_FREE", "1") == "1"  # (2026-12-05 04:45) options
    if E("FIELD"):
        h.reflex_by_elevation(int(E("FIELD")))  # (2026-12-05 04:06) the reflex's weights in sets by the gaze's elevation
    if E("BORN") == "1":
        # (2026-12-05 02:28) the standard life's start: its examination at birth comes first (experiments/orient_gaze.py);
        # the head itself is not touched by it, yet lives differ with and without it (seed 5 comes apart only with it)
        import experiments.orient_gaze as og
        og.test("born", h, {})
    rows = []
    live(h, SimRoom(seed=SEED, H=144, W=264), EYES_MIN, False, "eyes", rows)
    live(h, SimRoom(seed=SEED + 1, H=144, W=264), EARS_MIN, True, "eyes and ears", rows)
    os.makedirs("out/bench", exist_ok=True)
    open("out/bench/orient_gaze_reflex.jsonl", "a").write(json.dumps({"seed": SEED, "mend": E("MEND", "0"), "rate": E("RATE"), "forget": E("FORGET"), "head_centred": E("HEAD_CENTRED", "1") == "1", "rows": rows}) + "\n")
    if E("DUMP") == "1":
        np.savez_compressed(f"out/bench/orient_gaze_reflex_s{SEED}_m{E('MEND', '0')}{'_r' + E('RATE') if E('RATE') else ''}{'_f' + E('FORGET') if E('FORGET') else ''}{'_born' if E('BORN') == '1' else ''}{'_br' + E('BORN_REFLEX') if E('BORN_REFLEX') else ''}{'_ft' + E('FEEL_TURN') if E('FEEL_TURN') else ''}{'_field' + E('FIELD') if E('FIELD') else ''}{'_lat' + E('NECK_LAT') if E('NECK_LAT') else ''}{'_free' if E('EYE_FREE') == '1' else ''}.npz", steps=np.array(STEPS, np.float32), cols=np.array(COLS))
    say("DONE")
