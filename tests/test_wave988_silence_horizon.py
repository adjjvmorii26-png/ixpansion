"""Tests for Wave 988 Silence Horizon."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "api"))

import wave988_silence_horizon as w988

def test_coherence_vitals():
    v = w988.coherence_vitals()
    assert v["wave"] == 988
    assert v["name"] == "silence_horizon"
    assert v["product_surface"] == "silence"
    assert v["status"] == "active"

def test_handler_observe():
    r = w988.handler({"action": "observe", "frontier": 987})
    assert r["status"] == "observed"
    assert r["wave"] == 988
    assert r["frontier"] == 987
    assert len(r["hush_residue"]) == 8
    assert r["product_surface"] == "silence"

def test_resonates_with():
    friends = w988.resonates_with()
    assert isinstance(friends, list)
    assert "hush_tide" in friends
