"""Does Isaac Sim run on this machine at all? (2026-12-04; Kris: "usemos isaac sim"; docs/EXPERIMENT_ORIENTING.md)

The machine is under Isaac Sim's stated minimum (15 GB of memory for 32, 8 GB on the GPU for 16), so before anything is
built on it: start it without a screen, make the smallest room a head could live in (a floor, four walls, a few
coloured boxes, a light), put one small camera in it (264 by 144, as the simulated eye's), turn the camera a few
degrees a step as a neck would, and read: seconds to start, milliseconds a frame, memory and GPU memory taken, and
whether the pictures change when the camera turns.

Runs in Isaac Sim's own environment (~/isaac-sim/venv, Python 3.12), not the project's:

    OMNI_KIT_ACCEPT_EULA=YES ~/isaac-sim/venv/bin/python experiments/isaac_check.py

(The licence is NVIDIA's; Kris said to accept it, 2026-12-04 18:40.)
"""
import json, os, subprocess, sys, time

T0 = time.time()
os.environ.setdefault("OMNI_KIT_ACCEPT_EULA", "YES")


def mem():
    rss = int(open(f"/proc/{os.getpid()}/statm").read().split()[1]) * os.sysconf("SC_PAGE_SIZE") / 2 ** 30
    try:
        gpu = subprocess.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"], capture_output=True, text=True).stdout.strip()
    except Exception:
        gpu = "?"
    return round(rss, 2), gpu


def say(*a):
    print(f"[{time.time() - T0:6.1f}s]", *a, flush=True)


from isaacsim import SimulationApp  # noqa: E402

app = SimulationApp({"headless": True, "width": 264, "height": 144})
say("started; memory (GB), GPU (MB):", mem())
out = {"start_s": round(time.time() - T0, 1), "after_start": mem()}

import numpy as np  # noqa: E402
try:
    from isaacsim.core.api import World
    from isaacsim.core.api.objects import FixedCuboid, VisualCuboid
    from isaacsim.sensors.camera import Camera
    import isaacsim.core.utils.numpy.rotations as rot_utils
    api = "isaacsim.core.api"
except Exception as e:  # older or newer layouts are tried by hand when this fails
    say("import failed:", repr(e))
    app.close()
    sys.exit(2)

world = World(stage_units_in_meters=1.0)
world.scene.add_default_ground_plane()
rng = np.random.default_rng(0)
for i, (x, y) in enumerate([(3, 0), (-3, 0), (0, 3), (0, -3)]):
    world.scene.add(FixedCuboid(prim_path=f"/World/wall{i}", name=f"wall{i}", position=np.array([x, y, 1.5]),
                                scale=np.array([0.1 if x else 6.0, 0.1 if y else 6.0, 3.0]), color=rng.uniform(0.3, 0.9, 3)))
for i in range(8):
    a = rng.uniform(0, 2 * np.pi)
    world.scene.add(VisualCuboid(prim_path=f"/World/box{i}", name=f"box{i}", position=np.array([2.2 * np.cos(a), 2.2 * np.sin(a), rng.uniform(0.3, 1.8)]),
                                 scale=rng.uniform(0.2, 0.6, 3), color=rng.uniform(0.1, 1.0, 3)))
cam = Camera(prim_path="/World/eye", position=np.array([0.0, 0.0, 1.5]), frequency=20, resolution=(264, 144),
             orientation=rot_utils.euler_angles_to_quats(np.array([0, 0, 0]), degrees=True))
world.reset()
cam.initialize()
for _ in range(20):  # the renderer needs some frames before its first picture
    world.step(render=True)
say("scene up; memory, GPU:", mem())
out["after_scene"] = mem()
frames, t = [], time.time()
N = 100
for i in range(N):
    yaw = 3.0 * i
    cam.set_world_pose(position=np.array([0.0, 0.0, 1.5]), orientation=rot_utils.euler_angles_to_quats(np.array([0, 0, yaw]), degrees=True))
    world.step(render=True)
    img = cam.get_rgba()
    if img is not None and getattr(img, "size", 0):
        frames.append(np.asarray(img)[..., :3].astype(np.float32).mean(-1) / 255.0)
dt = (time.time() - t) / N
out.update({"ms_a_frame": round(1000 * dt, 1), "frames_got": len(frames), "after_100_frames": mem()})
if len(frames) > 10:
    F = np.stack(frames[5:])
    out["picture"] = {"shape": list(F.shape[1:]), "mean_light": round(float(F.mean()), 3), "contrast": round(float(F.std()), 3),
                      "mean_change_between_frames": round(float(np.abs(np.diff(F, axis=0)).mean()), 4)}
    np.save("out/bench/isaac_check_frames.npy", F[:20])
say("result:", json.dumps(out))
os.makedirs("out/bench", exist_ok=True)
open("out/bench/isaac_check.json", "w").write(json.dumps({"api": api, **out}, indent=1))
app.close()
