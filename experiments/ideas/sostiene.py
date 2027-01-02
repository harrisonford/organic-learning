"""H25: does the robot lose a thing after it learned its body, or does it hold it off to one side? Read from the looks the plasticity line saved for its L148 (nothing is run here).
Each look is 8 s of the angle between the gaze and the target. Reported, for the searching brain: where the target sits over the last quarter of the look, how much it wobbles there,
and on which side, counted along the sign of the pull that life learned. Usage: sostiene.py FOLDER (the one with things_body_21.npz ... body_things_23.npz)."""
import sys
from pathlib import Path
import numpy as np

folder = Path(sys.argv[1])
end = lambda x: np.median(x[..., -100:], -1)
wob = lambda x: np.percentile(x[..., -100:], 75, -1) - np.percentile(x[..., -100:], 25, -1)
rows = {}
for arm, body in (("things_body", 2), ("body_things", 1)):
    for seed in (21, 22, 23):
        z = np.load(folder / f"{arm}_{seed}.npz", allow_pickle=True)
        t, s = z["tests"][:, 1], np.sign(float(z["pull"]))                       # stage x pull (none, this one) x what (dot, A, B) x start side x step
        for name, st, pl in (("birth, no pull", 0, 0), ("after the body, no pull", body, 0), ("after the body, with the pull", body, 1)):
            rows.setdefault(name, []).append((end(t[st, pl]) * s, wob(t[st, pl])))
print("where the target sits, degrees along the sign of the learned pull (+ = the side the stored correction pushes to); 6 lives x 2 start sides")
for name, r in rows.items():
    e, w = np.array([a for a, _ in r]), np.array([b for _, b in r])            # life x what x side
    for what, k in (("dot alone", [0]), ("a thing", [1, 2])):
        x, y = e[:, k].ravel(), w[:, k].ravel()
        print(f"   {name:30s} {what:9s}: mean {x.mean():+5.0f}, from {x.min():+4.0f} to {x.max():+4.0f}; off the front {np.abs(x).mean():3.0f} on average; "
              f"on the + side {int((x > 0).sum()):2d} of {len(x)}; beyond 20 degrees {int((np.abs(x) > 20).sum()):2d} of {len(x)}; wobble {y.mean():3.0f} (most {y.max():3.0f})")
