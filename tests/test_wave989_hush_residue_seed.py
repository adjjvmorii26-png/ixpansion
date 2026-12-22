"""Small contract test for wave989 hush_residue_seed."""
import json
from pathlib import Path

import pytest

# Assume importable from api
try:
    from api.wave989_hush_residue_seed import handler, coherence_vitals, resonates_with
except ImportError:
    pytest.skip("module not on path", allow_module_level=True)


def test_status_silent():
    out = handler({"action": "status"})
    assert out["surface"] == "silence"
    assert out["audio"] is False
    assert out["wave"] == 989
    assert out["ok"] is True


def test_seed_and_germinate():
    s = handler({"action": "seed", "residue": "council-hush"})
    assert s["status"] == "seeded"
    assert len(s["seed"]) == 16
    assert s["surface"] == "silence"

    g = handler({"action": "germinate"})
    assert g["status"] == "germinated"
    assert g["germinated"] >= 1
    assert g["seed"] == s["seed"]


def test_vitals_and_resonance():
    v = coherence_vitals()
    assert v["wave"] == 989
    assert v["surface"] == "silence"
    r = resonates_with()
    assert "wave980_hush_tide" in r
    assert isinstance(r, list)
