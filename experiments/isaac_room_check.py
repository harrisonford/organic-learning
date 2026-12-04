"""Is the Isaac Sim room the room the head expects? (2026-12-04 20:10; organic/isaac_room.py)

1. Where things appear: a person is stood 2 m from the head, 30 degrees to its left; the place in the picture where
   the picture changes most when they appear must be read by `sample` at about (+30, +8.5) degrees.
2. How late the picture is: after a person is moved, how many renders until the picture stops changing (the head must
   never be shown a picture of a moment ago).
3. What a step costs, and what the pictures are like (light, contrast, change when the head turns 3 degrees, change
   when only the world moves), beside the MuJoCo room's numbers.

    ~/isaac-sim/venv/bin/python experiments/isaac_room_check.py
"""
import json, os, sys, time
import numpy as np
sys.path.insert(0, os.getcwd())
from organic.isaac_room import start, IsaacRoom, _SC, gpu_temperature  # noqa: E402

T0 = time.time()
start()
from PIL import Image  # noqa: E402
import organic.isaac_room as IR  # noqa: E402

out = {}
room = IsaacRoom(seed=0)
print(f"[{time.time() - T0:5.1f}s] room up", flush=True)
HEADP = np.array([3.0, 2.5])


def stand(az_deg, dist=2.0):
    a = np.radians(az_deg)
    room.ppl[:] = [(-50, -50, 0)] * len(room.ppl)
    room.ppl[0] = (HEADP[0] + dist * np.cos(a), HEADP[1] + dist * np.sin(a), 0.0)


def settled(n=8):
    old = IsaacRoom.RENDERS
    IsaacRoom.RENDERS = n
    f = room.look()
    IsaacRoom.RENDERS = old
    return f


# 2. lateness first (the rest needs settled pictures)
room.set_head(0.0, 0.0)
stand(180.0)
settled()
late = []
for trial, az in enumerate((30.0, -40.0, 10.0, -20.0)):
    stand(az)
    IsaacRoom.RENDERS = 1
    seq = [room.look() for _ in range(6)]
    final = settled()
    d = [float(np.abs(f - final).mean()) for f in seq]
    late.append(next((i + 1 for i, x in enumerate(d) if x < 2e-3), 7))
    print("  moved to", az, "difference from the settled picture after 1..6 renders:", [round(x, 4) for x in d], flush=True)
need = int(max(late))
out["renders_until_the_picture_is_current"] = late
IsaacRoom.RENDERS = need
# 1. where things appear
stand(180.0)
empty = settled()
res = {}
dxg, dyg = np.meshgrid(np.arange(-55, 55.5, 1.0), np.arange(-38, 38.5, 1.0))
for az in (30.0, -30.0, 0.0):
    stand(az)
    f = settled()
    diff = np.abs(room.sample(f, dxg.ravel(), dyg.ravel(), smooth=True) - room.sample(empty, dxg.ravel(), dyg.ravel(), smooth=True)).reshape(dxg.shape)
    face = diff * (dyg > 3)  # the face is above the horizon, the body below
    k = int(np.argmax(face))
    res[str(az)] = {"read_at_azimuth": float(dxg.ravel()[k]), "elevation": float(dyg.ravel()[k]), "expected": [az, 8.5]}
    Image.fromarray((np.clip(f, 0, 1) * 255).astype(np.uint8)).resize((528, 288)).save(f"out/bench/isaac_room_person_{int(az)}.png")
out["a person 2 m away at an azimuth"] = res
# pitch: the head looks up 10 degrees; the person at 0 must be read 10 degrees lower
stand(0.0)
room.set_head(0.0, 10.0)
f = settled()
room.set_head(0.0, 0.0)
e2 = None
room.ppl[0] = (-50, -50, 0)
room.set_head(0.0, 10.0)
e2 = settled()
diff = np.abs(room.sample(f, dxg.ravel(), dyg.ravel(), smooth=True) - room.sample(e2, dxg.ravel(), dyg.ravel(), smooth=True)).reshape(dxg.shape) * (dyg > -6)
k = int(np.argmax(diff))
out["head pitched up 10: the face is read at"] = [float(dxg.ravel()[k]), float(dyg.ravel()[k]), "expected about [0, -1.5]"]
# 3. cost and the pictures
room = IsaacRoom(seed=0)
room.set_head(0.0, 0.0)
frames, t = [], time.time()
for i in range(200):
    room.set_head(3.0 * (i // 2 % 2), 0.0) if i >= 100 else None
    frames.append(room.step()[1])
dt = (time.time() - t) / 200
F = np.stack(frames)
out.update({"renders_a_look": need, "ms_a_step": round(1000 * dt, 1), "mean_light": round(float(F.mean()), 3), "contrast": round(float(F.std()), 3),
            "change_world_only": round(float(np.abs(np.diff(F[:100], axis=0)).mean()), 4), "change_head_turning_3_degrees": round(float(np.abs(np.diff(F[100:], axis=0)).mean()), 4),
            "ears_level": round(float(room.ears()[1]), 2), "gpu_C": gpu_temperature()})
Image.fromarray((np.clip(frames[50], 0, 1) * 255).astype(np.uint8)).resize((528, 288)).save("out/bench/isaac_room_view.png")
print(json.dumps(out, indent=1), flush=True)
open("out/bench/isaac_room_check.json", "w").write(json.dumps(out, indent=1))
IR._APP.close()
