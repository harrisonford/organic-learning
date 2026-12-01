"""A developing brain: areas that are sparse, grown by use, and stacked (2026-11-30; docs/SCALE.md sections 7 and 9;
LIVE.md decision 38).

Each area keeps the rule organic/grown.py's GrownLayer arrived at on the ear's bench (VISION.md 2026-11-28 17:10 to
20:33): units born by chance that become something by use; a set held by one inhibitory unit whose resting point is
solved exactly; a busy unit held back by how far its use stands above the area's average (homeostasis); links
overproduced at birth, pruned by relative strength when the unit takes part (down to its budget, a tenth at a time),
and turned over (new links tried, starting at nothing, learning at the unit's rate, which falls with its own use).

What is new here, and why:
- **The wiring is stored sparsely**: each unit holds the input lines it has links to, not a row over every line. An
  area's memory goes with the links that exist (about 9 bytes each), not with every pair that could; this is what
  lets an area be large (docs/SCALE.md section 1: 92% of today's synapses are dense all-to-all).
- **New links go to the lines that are active now** (activity-dependent synapse formation: spines grow and stay where
  pre- and postsynaptic activity meet), in proportion to their activity, not at chance places. On the ear's dense
  frames the two are the same; above the first area the input is a sparse code, and a link at a chance place is a link
  to a silent line.
- **Born with few links, overshooting, then pruned** (RESEARCH_SCALE.md 1.4 and 5.3: at birth about a third of the
  adult number of synapses, at the peak about half again the adult number, sensory areas first; Huttenlocher &
  Dabholkar 1997): a unit is born with BIRTH times its adult links, grows links by use while young, and its budget
  falls from PEAK times the adult number to the adult number as it settles (its rate falls with use), so the overshoot
  and the pruning follow each unit's own maturity.
- **Areas are stacked with a hierarchy of time constants** (intrinsic timescales grow up the cortical hierarchy:
  Murray et al. 2014; temporal receptive windows: Hasson et al. 2008, Lerner et al. 2011): each area reads its source's
  activity as a leaky trace at its own time constant, now and at one and two of its time constants before, so a unit
  can stand for a short sequence of what the area below stood for.
- **An area learns as fast as what it reads has settled** (stand-in for the order of maturation: sensory areas first,
  association areas later; myelination and critical periods cascade up the hierarchy: Flechsig; Werker & Hensch 2015):
  a unit's rate is multiplied by the source's maturity: the source's recent activity weighted by how far each active
  unit's own rate has fallen. The first area reads the cochlea, which is mature at birth.
- **Activity every 10 ms, its changes to the links once every CHUNK of moments (100 ms)**: what the moments of a
  chunk would each change is summed and applied together (synaptic change is induced and expressed over hundreds of
  milliseconds and longer, so this is within biology; it lets the GPU do a chunk's moments at once). If a unit's
  rates in one chunk add up to more than one, its links go to the rate-weighted mean of what it saw.
- **One code for the processor and the GPU** (numpy/scipy or cupy/cupyx, `xp`); nothing in the rule depends on which.

Not in it yet: units that die when never used, links of idle units that fade, sleep, feedback from higher areas,
other senses (sight, letters) and the links between them. Each is a step of docs/SCALE.md section 9.

    xp = backend(gpu=True)
    path = SoundPath(sizes=(4096, 4096, 4096, 4096), fan=128, xp=xp)
    for chunk in chunks:            # (10, 64): ten 64-band cochlea rows, 100 a second
        acts = path.step(chunk)     # each area's activity at each moment, (10, n) at unit length
"""
import numpy as np


def backend(gpu=False):
    if gpu:
        import cupy as cp
        return cp
    return np


def to_host(x):
    return x.get() if hasattr(x, "get") else np.asarray(x)


class _Portable:
    """Pickled with the name of its array library, not the module (the brain is saved and loaded on either)."""

    def __getstate__(self):
        d = dict(self.__dict__)
        d["xp"] = "cupy" if d.get("xp") is not np else "numpy"
        d.pop("xr", None)
        return d

    def __setstate__(self, d):
        d["xp"] = backend(d["xp"] == "cupy")
        self.__dict__.update(d)
        if isinstance(self, Area):
            self.xr = self.xp.random.RandomState(int(self.moments) % (2**31))


def _sparse(xp):
    if xp is np:
        import scipy.sparse as sp
    else:
        import cupyx.scipy.sparse as sp
    return sp


def _scatter_add(xp, a, index, value):
    if xp is np:
        np.add.at(a, index, value)
    else:
        import cupyx
        cupyx.scatter_add(a, index, value)


def _leak(k, C, xp):
    """The matrix that runs a leaky integrator over C moments: tr_c = d_c tr_0 + sum_j M_cj x_j."""
    c = np.arange(C)
    M = np.where(c[:, None] >= c[None, :], k * (1 - k) ** np.maximum(c[:, None] - c[None, :], 0), 0.0)
    return xp.asarray(M, xp.float32), xp.asarray((1 - k) ** (c + 1), xp.float32)


_KERNEL = []


def _drive_kernel():
    """Each unit's drive for C moments: one thread a unit, its links read slot by slot (GPU only)."""
    if not _KERNEL:
        import cupy as cp
        _KERNEL.append(cp.RawKernel(r'''
extern "C" __global__ void drive(const float* w, const int* idx, const float* XT, float* D, int n, int S, int C) {
  int i = blockDim.x * blockIdx.x + threadIdx.x;
  if (i >= n) return;
  float acc[16];
  for (int c = 0; c < C; c++) acc[c] = 0.f;
  for (int j = 0; j < S; j++) {
    float wk = w[(long long)j * n + i];
    if (wk == 0.f) continue;
    const float* x = XT + (long long)idx[(long long)j * n + i] * C;
    for (int c = 0; c < C; c++) acc[c] += wk * x[c];
  }
  for (int c = 0; c < C; c++) D[(long long)c * n + i] = acc[c];
}''', "drive"))
    return _KERNEL[0]


class Area(_Portable):
    adapt = 0.0  # brains saved before adaptation existed have none
    # (2026-12-01 12:40) the evidence floor of organic/grown.py, here too: a winner stays active only if its drive stands
    # `floor_k` spreads above its own usual level (kept from every input it gets); off unless set
    floor_k, floor_rate = None, 0.01
    def __init__(self, n, dim, fan=128, birth=0.35, peak=1.5, turn=0.25, gain=5000.0, homeo=0.3, use_half=5.0,
                 mature_k=0.01, adapt=0.0, adapt_tau=1.5, dt=0.01, seed=0, xp=np):
        self.xp, self.n, self.dim = xp, n, dim
        # (2026-11-30 13:06) adaptation: a unit that has been active lately is less excitable (spike-frequency adaptation,
        # stimulus-specific adaptation in auditory cortex: Ulanovsky et al. 2003), by ADAPT standard deviations of the
        # moment's drives times its recent share of activity (a leaky integral over ADAPT_TAU). What stays the same over
        # an utterance (the voice) is passed on less, what changes (the sounds) more. Off unless asked, until measured.
        self.adapt, self.adapt_k = adapt, min(1.0, 10 * dt / adapt_tau)  # applied once a chunk of ten moments
        self.recent = xp.zeros(n, xp.float32)
        self.fan, self.peak, self.turn, self.gain, self.homeo, self.use_half, self.mature_k = fan, peak, turn, gain, homeo, use_half, mature_k
        self.T = max(1, int(round(turn * fan)))  # links tried each time a unit takes part
        born_links = min(dim, max(1, int(round(birth * fan))))
        self.S = min(dim, int(round(peak * fan)) + self.T)  # room for its links at their peak and one turnover
        r = np.random.default_rng(seed)
        idx = (np.argsort(r.random((n, dim)), axis=1)[:, : self.S] if dim <= 4 * self.S else r.integers(0, dim, (n, self.S))).astype(np.int32)
        live = np.zeros((n, self.S), bool)
        live[:, :born_links] = True
        w = (r.random((n, self.S)) * live).astype(np.float32)
        w /= np.linalg.norm(w, axis=1, keepdims=True) + 1e-8
        # stored slot by slot (S, n): neighbouring units' k-th links sit side by side, as the GPU reads them
        self.idx, self.live, self.w = (xp.asarray(np.ascontiguousarray(a.T)) for a in (idx, live, w))
        self.use = xp.zeros(n, xp.float32)
        self.xr = xp.random.RandomState(seed)
        self.counts = xp.zeros(3, xp.int64)  # links formed, pruned, new links that outlived their pruning
        self.share, self.recent_mature, self.moments = [], 0.0, 0

    def drive(self, X):
        """Each unit's drive for each of the C inputs (rows of X): the sparse wiring times the inputs."""
        xp, n, S = self.xp, self.n, self.S
        C = len(X)
        if xp is np:
            W = _sparse(xp).csr_matrix((self.w.T.ravel(), self.idx.T.ravel(), np.arange(0, n * S + 1, S)), shape=(n, self.dim))
            return np.asarray((W @ X.T).T, np.float32)
        XT = xp.ascontiguousarray(X.T, dtype=xp.float32)
        D = xp.empty((C, n), xp.float32)
        for c0 in range(0, C, 16):  # the kernel holds up to 16 moments
            c1 = min(C, c0 + 16)
            _drive_kernel()(((n + 255) // 256,), (256,), (self.w, self.idx, xp.ascontiguousarray(XT[:, c0:c1]), D[c0:c1],
                                                         np.int32(n), np.int32(S), np.int32(c1 - c0)))
        return D

    def settle(self, D):
        """Each row's activity where the inhibitory unit comes to rest: I = gain * mean(max(D - I, 0))."""
        xp = self.xp
        C, n = D.shape
        g = self.gain / n
        K = min(n, 512)
        for full in (False, True):
            top = -xp.sort(xp.partition(-D, K - 1, axis=1)[:, :K], axis=1) if (K < n and not full) else -xp.sort(-D, axis=1)
            L = top.shape[1]
            I = g * xp.cumsum(top, axis=1) / (1 + g * xp.arange(1, L + 1, dtype=xp.float32))
            k = (top > I).sum(1)
            if L == n or int(k.max()) < L:
                break
        rest = xp.where(k > 0, I[xp.arange(C), xp.maximum(k - 1, 0)], 0.0)
        return xp.maximum(D - rest[:, None], 0)

    def step(self, X, learning=True, plastic=1.0):
        """C moments (rows of X, each at unit length): the activity at each, (C, n) at unit length; learns if asked."""
        xp = self.xp
        D = self.drive(X)
        if self.homeo:
            D = D - self.homeo * (self.use / (self.use.mean() + 1e-8) - 1)
        if self.adapt:
            D = D - self.adapt * D.std(axis=1, keepdims=True) * self.recent[None, :]
        if getattr(self, "keep_drive", False):  # (14:31) for exams only: the drive before the competition
            self.last_drive = D
        A = self.settle(D)
        if self.floor_k is not None:
            if getattr(self, "dmu", None) is None:
                self.dmu, self.dvar = D.mean(0), D.var(0) + 1e-6
            A = xp.where(D <= self.dmu[None, :] + self.floor_k * xp.sqrt(self.dvar)[None, :], 0, A)
            m = D.mean(0)
            self.dmu += self.floor_rate * (m - self.dmu)
            self.dvar += self.floor_rate * (((D - self.dmu[None, :]) ** 2).mean(0) - self.dvar)
        if self.adapt:
            G = A / (A.max(axis=1, keepdims=True) + 1e-8)
            self.recent += self.adapt_k * (G.mean(0) - self.recent)
        cc, ii = xp.nonzero(A > 0)
        self.moments += len(X)
        self.share.append(float(cc.size) / A.size)
        if len(self.share) > 5000:
            self.share = self.share[-2000:]
        An = A / (xp.linalg.norm(A, axis=1, keepdims=True) + 1e-8)
        if cc.size:  # how much of the activity is carried by units that have settled: each by how far its rate has fallen
            q = self.use[ii] / self.use_half
            mat = float((An[cc, ii] * q / (1 + q)).sum() / (An[cc, ii].sum() + 1e-8))
            self.recent_mature += self.mature_k * (mat - self.recent_mature)
        if learning and plastic > 0 and cc.size:
            self.learn(X, A, cc, ii, plastic)
        return An

    def learn(self, X, A, cc, ii, plastic):
        xp = self.xp
        g = A[cc, ii] / A.max(axis=1)[cc]  # each moment's activity relative to that moment's most active unit
        u, inv = xp.unique(ii, return_inverse=True)
        inv = inv.ravel()
        U = int(u.size)
        rate = plastic * g / (1 + self.use[ii] / self.use_half)
        G = xp.zeros(U, xp.float32)
        _scatter_add(xp, G, inv, g.astype(xp.float32))
        self.use[u] += G
        idx, live, w = self.idx[:, u].T.copy(), self.live[:, u].T.copy(), self.w[:, u].T.copy()
        fresh = xp.zeros_like(live)
        added = xp.zeros(U, xp.int32)
        if self.T:
            # new links at the lines active at the moment the unit was most active, drawn in proportion to activity
            best = xp.zeros(U, xp.float32)
            if xp is np:
                np.maximum.at(best, inv, g)
            else:
                import cupyx
                cupyx.scatter_max(best, inv, g.astype(xp.float32))
            first = xp.zeros(U, xp.int64)
            hit = xp.nonzero(g >= best[inv] - 1e-7)[0]
            first[inv[hit]] = cc[hit]  # one moment per unit (any of its best)
            C, dim = X.shape
            Xp = xp.maximum(X, 0).ravel()
            CS = xp.cumsum(Xp)
            base = xp.concatenate([xp.zeros(1, CS.dtype), CS])[first * dim]
            tot = CS[(first + 1) * dim - 1] - base
            draw = base[:, None] + self.xr.random_sample((U, self.T)).astype(CS.dtype) * tot[:, None]
            cand = (xp.minimum(xp.searchsorted(CS, draw), Xp.size - 1) % dim).astype(xp.int32)
            cand = xp.sort(cand, axis=1)
            rep = xp.concatenate([xp.zeros((U, 1), bool), cand[:, 1:] == cand[:, :-1]], axis=1)  # drawn twice
            linked = (cand[:, :, None] == xp.where(live, idx, -1)[:, None, :]).any(2)  # a link it already has
            ok = ~rep & ~linked & (tot[:, None] > 0)
            free = ~live
            ar_S, ar_T = xp.arange(self.S), xp.arange(self.T)
            free_pos = xp.argsort(xp.where(free, ar_S, self.S + ar_S), axis=1)[:, : self.T]  # free slots first, in order
            cand = xp.take_along_axis(cand, xp.argsort(xp.where(ok, ar_T, self.T + ar_T), axis=1), axis=1)
            added = xp.minimum(ok.sum(1), free.sum(1)).astype(xp.int32)
            rr, jj = xp.nonzero(ar_T[None, :] < added[:, None])
            slot = free_pos[rr, jj]
            idx[rr, slot], live[rr, slot], fresh[rr, slot], w[rr, slot] = cand[rr, jj], True, True, 0.0
            self.counts[0] += added.sum()
        # each activation moves the unit's links towards what it saw of the input (over its own links, at unit length)
        V = X[cc[:, None], idx[inv]] * live[inv]
        V /= xp.linalg.norm(V, axis=1, keepdims=True) + 1e-8
        dW = xp.zeros_like(w)
        _scatter_add(xp, dW, inv, (rate[:, None] * (V - w[inv])).astype(xp.float32))
        R = xp.zeros(U, xp.float32)
        _scatter_add(xp, R, inv, rate.astype(xp.float32))
        w = (w + dW / xp.maximum(R, 1.0)[:, None]) * live
        # the weakest links go: as many as were added, and a tenth besides while over budget. The budget follows the
        # unit's maturity: half again the adult number while young (the infant peak), the adult number when settled
        q = self.use[u] / self.use_half
        budget = xp.rint(self.fan * (self.peak - (self.peak - 1) * q / (1 + q))).astype(xp.int32)
        nl = live.sum(1).astype(xp.int32)
        drop = xp.maximum(xp.minimum(nl - budget, added + xp.where(nl - added > budget, nl // 10, 0)), 0)
        rank = xp.argsort(xp.argsort(xp.where(live, xp.abs(w), xp.inf), axis=1), axis=1)
        gone = rank < drop[:, None]
        self.counts[1] += gone.sum()
        self.counts[2] += (fresh & ~gone).sum()
        live &= ~gone
        w = w * live
        w /= xp.linalg.norm(w, axis=1, keepdims=True) + 1e-8
        self.idx[:, u], self.live[:, u], self.w[:, u] = idx.T, live.T, w.T

    def synapses(self):
        return int(self.live.sum())

    def state(self):
        """Observations, not targets."""
        xp = self.xp
        u = to_host(xp.sort(self.use)[::-1])
        L = to_host(self.live.sum(0))
        f, p, k = (int(v) for v in to_host(self.counts))
        return {"units": self.n, "links": int(L.sum()), "links a unit (median)": int(np.median(L)),
                "share active": float(np.median(self.share[-2000:])) if self.share else 0.0,
                "units carrying half of all activity": int(np.searchsorted(np.cumsum(u) / max(u.sum(), 1e-8), 0.5)) + 1,
                "never active": int((u == 0).sum()), "settled share of activity": round(self.recent_mature, 3),
                "links formed": f, "links pruned": p, "new links that outlived their pruning": k}


class Trace(_Portable):
    """A source's activity as a leaky trace at an area's time constant, given now and LAGS time constants back."""

    def __init__(self, dim, tau, dt, lags, C, xp):
        self.xp, self.C = xp, C
        self.lags = [int(round(l * tau / dt)) for l in lags]
        self.M, self.d = _leak(min(1.0, dt / tau), C, xp)
        self.now = xp.zeros(dim, xp.float32)
        self.ring = xp.zeros((max(self.lags) + C, dim), xp.float32)
        self.t = 0

    def __call__(self, A):
        xp = self.xp
        TR = self.d[:, None] * self.now[None, :] + self.M @ A
        self.now = TR[-1]
        R = len(self.ring)
        pos = (self.t + xp.arange(self.C)) % R
        self.ring[pos] = TR
        parts = [self.ring[(self.t + xp.arange(self.C) - l) % R] for l in self.lags]
        self.t += self.C
        V = xp.concatenate(parts, axis=1)
        return V / (xp.linalg.norm(V, axis=1, keepdims=True) + 1e-8)


class SoundPath(_Portable):
    """The cochlea's frames up a stack of areas, each reading the one below at its own time constant.

    The front: each band less its own running mean (slow, MEAN_TAU), then each moment at unit length (dividing by the
    moment's level: the best front of the ear's lab, LEDGER L676 and L681). Each band gives two lines, above and below
    its mean (on and off; rates are not negative). The first area reads the front now and 20, 40 and 80 ms before
    (spectro-temporal fields of primary auditory cortex span about 100 ms)."""

    def __init__(self, sizes=(4096, 4096, 4096, 4096), fan=128, taus=(0.02, 0.06, 0.2, 0.6), lags=(0, 1, 2), seed=0,
                 dt=0.01, C=10, bands=64, mean_tau=2.0, gate=True, xp=np, **kw):
        self.xp, self.dt, self.C, self.gate = xp, dt, C, gate
        self.mean = xp.zeros(bands, xp.float32)
        self.Mm, self.dm = _leak(dt / mean_tau, C, xp)
        self.front = Trace(2 * bands, dt, dt, (0, 2, 4, 8), C, xp)  # at one step the trace is the frame itself
        self.areas, self.traces = [], []
        dim = 4 * 2 * bands
        for i, n in enumerate(sizes):
            self.areas.append(Area(n, dim, fan=min(fan, dim), seed=seed * 100 + i, xp=xp, **kw))
            if i + 1 < len(sizes):
                self.traces.append(Trace(n, taus[i + 1], dt, lags, C, xp))
                dim = n * len(lags)

    def step(self, frames, learning=True):
        xp = self.xp
        F = xp.asarray(frames, xp.float32)
        means = self.dm[:, None] * self.mean[None, :] + self.Mm @ F
        self.mean = means[-1]
        X = F - means
        X /= xp.linalg.norm(X, axis=1, keepdims=True) + 1e-8
        S = self.front(xp.concatenate([xp.maximum(X, 0), xp.maximum(-X, 0)], axis=1))
        self.last_front = S
        plastic, out = 1.0, []
        for i, area in enumerate(self.areas):
            A = area.step(S, learning=learning, plastic=plastic)
            out.append(A)
            if i + 1 < len(self.areas):
                S = self.traces[i](A)
                plastic = area.recent_mature if self.gate else 1.0
        return out

    def synapses(self):
        return sum(a.synapses() for a in self.areas)


class Joined(_Portable):
    """The sound path and an area that joins it with what is in view (docs/SCALE.md section 9, step 5).

    The joining area reads, sparsely, the top sound area's trace (now and one time constant back, SOUND_TAU) and the
    picture in view (a code of SIGHT_DIM, given as on and off lines), each part at unit length. It learns by the same
    rule as every area. What a heard word brings to mind of sight is read off its own links: each active unit's links to
    the sight lines, weighted by its activity (`expected_sight`). Until the eye develops in the same life, the sight
    code is the frozen eye's (out/cache/eye_codes_s0.f16): written beside every result."""

    def __init__(self, sizes=(4096, 4096, 4096, 4096), join=16384, fan=128, sight_dim=4096, sound_tau=0.6, seed=0,
                 C=10, xp=np, **kw):
        self.xp, self.C, self.sight_dim = xp, C, sight_dim
        self.sound = SoundPath(sizes=sizes, fan=fan, seed=seed, C=C, xp=xp, **kw)
        top = sizes[-1]
        self.top_trace = Trace(top, sound_tau, self.sound.dt, (0, 1), C, xp)
        self.off = 2 * top  # sight lines start here
        self.join = Area(join, self.off + 2 * sight_dim, fan=fan, seed=seed * 100 + 50, xp=xp)
        self.no_sight = xp.zeros(2 * sight_dim, xp.float32)

    def step(self, frames, sight=None, learning=True):
        xp = self.xp
        out = self.sound.step(frames, learning=learning)
        Ts = self.top_trace(out[-1])
        if sight is None:
            V = self.no_sight
        else:
            v = xp.asarray(sight, xp.float32)
            V = xp.concatenate([xp.maximum(v, 0), xp.maximum(-v, 0)])
            V = V / (xp.linalg.norm(V) + 1e-8)
        X = xp.concatenate([Ts, xp.broadcast_to(V, (len(Ts), len(V)))], axis=1)
        plastic = self.sound.areas[-1].recent_mature if self.sound.gate else 1.0
        J = self.join.step(X, learning=learning, plastic=plastic)
        return out + [J]

    def expected_sight(self, a):
        """What the joining area's activity `a` (n,) brings to mind of sight, through its units' own links."""
        xp, ar = self.xp, self.join
        u = xp.nonzero(a > 0)[0]
        E = xp.zeros(2 * self.sight_dim, xp.float32)
        if not u.size:
            return E
        lines, w, live = ar.idx[:, u], ar.w[:, u], ar.live[:, u]
        on = live & (lines >= self.off)
        val = (w * a[u][None, :])[on]
        _scatter_add(xp, E, (lines[on] - self.off).astype(xp.int64), val.astype(xp.float32))
        return E

    def synapses(self):
        return self.sound.synapses() + self.join.synapses()


def moment_state(brain):
    """Everything that carries over from one moment to the next but is not learned (traces, rings, adaptation):
    taken, to be put back, so that every word of an exam is heard after the same quiet."""
    sp = brain.sound if isinstance(brain, Joined) else brain
    trs = [sp.front] + sp.traces + ([brain.top_trace] if isinstance(brain, Joined) else [])
    areas = sp.areas + ([brain.join] if isinstance(brain, Joined) else [])
    return ([(t.now.copy(), t.ring.copy(), t.t) for t in trs], [a.recent.copy() if a.adapt else None for a in areas], sp.mean.copy())


def put_moment_state(brain, st):
    sp = brain.sound if isinstance(brain, Joined) else brain
    trs = [sp.front] + sp.traces + ([brain.top_trace] if isinstance(brain, Joined) else [])
    areas = sp.areas + ([brain.join] if isinstance(brain, Joined) else [])
    for t, (now, ring, tt) in zip(trs, st[0]):
        t.now[:], t.ring[:], t.t = now, ring, tt
    for a, r in zip(areas, st[1]):
        if r is not None:
            a.recent[:] = r
    sp.mean[:] = st[2]


class StretchPath(_Portable):
    """Frames, then syllable-like stretches, then runs of them (2026-11-30 13:34; docs/SCALE.md section 9).

    The stacked trace-reading areas of SoundPath built no units for syllables or words (the in-context exam of 13:31: the
    higher areas near chance). Cortex's theta rhythm follows the loudness of syllables and its phase is reset at their
    edges (Giraud & Poeppel 2012; Peelle & Davis 2012; a spiking model: Hyafil et al. 2015), and the old ear cut the sound
    at the troughs of its loudness and grew units for one, two and three stretches (organic/hear_stream.py, the same
    constants: loudness smoothed over SMOOTH frames, a trough the lowest within HALF frames either side, a stretch of at
    least MIN_LEN frames and not mostly quiet). Here:
    - area 1 reads the front every moment (as in SoundPath);
    - a stretch, when it closes, is given to area 2 as area 1's activity over its first half and over its second half;
    - area 3 reads area 2's activity for the last two stretches, area 4 for the last three (a pause breaks the run);
    - each learns by the rule of every area, as fast as the area it reads has settled.
    `step` gives area 1's activity for the chunk's moments and the stretches closed in it: (middle moment, area 2's,
    area 3's or None, area 4's or None)."""

    def __init__(self, sizes=(4096, 4096, 4096, 4096), fan=128, seed=0, dt=0.01, C=10, smooth=5, half=5, min_len=5,
                 top_tau=2.0, gate=True, gain_up=None, xp=np, **kw):
        self.xp, self.C, self.smooth, self.half, self.min_len = xp, C, smooth, half, min_len
        self.frames = SoundPath(sizes=sizes[:1], fan=fan, seed=seed, C=C, gate=gate, xp=xp, **kw)
        n1, n2 = sizes[0], sizes[1]
        # (14:45) GAIN_UP: the inhibition of the stretches' areas. At the bench's 5,000 about three units in a thousand
        # answer a stretch; two voices saying one word then bring different winners that share nothing (area 2's drive
        # told words apart at 0.31, its answering units at 0.46). Cortex answers a sound with a few percent of its
        # neurons (Hromádka et al. 2008; Barth & Poulet 2012): 150 gives about 3% here (measured 14:43).
        up = dict(kw, gain=gain_up) if gain_up else kw
        self.areas = [self.frames.areas[0],
                      Area(n2, 2 * n1, fan=fan, seed=seed * 100 + 1, xp=xp, **up),
                      Area(sizes[2], 2 * n2, fan=fan, seed=seed * 100 + 2, xp=xp, **up),
                      Area(sizes[3], 3 * n2, fan=fan, seed=seed * 100 + 3, xp=xp, **up)]
        self.front, self.traces, self.gate = self.frames.front, self.frames.traces, self.frames.gate
        self.top_k = dt / top_tau
        self.reset()

    def reset(self):
        """A new stream (the exam's words): nothing heard yet."""
        self.t0 = 0  # the global moment of the buffer's first row
        self.A1, self.loud, self.env, self.quiet = [], [], [], []
        self.cuts, self.done, self.chain, self.top, self.t = [0], 0, [], 0.0, 0

    @property
    def last_front(self):
        return self.frames.last_front

    @property
    def mean(self):
        return self.frames.mean

    @mean.setter
    def mean(self, v):
        self.frames.mean = v

    def _env_at(self, e):
        h = self.smooth // 2
        seg = self.loud[max(0, e - h): e + h + 1]
        return sum(seg) / self.smooth

    def step(self, frames, learning=True):
        xp = self.xp
        F = np.asarray(frames, np.float32)
        out1 = self.frames.step(F, learning=learning)[0]
        self.A1.append(out1)
        self.loud.extend(float(x) for x in F.sum(1))
        closed = []
        n = len(self.loud)
        h = self.smooth // 2
        while len(self.env) < n - h:  # the smoothed loudness is known up to h moments back
            e = len(self.env)
            v = self._env_at(e)
            self.top = max(v, self.top * (1 - self.top_k))
            self.env.append(v)
            self.quiet.append(v < 0.1 * self.top)
            if e >= 1 and self.quiet[e] != self.quiet[e - 1]:
                self.cuts.append(e)
            t = e - self.half
            if t >= 1 and self.env[t] == min(self.env[max(0, t - self.half): t + self.half + 1]):
                self.cuts.append(t)
            if t >= 0:
                closed += self._close(t, learning)
        self.t += len(F)
        if self.done > 4000:  # let go of what is long closed
            d = self.done - 200
            A = xp.concatenate(self.A1)
            self.A1 = [A[d:]]
            self.loud, self.env, self.quiet = self.loud[d:], self.env[d:], self.quiet[d:]
            self.cuts = [c - d for c in self.cuts if c >= d]
            self.done -= d
            self.t0 += d
        return out1, closed

    def _close(self, upto, learning):
        xp, out = self.xp, []
        cuts = sorted(set(c for c in self.cuts if c >= self.done))
        if not cuts or cuts[0] != self.done:
            cuts = [self.done] + cuts
        i = 0
        A = None
        while i + 1 < len(cuts) and cuts[i + 1] <= upto:
            a, b = cuts[i], cuts[i + 1]
            if b - a < self.min_len or float(np.mean(self.quiet[a:b])) > 0.5:
                self.chain = []
            else:
                if A is None:
                    A = xp.concatenate(self.A1)
                m = (a + b) // 2
                x = xp.concatenate([A[a:m].mean(0), A[m:b].mean(0)])
                x = (x / (xp.linalg.norm(x) + 1e-8))[None]
                a2 = self.areas[1].step(x, learning=learning, plastic=self.areas[0].recent_mature if self.gate else 1.0)[0]
                self.chain = (self.chain + [a2])[-3:]
                p2 = self.areas[1].recent_mature if self.gate else 1.0
                a3 = a4 = None
                if len(self.chain) >= 2:
                    v = xp.concatenate(self.chain[-2:])
                    a3 = self.areas[2].step((v / (xp.linalg.norm(v) + 1e-8))[None], learning=learning, plastic=p2)[0]
                if len(self.chain) >= 3:
                    v = xp.concatenate(self.chain)
                    a4 = self.areas[3].step((v / (xp.linalg.norm(v) + 1e-8))[None], learning=learning, plastic=p2)[0]
                if getattr(self.areas[1], "keep_drive", False):  # exams only: the drives before the competition
                    out.append((self.t0 + m, a2, a3, a4, x[0], (self.areas[1].last_drive[0], self.areas[2].last_drive[0] if a3 is not None else None,
                                                                self.areas[3].last_drive[0] if a4 is not None else None)))
                else:
                    out.append((self.t0 + m, a2, a3, a4, x[0]))
            self.done = b
            i += 1
        self.cuts = [c for c in self.cuts if c >= self.done]
        return out

    def synapses(self):
        return sum(a.synapses() for a in self.areas)



class JoinedStretch(_Portable):
    """The stretch path and an area that joins it with what is in view (2026-11-30 14:46; docs/SCALE.md section 9).

    The first joining area (Joined) read the top trace area, which turned out to carry no word (chance in its drive and
    its activity), so it had nothing to bind. This one reads, at each stretch, what the stretch areas are given: area 1's
    activity over the halves of the last two stretches (a pause leaves one), with the picture in view as on and off
    lines, each part at unit length (docs/RESEARCH_WORD_UNITS.md: grounding in what is seen is what brings word units in
    speech models). Same rule as every area; GAIN_UP as the stretch areas'. `expected_sight` as Joined's."""

    def __init__(self, sizes=(4096, 4096, 4096, 4096), join=16384, fan=128, sight_dim=4096, gain_up=None, seed=0, C=10,
                 xp=np, **kw):
        self.xp, self.C, self.sight_dim = xp, C, sight_dim
        self.sound = StretchPath(sizes=sizes, fan=fan, seed=seed, C=C, gain_up=gain_up, xp=xp, **kw)
        self.off = 4 * sizes[0]  # two stretches of two halves of area 1
        up = {k: v for k, v in kw.items() if k not in ("gate",)}
        if gain_up:
            up["gain"] = gain_up
        self.join = Area(join, self.off + 2 * sight_dim, fan=fan, seed=seed * 100 + 50, xp=xp, **up)
        self.run = []

    def step(self, frames, sight=None, learning=True):
        xp = self.xp
        out1, closed = self.sound.step(frames, learning=learning)
        if sight is None:
            V = xp.zeros(2 * self.sight_dim, xp.float32)
        else:
            v = xp.asarray(sight, xp.float32)
            V = xp.concatenate([xp.maximum(v, 0), xp.maximum(-v, 0)])
            V = V / (xp.linalg.norm(V) + 1e-8)
        joined = []
        for ev in closed:
            x = ev[4]
            self.run = ([] if len(self.sound.chain) <= 1 else self.run[-1:]) + [x]
            R = xp.concatenate(([xp.zeros_like(x)] if len(self.run) < 2 else []) + self.run)
            R = R / (xp.linalg.norm(R) + 1e-8)
            J = self.join.step(xp.concatenate([R, V])[None], learning=learning,
                               plastic=self.sound.areas[0].recent_mature if self.sound.gate else 1.0)[0]
            joined.append((ev[0], J))
        return out1, closed, joined

    def expected_sight(self, a):
        return Joined.expected_sight(self, a)

    def synapses(self):
        return self.sound.synapses() + self.join.synapses()


class SightLinks(_Portable):
    """Each unit of a sound area learns the mean of what is in view while it is active: an outstar (Grossberg), grown
    by co-occurrence (2026-11-30 18:39; docs/SCALE.md 18:33: from words heard alone with their things it binds, looking
    while listening 0.57, where the joining area bound nothing). What a heard sound brings to mind of sight is the
    active units' mean sights weighted by their activity, less the mean of all sight (`expected`). Each unit's mean is a
    running average (its rate falls with its use, as every area's). Stored densely here (units x sight lines: 134 MB at
    4,096 units); a sparse form (each unit keeping its strongest sight lines) is the next step for larger areas."""

    def __init__(self, n, dim=8192, xp=np):
        self.xp, self.n, self.dim = xp, n, dim
        self.S = xp.zeros((n, dim), xp.float32)
        self.c = xp.zeros(n, xp.float32)
        self.mean = xp.zeros(dim, xp.float32)
        self.seen = 0.0

    def learn(self, a, v, plastic=1.0):
        """(20:56) `plastic`: as every area learns as fast as what it reads has settled, the sight bound to a sound
        unit is weighted by how settled the sound area is (its recent maturity): what a unit stood for while it was
        still changing counts less. Without it (the named life, 20:56) the binding came and went (+0.04 at three
        hours, 0.00 at four) while the sound codes moved under the averages."""
        xp = self.xp
        i = xp.nonzero(a > 0)[0]
        if i.size and plastic > 0:
            self.S[i] += plastic * a[i][:, None] * v[None, :]
            self.c[i] += plastic * a[i]
        self.seen += 1.0
        self.mean += (v - self.mean) / self.seen

    def expected(self, a):
        xp = self.xp
        i = xp.nonzero(a > 0)[0]
        if not i.size:
            return xp.zeros(self.dim, xp.float32)
        M = self.S[i] / (self.c[i][:, None] + 1e-6)
        return a[i] @ M - a[i].sum() * self.mean



class RecurrentArea(_Portable):
    """An area that also reads itself (2026-12-01 12:40; docs/RESEARCH_INNER_THOUGHT.md candidate 1; LIVE.md, Kris: "we may
    be missing depth").

    Its units read, besides what comes in, the area's own activity as a slow trace (`rec_tau`, 0.1 s: the slow, NMDA-like
    recurrence that lets a pattern hold itself after its input stops: Wang 2001; Compte et al. 2000), through the same
    sparse links grown by use as every input: so links form between units active together, and a pattern heard often comes
    to hold itself and to settle out of noise (an attractor: Hopfield 1982; Amit & Brunel 1997), while a new one fades.
    What comes in is given with its presence (0 to 1, how far it stands above its background), not at unit length, so a
    pause leaves only what the area holds; the evidence floor (`floor_k`) keeps anything else from answering. `step`
    takes the C moments of the input, (C, dim), and their presence, (C,)."""

    def __init__(self, n, dim, fan=128, rec_tau=0.1, rec_gain=1.0, floor_k=2.5, dt=0.01, seed=0, xp=np, **kw):
        self.xp, self.n, self.dim, self.rec_gain = xp, n, dim, rec_gain
        self.area = Area(n, dim + n, fan=fan, seed=seed, xp=xp, **kw)
        self.area.floor_k = floor_k
        self.k = min(1.0, dt / rec_tau)
        self.rtrace = xp.zeros(n, xp.float32)
        self.a = xp.zeros(n, xp.float32)

    def step(self, X, presence, learning=True, plastic=1.0):
        xp = self.xp
        C = len(X)
        P = xp.asarray(presence, xp.float32)[:, None]
        out = xp.zeros((C, self.n), xp.float32)
        for c in range(C):  # moment by moment: what the area holds now is read at the next moment
            r = self.rtrace * self.rec_gain
            x = xp.concatenate([X[c] * P[c], r])[None]
            A = self.area.step(x, learning=learning, plastic=plastic)
            out[c] = A[0]
            self.rtrace += self.k * (A[0] - self.rtrace)
        self.a = out[-1]
        return out

    def synapses(self):
        return self.area.synapses()
