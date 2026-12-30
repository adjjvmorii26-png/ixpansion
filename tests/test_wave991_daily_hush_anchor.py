"""Tests for wave991 daily_hush_anchor — pure, no network."""
from __future__ import annotations

from api.wave991_daily_hush_anchor import handler, coherence_vitals, resonates_with


def test_anchors_to_silence():
    r = handler({"tip": "abc123", "open_prs": 3, "lab_ci": "success", "council_ok": True})
    assert r["status"] == "anchored"
    assert r["product_surface"] == "hush"
    assert len(r["token"]) == 8
    assert "residue" not in r


def test_token_stable():
    a = handler({"tip": "deadbeef", "open_prs": 1, "lab_ci": "green"})
    b = handler({"tip": "deadbeef", "open_prs": 1, "lab_ci": "green"})
    assert a["token"] == b["token"]


def test_token_changes_on_input():
    a = handler({"tip": "aaa", "open_prs": 1})
    b = handler({"tip": "bbb", "open_prs": 1})
    assert a["token"] != b["token"]


def test_leak_is_explicit():
    r = handler({"action": "leak", "tip": "xyz", "open_prs": 0})
    assert r["status"] == "leaked"
    assert "residue" in r
    assert r["residue"]["tip"] == "xyz"


def test_coherence_vitals():
    v = coherence_vitals()
    assert v["wave"] == 991
    assert v["name"] == "daily_hush_anchor"
    assert v["product_surface"] == "hush"
    assert "module_health" in v


def test_resonates_with_council_and_hush():
    r = resonates_with()
    assert "wave980_hush_tide" in r
    assert "wave949_council_witness" in r
    assert any("wave67" in x for x in r)
