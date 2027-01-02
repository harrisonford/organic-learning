"""H23: geometry only, no brain. A point advances at one body a second towards a still prey 8 bodies away, with a hand that turns it to the right at 20, 30 or 40 degrees a second.
Two ways to steer: by where the prey is (turn = gain x bearing) or by how much it slips (turn = N x rotation of the line to the prey: proportional navigation, N = 3 and 1.5 as in two
hunting flies, Fabian et al. 2018). Reported: whether it arrives, how much longer the path is than the straight one, and how far off the prey sits in the eye at 4, 2, 1 and half a body."""
import numpy as np

DT, V, START, CATCH, LIMIT = .002, 1., 8., .15, 60.


def hunt(law, hand, k=1., n=3., start=START):
    p, psi, path, seen, lam0 = np.array([0., 0.]), 0., 0., {}, None
    prey = np.array([start, 0.])
    for _ in range(int(LIMIT / DT)):
        to = prey - p
        dist, lam = np.hypot(*to), np.arctan2(to[1], to[0])
        bearing = (lam - psi + np.pi) % (2 * np.pi) - np.pi
        for mark in (4., 2., 1., .5):
            if dist <= mark and mark not in seen:
                seen[mark] = np.degrees(bearing)
        if dist < CATCH:
            return True, path / start, seen
        spin = 0. if lam0 is None else ((lam - lam0 + np.pi) % (2 * np.pi) - np.pi) / DT
        lam0 = lam
        psi += DT * ((k * bearing if law == "place" else n * spin) - hand)
        p = p + DT * V * np.array([np.cos(psi), np.sin(psi)])
        path += DT * V
    return False, path / start, seen


show = lambda s: " ".join(f"{m:g}: {s[m]:+.0f}" if m in s else f"{m:g}: -" for m in (4., 2., 1., .5))
for deg in (20, 30, 40):
    h = np.radians(deg)
    print(f"hand {deg} degrees a second")
    ok, long, seen = hunt("place", h)
    print(f"   by the place of the prey (gain 1 a second): {'arrives' if ok else 'does not arrive'}, path x{long:.2f}; the prey off ahead, degrees, at bodies {show(seen)}")
    for n in (3., 1.5):
        ok, long, seen = hunt("slip", h, n=n)
        far = V * (n - 1) / h
        ok2, _, _ = hunt("slip", h, n=n, start=.8 * far)
        ok3, _, _ = hunt("slip", h, n=n, start=1.5 * far)
        print(f"   by its slip, N {n:g}: {'arrives' if ok else 'does not arrive'} from 8 bodies, path x{long:.2f}; off ahead at bodies {show(seen)} | radius by my sum {far:.1f} bodies: from 0.8 of it {'arrives' if ok2 else 'does not'}, from 1.5 of it {'arrives' if ok3 else 'does not'}")
