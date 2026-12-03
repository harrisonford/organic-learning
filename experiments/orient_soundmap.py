"""Read the real room's sound map directly (2026-12-03 05:37; docs/EXPERIMENT_ORIENTING.md). A head lives in N_TRAIN
STARSS23 recordings (eyes only, then eyes and ears, as experiments/orient_starss.py); then:

  the teacher   at each moment the sound map was taught with one labelled sound playing, where sight's locus was (the
                azimuth, from the head, of the site that taught) against where the sound was (labels, from the head)
  the map       on N_TEST other recordings, the head held still facing front, at moments with one labelled sound: the
                azimuth of the sound map's strongest column against the sound's

Each as a correlation and the share on the right side (left or right of the head alike).

    SEED=0 N_TRAIN=20 N_TEST=8 python experiments/orient_soundmap.py
"""
import copy, glob, os, sys, time
import numpy as np
sys.path.insert(0, os.getcwd())
import experiments.orient_starss as S  # noqa: E402
from organic.orient import CollicularHead  # noqa: E402

E = os.environ.get
SEED, N_TRAIN, N_TEST = int(E("SEED", 0)), int(E("N_TRAIN", 20)), int(E("N_TEST", 8))
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731
vids = {os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(S.D, "video_dev", "**", "*.mp4"), recursive=True)}
stems = sorted({os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(S.D, "metadata_dev", "**", "*.csv"), recursive=True)} & vids)
rng = np.random.default_rng(SEED)
stems = [stems[i] for i in rng.permutation(len(stems))]
test_s, train_s = stems[:N_TEST], stems[N_TEST: N_TEST + N_TRAIN]

h = CollicularHead(n_bands=S.NB, seed=SEED, babble=120.0)
h.s_mean_rate = float(E("S_MEAN_RATE", 0.01))  # (06:04)
print("s_mean_rate", h.s_mean_rate, flush=True)
for st in train_s:
    S.live(h, S.Room(st), learn=True, hearing=False)
say("eyes-only life done")
teach = []  # (site azimuth, sound azimuth) from the head
for st in train_s:
    room = S.Room(st)
    h.learning, h.vision, h.hearing = True, True, True
    for t in range(room.steps):
        cm = room.change_map(t, h)
        ild, level = S.ears(room.X, room.sr, t, h.yaw)
        if ild is not None:
            room.level_floor = level if room.level_floor is None else min(level, room.level_floor + 0.002)
            if level < room.level_floor + 1.0:
                ild = None
        sal, snd, sc = h.salience(cm, ild)
        src = room.sources(t)
        if sc is not None and len(src) == 1 and sal.max() > 4 * np.median(sal) + 0.05:
            k = int(np.argmax(sal))
            teach.append((float(h.cell_dx.ravel()[k]), float(S.wrap(src[0][0] - h.yaw))))
        cmd = h.act(sal, snd)
        h.calibrate(room.patches(t, h), cmd)
        h.bind_sound(sal, sc)
say("eyes-and-ears life done")
T = np.array(teach)
# labels' azimuth is counter-clockwise (left positive); the sites' dx is the head's yaw direction (yaw adds dx); so
# a sound at label-relative azimuth a sits at site dx = a
inside = np.abs(T[:, 1]) <= 60
print(f"the teacher: {len(T)} moments; sound within the field (+-60) {inside.mean():.2f} of them; there r = {np.corrcoef(T[inside, 0], T[inside, 1])[0, 1]:.2f}, "
      f"same side {np.mean(np.sign(T[inside, 0]) == np.sign(T[inside, 1])):.2f}, within 15 degrees {np.mean(np.abs(T[inside, 0] - T[inside, 1]) <= 15):.2f}")
gx, gy = h.grid
cols = h.cell_dx[0]
M = []
h.learning, h.vision, h.hearing = False, False, True
for st in test_s:
    room = S.Room(st)
    h.yaw, h.pitch = 0.0, 0.0
    for t in range(room.steps):
        src = room.sources(t)
        if len(src) != 1:
            continue
        ild, level = S.ears(room.X, room.sr, t, 0.0)
        if ild is None:
            continue
        _, snd, sc = h.salience(np.zeros(h.cell_dx.shape, np.float32), ild)
        if sc is None or snd.max() <= 0:
            continue
        row = snd.reshape(gy, gx)[0]
        M.append((float(cols[int(np.argmax(row))]), float(S.wrap(src[0][0]))))
M = np.array(M)
inside = np.abs(M[:, 1]) <= 60
print(f"the map: {len(M)} moments with one sound and a sound map that answers; within the field {inside.mean():.2f}; there r = {np.corrcoef(M[inside, 0], M[inside, 1])[0, 1]:.2f}, "
      f"same side {np.mean(np.sign(M[inside, 0]) == np.sign(M[inside, 1])):.2f}; all moments: same side as the sound's sine {np.mean(np.sign(M[:, 0]) == np.sign(np.sin(np.radians(M[:, 1])))):.2f}")
