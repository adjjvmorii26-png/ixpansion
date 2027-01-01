"""Tests for wave992 silence_compass — pure, no network."""
from __future__ import annotations

from api.wave992_silence_compass import handler, coherence_vitals, resonates_with


def test_points_to_silence():
    r = handler({"token": "a1b2c3d4", "direction": "still"})
    assert r["status"] == "pointed"
    assert r["product_surface"] == "hush"
    assert len(r["bearing"]) == 4
    assert "token" not in r
    assert "direction" not in r


def test_bearing_stable():
    a = handler({"token": "deadbeef", "direction": "ebb"})
    b = handler({"token": "deadbeef", "direction": "ebb"})
    assert a["bearing"] == b["bearing"]


def test_bearing_changes_on_direction():
    a = handler({"token": "aaaabbbb", "direction": "still"})
    b = handler({"token": "aaaabbbb", "direction": "flood"})
    assert a["bearing"] != b["bearing"]


def test_reveal_is_explicit():
    r = handler({"action": "reveal", "token": "xyz12345", "direction": "slack"})
    assert r["status"] == "revealed"
    assert r["direction"] == "slack"
    assert r["token_prefix"] == "xyz1"
    assert len(r["bearing"]) == 4


def test_coherence_vitals():
    v = coherence_vitals()
    assert v["wave"] == 992
    assert v["name"] == "silence_compass"
    assert v["product_surface"] == "hush"
    assert "module_health" in v
    assert "still" in v["directions"]


def test_resonates_with_hush_and_council():
    r = resonates_with()
    assert "wave991_daily_hush_anchor" in r
    assert "wave980_hush_tide" in r
    assert any("wave67" in x for x in r)
