"""Tests for wave982 silence_compressor — pure, no network."""
from __future__ import annotations

from api.wave982_silence_compressor import handler, coherence_vitals, resonates_with


def test_coherence_vitals():
    v = coherence_vitals()
    assert v["wave"] == 982
    assert v["name"] == "silence_compressor"
    assert v["ok"] is True
    assert v["surface"] == "silence"


def test_compress_produces_token():
    r = handler({"action": "compress", "hush": "residual quiet after council"})
    assert r["status"] == "compressed"
    assert len(r["token"]) == 16
    assert r["payload"] is None
    assert r["audio"] is False
    assert r["surface"] == "silence"


def test_empty_hush_still_compresses():
    r = handler({"action": "compress", "hush": "   "})
    assert r["status"] == "compressed"
    assert r["token"]


def test_resonates_with_hush_organs():
    links = resonates_with()
    assert "wave980_hush_tide" in links
    assert "wave949_council_witness" in links


def test_caption_is_silent():
    r = handler({"action": "caption"})
    assert r["audio"] is False
    assert "caption" in r
    assert r["surface"] == "silence"
