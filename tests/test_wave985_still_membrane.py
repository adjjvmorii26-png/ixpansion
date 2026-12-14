"""Tests for wave985 still_membrane — pure, no network."""
from __future__ import annotations
from api.wave985_still_membrane import evaluate, membrane_score, residue, coherence_vitals, handler

def test_seals_when_quiet():
    r = evaluate({"gossip": 0.1, "forge": 0.1, "time": 0.1})
    assert r["sealed"] is True
    assert r["product_surface"] == "hush"
    assert r["membrane_score"] >= 0.55
    assert len(r["residue"]) == 12

def test_thins_when_loud():
    r = evaluate({"gossip": 0.9, "forge": 0.85, "time": 0.88})
    assert r["sealed"] is False
    assert r["product_surface"] == "thin"

def test_residue_stable():
    a = residue(0.72)
    b = residue(0.72)
    assert a == b
    assert len(a) == 12

def test_clamps():
    r = evaluate({"gossip": "bad", "forge": 2.0, "time": float("nan")})
    assert 0.0 <= r["membrane_score"] <= 1.0
    assert isinstance(r["sealed"], bool)

def test_handler_and_vitals():
    h = handler({"gossip": 0.3})
    assert h["wave"] == 985
    v = coherence_vitals()
    assert v["wave"] == 985
    assert v["name"] == "still_membrane"
    assert "module_health" in v

def test_score_inverse():
    quiet = membrane_score(0.1, 0.1, 0.1)
    loud = membrane_score(0.8, 0.8, 0.8)
    assert quiet > loud
