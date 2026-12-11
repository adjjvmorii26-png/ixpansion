"""Tests for wave982 silence_membrane — pure, no network, silence surface."""
from __future__ import annotations

from api.wave982_silence_membrane import handler, coherence_vitals, resonates_with, _digest


def test_status_is_silence():
    r = handler({"action": "status"})
    assert r["wave"] == 982
    assert r["product_surface"] == "silence"
    assert r["organ"] == "silence_membrane"


def test_absorb_discards_payload():
    r = handler({"payload": {"loud": True, "data": "secret-noise"}})
    assert r["status"] == "absorbed"
    assert r["stored"] is False
    assert r["product_surface"] == "silence"
    assert len(r["residue"]) == 16
    assert "secret-noise" not in str(r)


def test_digest_deterministic():
    a = _digest({"x": 1, "y": 2})
    b = _digest({"y": 2, "x": 1})
    assert a == b


def test_coherence_vitals():
    v = coherence_vitals()
    assert v["wave"] == 982
    assert v["name"] == "silence_membrane"
    assert v["product_surface"] == "silence"
    assert "module_health" in v


def test_resonates_with_council():
    links = resonates_with()
    assert "wave671_harmony_braid" in links
    assert "wave980_hush_tide" in links
