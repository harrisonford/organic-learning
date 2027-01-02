"""FlyWire v783 with fixed transmitter signs. Two substrates share one graph: rates (as in R86) and spikes."""
import ctypes as ct
import hashlib
import subprocess
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import sparse

HERE = Path(__file__).resolve().parent
HOME = Path.home()
DATA = HOME / "datasets/organic-learning/r87"
TABLE = HOME / "datasets/flywire/Supplemental_file1_neuron_annotations.tsv"
DT, SLOTS, REFR = 0.2, 9, 11          # 1.8 ms delay, 2.2 ms refractory
PLUS = ["acetylcholine", "dopamine", "serotonin", "octopamine"]


def engine(source="lif.cpp"):
    src = HERE / source
    lib = HERE / f"_lif_{hashlib.sha1(src.read_bytes()).hexdigest()[:10]}.so"
    if not lib.exists():
        subprocess.run(["g++", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", str(src), "-o", str(lib)], check=True)
    f = ct.CDLL(str(lib))
    f.born.restype = ct.c_void_p
    f.born.argtypes = [ct.c_int, ct.c_int, ct.c_uint64]
    f.gone.argtypes = f.rest.argtypes = [ct.c_void_p]
    f.live.restype = ct.c_int64
    f.live.argtypes = [ct.c_void_p] * 4 + [ct.c_int, ct.c_float, ct.c_int] + [ct.c_int, ct.c_void_p, ct.c_void_p] * 2 + [ct.c_void_p, ct.c_float]
    return f


class Fly:
    """Cells and who they are. No behaviour here."""
    def __init__(self):
        self.ids = np.load(DATA / "r01b/ids.npy")
        cols = ["root_id", "cell_type", "cell_class", "cell_sub_class", "super_class", "side", "top_nt",
                "pos_x", "pos_y", "pos_z", "hemibrain_type"]
        self.cells = pd.read_csv(TABLE, sep="\t", usecols=cols, low_memory=False).set_index("root_id").reindex(self.ids)
        self.type = self.cells.cell_type.fillna("").to_numpy(str)
        self.side = self.cells.side.fillna("").to_numpy(str)
        self.kind = self.cells.super_class.fillna("").to_numpy(str)
        self.tx = self.cells.top_nt.fillna("unknown").str.lower().to_numpy(str)
        self.n = len(self.ids)

    def pick(self, types, side=None):
        ok = np.isin(self.type, [types] if isinstance(types, str) else types)
        return np.flatnonzero(ok & (self.side == side) if side else ok)

    def sign(self, glut=-1):
        s = np.zeros(self.n, "f4")
        s[np.isin(self.tx, PLUS)] = 1
        s[self.tx == "gaba"] = -1
        s[self.tx == "glutamate"] = glut
        s[self.type == "R1-6"] = -1            # histamine
        return s

    def graph(self, rewired=0, glut=-1):
        """Outgoing CSR of signed contact counts. Rewired keeps in and out degrees (R38)."""
        m = sparse.load_npz(DATA / "r01b/counts.npz")
        s = self.sign(1)
        m.data *= np.repeat(s, np.diff(m.indptr))
        m.eliminate_zeros()                    # the 394 pairs R38 also left out
        m.data = np.abs(m.data) * np.repeat(self.sign(glut), np.diff(m.indptr))
        if rewired:
            m = sparse.csr_matrix((m.data, np.load(DATA / f"r38/{rewired}.npy"), m.indptr), shape=m.shape)
        return m


class Spikes:
    """One world. mV per contact as in Shiu et al. 2024."""
    lib = None

    def __init__(self, graph, seed=1, unit=0.275):
        Spikes.lib = Spikes.lib or engine()
        self.ptr, self.dst = graph.indptr.astype("i4"), graph.indices.astype("i4")
        self.w = (graph.data * unit).astype("f4")
        self.n = graph.shape[0]
        self.me = self.lib.born(self.n, SLOTS, seed)

    def twin(self, seed):
        """Another world on the same wiring, sharing memory."""
        new = object.__new__(Spikes)
        new.ptr, new.dst, new.w, new.n = self.ptr, self.dst, self.w, self.n
        new.me = self.lib.born(self.n, SLOTS, seed)
        return new

    def rest(self):
        self.lib.rest(self.me)

    def run(self, ms, cells=(), hz=(), biased=(), mv=(), count=None, own=0.):
        cells, hz = np.asarray(cells, "i4"), np.broadcast_to(np.asarray(hz, "f4"), len(cells)).astype("f4")
        biased, mv = np.asarray(biased, "i4"), np.broadcast_to(np.asarray(mv, "f4"), len(biased)).astype("f4")
        if count is None:
            count = np.zeros(self.n, "i4")
        self.lib.live(self.me, self.ptr.ctypes.data, self.dst.ctypes.data, self.w.ctypes.data, round(ms / DT), DT, REFR,
                      len(cells), cells.ctypes.data, hz.ctypes.data, len(biased), biased.ctypes.data, mv.ctypes.data,
                      count.ctypes.data, own)
        return count

    def __del__(self):
        if getattr(self, "me", None):
            self.lib.gone(self.me)
            self.me = None


class Rates:
    """The substrate of R01 to R89: each contact divided by all the contacts its source makes, 10 ms steps."""
    def __init__(self, graph):
        m = graph.copy()
        total = np.maximum(1, np.abs(m).sum(axis=1).A1)
        m.data = (m.data / np.repeat(total, np.diff(m.indptr))).astype("f4")
        self.w = m.T.tocsr()
        self.h = np.zeros(m.shape[0], "f4")

    def run(self, ms, cells=(), drive=1.0):
        out = np.zeros(len(self.h), "f8")
        steps = round(ms / 10)
        for _ in range(steps):
            x = self.w @ np.tanh(self.h)
            x[cells] += drive
            self.h = .5 * self.h + .5 * np.tanh(x)
            out += np.tanh(self.h)
        return out / steps
