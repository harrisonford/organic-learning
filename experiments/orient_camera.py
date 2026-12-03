"""The head on a flat camera, as on the page (2026-12-03 02:08; organic/orient.py CameraNeck; docs/EXPERIMENT_ORIENTING.md
stage 0). Before it goes on the page: does the head, moving a window over a still camera's frames, keep a speaker in
its window more than a still window or a wandering one?

The camera: the front 70 x 40 degrees of STARSS23's 360-degree videos (2 pixels a degree: 140 x 80), as a laptop's
camera would see a room; the window: half the frame's height (40 pixels, +-10 degrees). Speakers are labelled (only to
measure). Heads: born, and calibrated first in the synthetic world (experiments/orient_lab2.py, 30 minutes, eyes only),
both living (learning on) in the crops of TRAIN recordings, then tested on TEST others (learning off). Measured: while a
labelled speaker is inside the camera's view, the share of time they are inside the window.

    python experiments/orient_camera.py
"""
import copy, glob, json, os, sys, time
import numpy as np
sys.path.insert(0, os.getcwd())
from organic.orient import CameraNeck, CollicularHead  # noqa: E402
import experiments.orient_starss as S  # noqa: E402

E = os.environ.get
SEED, N_TRAIN, N_TEST = int(E("SEED", 0)), int(E("N_TRAIN", 30)), int(E("N_TEST", 10))
FOV_H, FOV_V = 70, 40
t0 = time.time()
say = lambda *a: print(f"[{time.time() - t0:6.0f}s]", *a, flush=True)  # noqa: E731


def crop(F):
    """The front FOV_H x FOV_V degrees of each 360-degree frame (180 x 90 at 2 degrees a pixel), at 2 pixels a degree."""
    W, H = F.shape[2], F.shape[1]
    c0, c1 = int((180 - FOV_H / 2) / 360 * W), int((180 + FOV_H / 2) / 360 * W)
    r0, r1 = int((90 - FOV_V / 2) / 180 * H), int((90 + FOV_V / 2) / 180 * H)
    C = F[:, r0:r1, c0:c1]
    return np.repeat(np.repeat(C, 2, axis=1), 2, axis=2)  # 1 degree a pixel → 2 pixels a degree


def live(neck, room, learn):
    F = crop(room.F)
    if neck.head is not None:
        neck.head.learning = learn
    neck.before = None
    inside = in_win = 0
    chance = 0.0
    ly, lp = FOV_H / 2 - 10, FOV_V / 2 - 10  # where the window's centre can be (degrees)
    ov = lambda a, lim: max(0.0, min(a + 10, lim) - max(a - 10, -lim)) / (2 * lim)  # noqa: E731
    for t in range(min(len(F), room.steps)):
        cx, cy = neck.step(F[t])
        x_deg = (cx - F.shape[2] / 2) / 2.0  # window centre in degrees, right positive
        for az, el in room.speakers(t):
            s_x = -az  # labels: azimuth counter-clockwise (left positive)
            if abs(s_x) <= FOV_H / 2 and abs(el) <= FOV_V / 2:
                inside += 1
                in_win += abs(s_x - x_deg) <= 10 and abs(el - (FOV_V / 2 - cy / 2.0)) <= 10
                chance += ov(s_x, ly) * ov(el, lp)  # (03:03) a window placed anywhere it can be
                break
    live.chance = getattr(live, "chance", 0.0) + chance
    return inside, in_win


class Still:
    def __init__(self, head):
        self.head, self.before = head, None

    def step(self, frame):
        return frame.shape[1] / 2, frame.shape[0] / 2


if __name__ == "__main__":
    vids = {os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(S.D, "video_dev", "**", "*.mp4"), recursive=True)}
    stems = sorted({os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(S.D, "metadata_dev", "**", "*.csv"), recursive=True)} & vids)
    rng = np.random.default_rng(SEED)
    stems = [stems[i] for i in rng.permutation(len(stems))]
    test_s, train_s = stems[:N_TEST], stems[N_TEST: N_TEST + N_TRAIN]
    # a head calibrated in the synthetic world first
    os.environ.update(VISION_MIN="0", SOUND_MIN="0", RELEARN_MIN="0", TEST="1")
    lab = {}
    exec(open("experiments/orient_lab2.py").read().split("test_min = TEST")[0], lab)
    born = CollicularHead(n_bands=16, seed=SEED, babble=120.0)
    born.hearing = False
    synth = copy.deepcopy(born)
    lab["run"](synth, lab["World"](SEED + 2), 30.0, learn=True)
    say("synthetic calibration", lab["calibration"](synth))
    res = {"seed": SEED}

    def test(name, neck):
        tot = [0, 0]
        live.chance = 0.0
        for st in test_s:
            a, b = live(neck, S.Room(st), learn=False)
            tot[0] += a
            tot[1] += b
        res[name] = round(tot[1] / max(1, tot[0]), 3)
        res["chance"] = round(live.chance / max(1, tot[0]), 3)
        say(name, res[name], f"(speaker in view {tot[0]} steps; a window placed anywhere: {res['chance']})")

    test("still window", Still(None))
    test("born head, as born", CameraNeck(copy.deepcopy(born)))
    test("synthetic head, as calibrated there", CameraNeck(copy.deepcopy(synth)))
    for name, h in (("born", born), ("synthetic", synth)):
        nk = CameraNeck(copy.deepcopy(h))
        for st in train_s:
            live(nk, S.Room(st), learn=True)
        test(f"{name} head after living in {len(train_s)} camera crops", nk)
    open("out/bench/orient_camera.jsonl", "a").write(json.dumps(res) + "\n")
    say("DONE")
