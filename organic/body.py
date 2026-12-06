"""The neck's body and what it feels of itself (2026-12-03 19:15; docs/RESEARCH_BODY_SIGNALS.md section 7; Kris 18:40:
"lo que quiero es que sea como lo más estado del arte posible y asociado a research ... lo mejor implementado
biológicamente").

Per motor (pan, tilt), the body (7.1):
  A   activity ("ATP"): the effort low-passed over a few seconds; effort counts speed, acceleration and, for the tilt,
      the torque that holds the head against gravity (postural work)
  M   fast metabolites ("lactate, H+, Pi"): dM/dt = k A - M / tau_M (tau_M about 40 s)
  Tc, Th  core and housing heat, a two-node thermal model as a servo's (heat in grows with effort squared, as I^2 R;
      core to housing in about 4 s, housing to the room in about 6 minutes: Kawaharazuka et al. 2024's numbers)
  capacity: the three-compartment motor-unit fatigue model (Xia & Frey Law 2008): active, fatigued and resting
      fractions; the fatigued fraction caps the speed the motor can give, so overuse really weakens it
  shutdown: above the housing's limit the motor's torque goes off and stays off while it cools (a servo's rule)

What it feels (7.2), each motor's channels kept apart (Craig 2002):
  effort  group III-like: responds to activity and adapts within about 2 s
  fatigue group IV metaboreceptor-like: a saturating function of metabolites times ongoing activity (the combination
          code: Light et al. 2008; Pollak et al. 2014), non-adapting (Yagi et al. 2006); NEUTRAL at birth
  ache    metabo-nociceptor-like: metabolites above a high threshold, growing without saturating
  hot     thermal nociceptor-like: housing heat above a margin under the limit, plus its rate of rise

Innate (7.3): ache and hot are aversive (a negative reward level, not its change); a weak, local, fast brake of each
motor by its own fatigue and ache (spinal: Martin et al. 2006), switchable for ablation; the shutdown.
Learned (7.3-7.5): what fatigue means, and the vigor of each motor: an actor (one vigor unit per motor, a sigmoid of
its weighted inputs: the channels, the scene's interest, a slow average of what looking pays (the opportunity, "tonic
dopamine": Niv et al. 2007)) learning by node perturbation with slow noise (about 10 s: Olveczky et al. 2005), and a
critic (a linear value of the same inputs) learning by temporal difference with a horizon of about two minutes; the
critic's TD error is the third factor of both (dopamine as TD error: Schultz 1997; Frémaux et al. 2013). The reward is
what lands in the fovea (the drive that makes it look) plus the innate aversion of ache and hot; fatigue is not in it.

    body = NeckBody(seed=0)
    cmd = body.gate(head, cmd)                     # inside the head's act: vigor, brake, capacity, shutdown
    body.after(head, look)                          # after the move: the body changes, the channels fire, learning
"""
import numpy as np


def _sig(x):
    return 1.0 / (1.0 + np.exp(-x))


class NeckBody:
    CH = ("effort", "fatigue", "ache", "hot")

    def __init__(self, seed=0, dt=0.05, learn=True, brake=True, consequences=True, severed=False,
                 tau_M=40.0, k_M=0.15, tau_A=3.0, tau_c=4.0, tau_h=360.0, heat_k=float(__import__('os').environ.get('BODY_HEAT_K', 5.5)), limit_h=1.0, cool_s=60.0,
                 F=0.01, R=0.004, theta_f=0.2, theta_a=0.8, theta_h=0.75, valence=1.0,
                 sigma=0.15, noise_tau=10.0, elig_tau=3.0, horizon=120.0, rate_actor=0.05, rate_critic=0.02):
        self.rng = np.random.default_rng(seed)
        self.dt, self.learn, self.brake, self.consequences, self.severed = dt, learn, brake, consequences, severed
        self.tau_M, self.k_M, self.tau_A, self.tau_c, self.tau_h, self.heat_k = tau_M, k_M, tau_A, tau_c, tau_h, heat_k
        self.limit_h, self.cool_s, self.F, self.R = limit_h, cool_s, F, R
        self.theta_f, self.theta_a, self.theta_h, self.valence = theta_f, theta_a, theta_h, valence
        self.sigma, self.noise_tau, self.elig_tau = sigma, noise_tau, elig_tau
        self.gamma = 1.0 - dt / horizon
        self.rate_actor, self.rate_critic = rate_actor, rate_critic
        # the body, per motor
        self.A = np.zeros(2)
        self.A_slow = np.zeros(2)
        self.A_long = np.zeros(2)
        self.M = np.zeros(2)
        self.Tc = np.zeros(2)
        self.Th = np.zeros(2)
        self.Th_prev = np.zeros(2)
        self.MA, self.MF, self.MR = np.zeros(2), np.zeros(2), np.ones(2)
        self.off = np.zeros(2)  # seconds of shutdown left
        self.shutdowns = 0
        self.v_prev = np.zeros(2)
        self.chan = np.zeros((2, 4))
        self.infuse = np.zeros(2)  # (tests) fatigue-channel activity injected while the body is cool
        self.occlude = False      # (tests) metabolites do not clear
        # the learner: per motor, inputs = its own 4 channels + scene interest + opportunity + bias
        self.n_in = 7
        self.w = np.zeros((2, self.n_in))
        self.w[:, -1] = 3.0  # born near full vigor (the bias)
        self.v = np.zeros(2 * 4 + 3)  # critic over both motors' channels, interest, opportunity, bias
        self.xi = np.zeros(2)
        self.elig = np.zeros((2, self.n_in))
        self.g = np.ones(2)
        self.look_avg = 0.0
        self.interest = 0.0
        self.V_prev, self.phi_prev = None, None
        self.delta = 0.0

    # ------------------------------------------------------------------ the actor's inputs
    def _inputs(self, i):
        # (21:40) `central_cut`: the afferents reach the spinal brake but not the brain (the learner's inputs and
        # reward); `severed` cuts them everywhere
        c = np.zeros(4) if (self.severed or getattr(self, "central_cut", False)) else self.chan[i]
        return np.concatenate([c, [self.interest, self.look_avg, 1.0]])

    def _critic_inputs(self):
        c = np.zeros(8) if (self.severed or getattr(self, "central_cut", False)) else self.chan.ravel()
        return np.concatenate([c, [self.interest, self.look_avg, 1.0]])

    def gate(self, head, cmd):
        """The command as the body lets it out: each motor's vigor (learned), its own brake (innate, weak), what its
        capacity allows, and nothing while it is shut down."""
        cmd = np.asarray(cmd, np.float32).copy()
        for i in range(2):
            x = self._inputs(i)
            g = _sig(float(self.w[i] @ x))
            if self.learn:
                k = self.dt / self.noise_tau
                self.xi[i] = (1 - k) * self.xi[i] + np.sqrt(2 * k) * self.sigma * self.rng.normal()
            else:
                self.xi[i] = 0.0
            self.g[i] = float(np.clip(g + self.xi[i], 0.0, 1.0))
            if getattr(self, "yoke", None) is not None:
                # (control) the vigor another head had at this moment, whatever this head feels (yoked)
                self.g[i] = float(self.yoke[getattr(self, "t_step", 0) % len(self.yoke)][i])
            self.elig[i] = np.exp(-self.dt / self.elig_tau) * self.elig[i] + self.xi[i] * g * (1 - g) * x
            gain = self.g[i]
            if self.brake and not self.severed:
                gain /= 1.0 + 0.3 * (self.chan[i, 1] + self.chan[i, 2])  # spinal: its own fatigue and ache, weak
            if self.consequences:
                gain *= 1.0 - self.MF[i]  # what the fatigued motor units cannot give
                if self.off[i] > 0:
                    gain = 0.0
            cmd[i] *= gain
        return cmd

    def after(self, head, look):
        """After the move: the body follows the effort; the channels fire; the critic and the actor learn."""
        dt = self.dt
        v = np.asarray(head.v, np.float64)
        accel = np.abs(v - self.v_prev) / dt
        self.v_prev = v.copy()
        hold = np.array([0.0, 0.08 * np.cos(np.radians(head.pitch))])  # the tilt holds the head against gravity
        effort = np.abs(v) / 120.0 + accel / 2400.0 + hold
        effort = effort * getattr(self, "load", 1.0)  # (2026-12-06 08:08) a heavier head: every movement asks more of the motor
        effort = np.minimum(effort, 2.0)
        # activity, metabolites
        self.A += dt / self.tau_A * (effort - self.A)
        self.A_slow += dt / 1.5 * (self.A - self.A_slow)
        self.A_long += dt / 10.0 * (self.A - self.A_long)
        clear = 0.0 if self.occlude else self.M / self.tau_M
        self.M += dt * (self.k_M * self.A - clear)
        # heat: two nodes (core, housing)
        P = self.heat_k * effort ** 2
        self.Th_prev = self.Th.copy()
        self.Tc += dt / self.tau_c * (P - (self.Tc - self.Th))
        self.Th += dt / self.tau_h * ((self.Tc - self.Th) * 8.0 - self.Th)
        # capacity: three compartments (Xia & Frey Law 2008); the demand is the effort asked, as a share of the motor
        demand = np.minimum(effort / 1.2, 1.0)
        C = np.where(self.MA < demand, np.minimum(demand - self.MA, self.MR) * 2.0, (demand - self.MA) * 2.0)
        self.MA += dt * (C - self.F * self.MA)
        self.MF += dt * (self.F * self.MA - self.R * self.MF)
        self.MR = np.clip(1.0 - self.MA - self.MF, 0.0, 1.0)
        # shutdown
        for i in range(2):
            if self.off[i] > 0:
                self.off[i] -= dt
            elif self.consequences and self.Th[i] > self.limit_h:
                self.off[i] = self.cool_s
                self.shutdowns += 1
        # the channels
        dTh = (self.Th - self.Th_prev) / dt
        effort_ch = np.maximum(self.A - self.A_slow, 0.0) * 4.0
        fatigue = _sig(8.0 * (self.M * self.A_long + 0.15 * self.M - self.theta_f)) * (self.M > 0.05)
        fatigue = np.maximum(fatigue, self.infuse)
        ache = np.maximum(self.M - self.theta_a, 0.0) * 2.0
        hot = np.maximum(self.Th - self.theta_h, 0.0) * 4.0 + np.maximum(dTh, 0.0) * 30.0
        self.chan = np.stack([effort_ch, fatigue, ache, hot], 1)
        self.t_step = getattr(self, "t_step", 0) + 1
        if getattr(self, "replay", None) is not None:
            # (control) the channels replay another life's recording: the same statistics, no relation to this
            # head's actions (docs/RESEARCH_BODY_SIGNALS.md 7.6, contingency degraded)
            self.chan = self.replay[self.t_step % len(self.replay)].copy()
        # what looking pays, and the scene's interest (both seen by the head)
        self.look_avg += dt / 60.0 * (look - self.look_avg)
        # reward: looking, and the innate aversion of ache and hot (a level); fatigue not in it
        r = float(look) - (0.0 if (self.severed or getattr(self, "central_cut", False)) else self.valence * float(np.sum(self.chan[:, 2] + self.chan[:, 3])))
        self.last_r = r
        if not self.learn:
            return
        phi = self._critic_inputs()
        V = float(self.v @ phi)
        if self.V_prev is not None:
            self.delta = float(np.clip(r * dt + self.gamma * V - self.V_prev, -1.0, 1.0))
            # each step normalised by the inputs' size (a synapse's change scaled by its presynaptic activity's
            # power, as normalised LMS), so the critic does not run away with gamma near one
            self.v += self.rate_critic * self.delta * self.phi_prev / (1.0 + float(self.phi_prev @ self.phi_prev))
            self.w += self.rate_actor * self.delta * self.elig
            np.clip(self.w, -20.0, 20.0, out=self.w)
        self.V_prev, self.phi_prev = V, phi
