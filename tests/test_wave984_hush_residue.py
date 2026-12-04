"""Wave 984 — hush_residue organ tests. Lab-scoped."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "api"))

import wave984_hush_residue as w984


def test_coherence_vitals():
    v = w984.coherence_vitals()
    assert v["wave"] == 984
    assert v["name"] == "hush_residue"
    assert "silence is the product surface" in v["doctrine"]


def test_observe_compresses_gaps():
    r = w984.handler({"action": "observe", "pulses": [1.0, 1.5, 2.2, 3.0]})
    assert r["status"] == "compressed"
    assert r["gaps"] == 3
    assert len(r["residues"]) == 3
    assert len(r["latest_residue"]) == 8
    assert r["product_surface"] == "residue"


def test_observe_awaiting():
    r = w984.handler({"action": "observe", "pulses": [1.0]})
    assert r["status"] == "awaiting"
    assert r["residue"] is None


def test_seal():
    r = w984.handler({"action": "seal", "last_pulse": 10.0, "gap": 0.42})
    assert r["status"] == "sealed"
    assert len(r["residue"]) == 8


def test_resonates():
    assert "hush_tide" in w984.resonates_with()
