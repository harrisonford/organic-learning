"""Read a kept head's sound map against where sounds are (2026-12-03 13:10; docs/EXPERIMENT_ORIENTING.md): the head
held still facing front, on N_TEST recordings it did not live in, at moments with one labelled sound: the azimuth of
the sound map's strongest column against the sound's (correlation, and the share on the right side). Also the map's
weights: how much of them sit in each column (a map piled on a few columns points there whatever it hears).

    TAG=final SEED=0 python experiments/orient_mapread.py
"""
import glob, os, pickle, sys
import numpy as np
sys.path.insert(0, os.getcwd())
import experiments.orient_starss as S  # noqa: E402

E = os.environ.get
SEED, N_TEST, TAG = int(E("SEED", 0)), int(E("N_TEST", 8)), E("TAG", "final")
h = pickle.load(open(f"out/bench/heads/{TAG}_s{SEED}_both.pkl", "rb"))
if E("SCALE", "0") == "1":
    # (13:21) synaptic scaling read offline: each site's incoming weights from the direction cells brought to one norm
    # (Turrigiano et al. 1998), so that a site taught often does not win by the sheer size of its weights
    h.A = h.A / (np.linalg.norm(h.A, axis=0, keepdims=True) + 1e-6)
    print("each site's weights scaled to one norm", flush=True)
vids = {os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(S.D, "video_dev", "**", "*.mp4"), recursive=True)}
stems = sorted({os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(S.D, "metadata_dev", "**", "*.csv"), recursive=True)} & vids)
rng = np.random.default_rng(SEED)
stems = [stems[i] for i in rng.permutation(len(stems))][:N_TEST]
gx, gy = h.grid
cols = h.cell_dx[0]
colw = np.abs(h.A).reshape(h.A.shape[0], gy, gx).sum((0, 1))
print(f"{TAG} s{SEED}: the map's weight by column (left to right, azimuth {cols[0]:.0f} to {cols[-1]:.0f}):", np.round(colw / colw.sum(), 2))
M = []
h.learning, h.vision, h.hearing = False, False, True
for st in stems:
    room = S.Room(st)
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
        row = snd.reshape(gy, gx).max(0)
        M.append((float(cols[int(np.argmax(row))]), float(S.wrap(src[0][0]))))
M = np.array(M)
inside = np.abs(M[:, 1]) <= 60
print(f"{TAG} s{SEED}: {len(M)} moments; sounds within +-60: r = {np.corrcoef(M[inside, 0], M[inside, 1])[0, 1]:.2f}, same side {np.mean(np.sign(M[inside, 0]) == np.sign(M[inside, 1])):.2f}; "
      f"all: same side as the sine {np.mean(np.sign(M[:, 0]) == np.sign(np.sin(np.radians(M[:, 1])))):.2f}; the map's chosen column, spread (sd, degrees) {M[:, 0].std():.0f}")
