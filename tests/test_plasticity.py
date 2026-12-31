"""Small numerical contracts. These fixtures do not represent a fly."""
import csv
from pathlib import Path

import numpy as np
import pytest
from scipy import sparse

from experiments.plasticity.audit import GROUPS, audit, checked, contrast, passes
from experiments.plasticity.replay import replay


def test_strict_margins():
    assert not passes(1e-8, 1e-7)
    assert not passes(0.001, 1.0)
    assert passes(np.nextafter(0.001, 1.0), 1.0)


def test_preserve_small_delta_and_one_based_step():
    x = np.ones((4, 6), dtype="f4")
    y = x.copy()
    y[2, 3] = 1e-9
    row = contrast(x, y)
    assert row["first"] == 3 and row["steps"] == 1
    assert row["delta"] == np.sqrt((1 - float(y[2, 3]))**2 / 24)


@pytest.mark.parametrize("bad", [np.zeros((1, 6)), np.ones((2, 5)), np.full((1, 6), np.nan)])
def test_reject_invalid_readouts(bad):
    with pytest.raises(ValueError):
        contrast(bad, bad)


def test_check_digest_before_loading(tmp_path):
    marker = tmp_path / "manifest"
    marker.write_text("changed")
    with pytest.raises(ValueError, match="Digest"):
        checked(marker, "0" * 64)


def test_noop_control():
    class BrokenPair:
        def arrays(self, name):
            return dict(key=np.array("4801_plus_plus_0000_F"), lo=19800, hi=20200,
                        activity=np.ones((400, 18)) + int("/reset/" in name))

    with pytest.raises(ValueError, match="activity"):
        next(audit(BrokenPair()))


def test_archived_summary():
    path = Path(__file__).resolve().parents[1] / "docs/loops/plasticidad/r86.csv"
    with path.open() as src:
        rows = list(csv.DictReader(src))
    assert [r["key"] for r in rows] == [
        f"{scene}_{signs}_{seed:04d}_{arm}" for scene, signs, seed in GROUPS for arm in "FPCG"]
    for r in rows:
        assert passes(float(r["delta"]), float(r["reference"])) == (r["passed"] == "True")
        assert (int(r["steps"]) == 0) == (r["key"][-1] in "FC")
    assert {r["key"] for r in rows if r["passed"] == "True"} == {
        "4802_mixed_minus_0000_G", "4803_minus_minus_0000_G"}


@pytest.mark.parametrize("restricted", [True, False])
def test_synthetic_replay_isolates_parameter_and_preserves_state(restricted):
    # Use the real cardinalities required by the two masks, with artificial edges.
    n = 270
    w = np.zeros((n, n), dtype="f4")
    w[67:114, :67].flat[:2595] = -0.01
    w[114, 115:250] = 0.01
    w[250, 67] = 1
    mat = sparse.csr_matrix(w)
    io = dict(sites=np.arange(114), dm=np.arange(115, 250), pn=np.array([114, 115]),
              eyes=np.array([252]), odor=np.array([253]), ears=np.arange(99),
              read=np.arange(250, 256), cells=np.arange(260, 270))
    frames = dict(retina=np.zeros((1, 1)), levels=np.zeros((3, 2)))
    state = dict(h=np.full(n, 0.2, dtype="f4"), reserve=np.array(0.05),
                 eh=np.full(47, 0.2), acc=np.ones(2595), gain=np.full(n, 1.2))
    before = {k: v.copy() for k, v in state.items()}

    def run(reset):
        return np.stack(list(replay(mat, np.arange(n) >= 67, io, state, frames,
                                    restricted, reset, 3)))

    kept, reset = run(False), run(True)
    assert kept.shape == (3, 18)
    assert contrast(kept[:, 2:8], reset[:, 2:8])["first"] == (2 if restricted else 1)
    for k, v in state.items():
        np.testing.assert_array_equal(v, before[k])
    np.testing.assert_array_equal(mat.toarray(), w)
    state["acc"].fill(0)
    state["gain"].fill(1)
    np.testing.assert_array_equal(run(False), run(True))
