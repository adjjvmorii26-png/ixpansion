"""Tests for Wave 687 — Void Anchor."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "api"))

import wave687_void_anchor as w687

def test_drop_and_orient():
    assert w687.coherence_vitals()["wave"] == 687
    r = w687.handler({"action": "drop", "note": "lab pulse only"})
    assert r["status"] == "anchored"
    assert r["anchor"]["token"].startswith("void:")
    o = w687.handler({"action": "orient", "delta": 0})
    assert o["status"] == "oriented"
    assert o["bearing"] == "void"
    assert w687.resonates_with()

def test_lift():
    w687.handler({"action": "drop", "note": "temp"})
    assert w687.handler({"action": "lift"})["status"] == "lifted"
    assert w687.handler({"action": "orient"})["status"] == "no_anchor"
