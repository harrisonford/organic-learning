"""Read-only R86 paired output audit. No simulator or lab modules required."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

MANIFEST = "069f63f0773bf319e7d03fffd45b33eed5eac155dd31c490f675de27945fd6d1"
GROUPS = ((4801, "plus_plus", 0), (4801, "plus_plus", 4901),
          (4803, "minus_minus", 4902), (4803, "minus_minus", 0),
          (4802, "mixed_minus", 0), (4802, "mixed_minus", 4903))
MODES = ("kept", "reset")


def checked(path, digest):
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != digest:
            raise ValueError(f"Digest mismatch for {path.name}")
    return path


class Snapshot:
    def __init__(self, root):
        self.root = root
        index = checked(root / "r86verify/manifest.json", MANIFEST)
        self.index = json.loads(index.read_text())

    def path(self, name):
        return checked(self.root / name, self.index[name])

    def arrays(self, name):
        with np.load(self.path(name), allow_pickle=False) as data:
            return dict(data)


def passes(delta, reference):
    return delta > 1e-8 and delta > 0.001 * reference


def contrast(kept, reset):
    x, y = (np.asarray(a, dtype=np.float64) for a in (kept, reset))
    if x.shape != y.shape or x.ndim != 2 or x.shape[1] != 6 or not len(x):
        raise ValueError("Expected paired time x 6 readouts")
    if not (np.isfinite(x).all() and np.isfinite(y).all()):
        raise ValueError("Non-finite readout")
    ref = float(np.sqrt(np.mean(x**2)))
    if ref == 0:
        raise ValueError("Undefined relative effect for a silent reference")
    delta = x - y
    rms = float(np.sqrt(np.mean(delta**2)))
    steps = np.flatnonzero(np.any(delta != 0, axis=1))
    return dict(reference=ref, delta=rms, percent=100*rms/ref,
                first=int(steps[0])+1 if steps.size else None, steps=len(steps),
                passed=passes(rms, ref))


def audit(data):
    for scene, signs, graph in GROUPS:
        for arm in "FPCG":
            key = f"{scene}_{signs}_{graph:04d}_{arm}"
            traces = [data.arrays(f"r86/{m}/{key}_trace.npz") for m in MODES]
            for trace in traces:
                if (trace["key"].item() != key or trace["lo"] != 19800
                        or trace["hi"] != 20200 or trace["activity"].shape != (400, 18)):
                    raise ValueError(f"Wrong trace for {key}")
            fields = traces[0] if arm in "FC" else ("reserve", "ledger", "probe", "central")
            for field in fields:
                if not np.array_equal(traces[0][field], traces[1][field]):
                    raise ValueError(f"Unexpected change in {key} {field}")
            yield dict(key=key, **contrast(*(t["activity"][:, 2:8] for t in traces)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", required=True, type=Path)
    rows = list(audit(Snapshot(parser.parse_args().data)))
    writer = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
