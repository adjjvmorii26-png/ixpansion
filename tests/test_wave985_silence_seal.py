"""Tests for wave985 silence_seal — pure, no network."""
from __future__ import annotations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "api"))

import wave985_silence_seal as w985

def test_coherence_vitals():
    v = w985.coherence_vitals()
    assert v["wave"] == 985
    assert v["module"] == "wave985_silence_seal"
    assert v["product_surface"] == "hush"
    assert v["ok"] is True

def test_quiet_seals_and_compresses():
    r = w985.handler({"action": "quiet", "duration_ms": 1200, "note": "council hush"})
    assert r["status"] == "sealed"
    assert isinstance(r["seal"], str) and len(r["seal"]) == 8
    assert r["total_quiet_ms"] >= 1200

def test_need_duration():
    r = w985.handler({"action": "quiet", "duration_ms": 0})
    assert r["status"] == "need_duration"

def test_resonates_with():
    rs = w985.resonates_with()
    assert "wave980_hush_tide" in rs
    assert "wave671_harmony_braid" in rs
