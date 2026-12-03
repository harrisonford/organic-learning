"""Orienting that is learned: a head that turns its eyes to what moves and to what sounds (2026-12-02 22:15;
docs/EXPERIMENT_ORIENTING.md; Kris: "focus on eye and neck movement to follow objects, add sound, play with the senses").

No controller is written and no target is given. The head has a field of view and a fovea at its centre; four motor
units (left, right, up, down) turn it, with inertia; at first it moves by itself (spontaneous movement, as infants and
songbirds' basal-ganglia loop do: Ölveczky et al. 2005). What it learns is which motor command, from which state of its
senses, is followed by something new landing in the fovea:

- **Vision**: a coarse periphery of the whole field (cells of a few degrees, the magnocellular glance) reports change
  that the head's own movement does not explain: the view is compared with the world as it was, shifted by the head's
  own movement (efference copy; the corollary discharge that keeps the world still during eye movements: Sommer & Wurtz
  2006). Only independent motion counts.
- **Hearing** (optional): two ears on the sides of the head give, in each frequency band, the level difference between
  them; a population of direction cells with tuning at random reads it (no formula of direction is given; the map is
  calibrated by what follows, as the barn owl's is by vision: Knudsen & Knudsen 1989). Turning the head changes the
  difference, which is how front and back are told apart.
- **The signal that teaches**: how much independent motion lands in the fovea after a movement, against its usual
  level; a short-latency dopamine-like signal for unexpected sensory events reinforces the action that caused them
  (Redgrave & Gurney 2006, "action discovery"). Three factors: the trace of (what the senses reported) x (how the motor
  units deviated from their usual drive) x (that signal less its mean) (node perturbation: Fiete, Fee & Seung 2007).

The parts that can be cut or changed for the tests: the eyes (`vision=False`: the periphery and fovea go dark), the ears
(`hearing=False`), the ears swapped (`swap_ears`), the motor gain (`gain`).
Mine: the field (120 x 80 degrees), the periphery's cells (16 x 10), the fovea (+-15 degrees), the motor noise, the
trace (0.3 s), the rate, the direction cells (32).
"""
import numpy as np


class OrientingHead:
    def __init__(self, n_bands=16, n_dir=32, seed=0, field=(120.0, 80.0), grid=(16, 10), fovea=15.0,
                 noise=0.6, rate=0.02, trace=0.3, dt=0.05, max_speed=120.0):
        self.rng = np.random.default_rng(seed)
        self.field, self.grid, self.fovea, self.dt = field, grid, fovea, dt
        gx, gy = grid
        xs = (np.arange(gx) + 0.5) / gx * field[0] - field[0] / 2
        ys = (np.arange(gy) + 0.5) / gy * field[1] - field[1] / 2
        self.cell_dx, self.cell_dy = np.meshgrid(xs, ys)  # offsets of the periphery's cells from the head's direction
        self.n_vis, self.n_dir = gx * gy, n_dir
        # hearing: direction cells with random tuning on the bands' level differences (born, not learned here)
        self.Wd = self.rng.normal(0, 1, (n_dir, n_bands)).astype(np.float32) / np.sqrt(n_bands)
        self.bd = self.rng.normal(0, 0.3, n_dir).astype(np.float32)
        self.W = self.rng.normal(0, 0.01, (4, self.n_vis + n_dir)).astype(np.float32)
        self.noise, self.rate, self.k_trace = noise, rate, float(np.exp(-dt / trace))
        self.E = np.zeros_like(self.W)
        self.m_mean = np.zeros(4, np.float32)
        self.r_mean, self.r_var = 0.0, 1.0
        self.yaw, self.pitch, self.v = 0.0, 0.0, np.zeros(2, np.float32)
        self.max_speed, self.gain = max_speed, 1.0
        self.vision, self.hearing, self.swap_ears, self.learning = True, True, False, True
        self.x_mean = None

    def senses(self, change_map, ild):
        """The input: the periphery's independent change (gy x gx) and the direction cells from the bands' level
        differences (or zeros for a sense that is cut), each scaled to unit length."""
        v = change_map.ravel().astype(np.float32) if self.vision else np.zeros(self.n_vis, np.float32)
        v = v / (np.linalg.norm(v) + 1e-6)
        if self.hearing and ild is not None:
            d = np.asarray(ild, np.float32)
            if self.swap_ears:
                d = -d
            s = np.maximum(self.Wd @ d + self.bd, 0)
            s = s / (np.linalg.norm(s) + 1e-6)
        else:
            s = np.zeros(self.n_dir, np.float32)
        return np.concatenate([v, s])

    def act(self, x):
        """Motor units: their drive from the senses plus spontaneous noise; the head turns by the difference of the
        opposing pairs, with inertia and a speed limit. Returns the deviation of the motor units from their usual drive
        (what the trace credits)."""
        # (22:15) the senses as departures from their usual pattern (a running mean): a constant input is no signal, and
        # without this the always-positive input acted as a bias that the noise of the teaching signal pushed one way
        # (the head ended pinned at the end of its tilt)
        if self.x_mean is None:
            self.x_mean = x.copy()
        self.x_mean += 0.01 * (x - self.x_mean)
        x = x - self.x_mean
        drive = self.W @ x
        m = np.maximum(drive + self.rng.normal(0, self.noise, 4).astype(np.float32), 0)
        dev = m - self.m_mean
        self.m_mean += 0.01 * (m - self.m_mean)
        cmd = np.array([m[1] - m[0], m[2] - m[3]], np.float32) * 60.0 * self.gain  # degrees a second
        self.v = 0.7 * self.v + 0.3 * cmd
        sp = float(np.linalg.norm(self.v))
        if sp > self.max_speed:
            self.v *= self.max_speed / sp
        self.yaw = (self.yaw + self.v[0] * self.dt + 180.0) % 360.0 - 180.0
        self.pitch = float(np.clip(self.pitch + self.v[1] * self.dt, -60.0, 60.0))
        self.E = self.k_trace * self.E + np.outer(dev, x)
        return dev

    def learn(self, r):
        """The third factor: the change landing in the fovea, against its usual size."""
        if not self.learning:
            return
        d = r - self.r_mean
        self.r_mean += 0.01 * d
        self.r_var += 0.01 * (d * d - self.r_var)
        self.W += self.rate * (d / (np.sqrt(self.r_var) + 1e-6)) * self.E
        n = np.linalg.norm(self.W, axis=1, keepdims=True)
        self.W *= np.minimum(1.0, 3.0 / (n + 1e-9))  # each unit's synapses share a budget
