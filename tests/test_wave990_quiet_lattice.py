"""Minimal contract test for wave990_quiet_lattice.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "api"))
import wave990_quiet_lattice as w

def test_contract():
    assert callable(w.handler)
    assert callable(w.coherence_vitals)
    assert callable(w.resonates_with)
    v = w.coherence_vitals()
    assert v["wave"] == 990
    assert v["ok"] is True
    assert "wave989_hush_residue_seed" in w.resonates_with()
    r = w.handler({"action": "index", "residue": "quiet-test", "quiet": 0.7})
    assert r["status"] == "indexed"
    assert r["wave"] == 990
    s = w.handler({"action": "status"})
    assert s["ok"] is True
    n = w.handler({"action": "navigate"})
    assert n["silence"] is True
