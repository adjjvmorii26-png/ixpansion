"""Tests for wave981 frontier_hush — lab organ, silence surface."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "api"))

import wave981_frontier_hush as w981


def test_coherence_vitals():
    v = w981.coherence_vitals()
    assert v["wave"] == 981
    assert v["name"] == "frontier_hush"
    assert v["surface"] == "silence"
    assert v["ok"] is True


def test_charge_stable():
    r1 = w981.handler({"action": "charge"})
    r2 = w981.handler({"action": "charge"})
    assert r1["status"] == "charged"
    assert r2["status"] == "charged"
    assert r1["token"] == r2["token"]
    assert len(r1["token"]) == 10
    assert r1["audio"] is False


def test_resonates():
    r = w981.resonates_with()
    assert "wave949_council_witness" in r
    assert "wave980_hush_tide" in r
