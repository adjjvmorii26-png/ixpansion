"""Tests for wave981 hush_horizon — pure, no network."""
from __future__ import annotations

from api.wave981_hush_horizon import (
    evaluate,
    horizon_distance,
    seal_decay,
    coherence_vitals,
    handler,
)


def test_long_horizon_when_quiet():
    r = evaluate({"gossip": 0.05, "forge": 0.05, "time": 0.05})
    assert r["horizon"] >= 8.0
    assert r["product_surface"] == "hush"
    assert len(r["seal"]) == 8


def test_short_horizon_when_loud():
    r = evaluate({"gossip": 0.9, "forge": 0.85, "time": 0.88})
    assert r["horizon"] < 4.0
    assert r["product_surface"] == "near"


def test_horizon_monotonic():
    quiet = horizon_distance(0.1, 0.1, 0.1)
    loud = horizon_distance(0.8, 0.8, 0.8)
    assert quiet > loud


def test_seal_is_stable():
    a = seal_decay(0.2, 0.3, 0.4)
    b = seal_decay(0.2, 0.3, 0.4)
    assert a == b
    assert len(a) == 8


def test_clamps_and_handler():
    r = handler({"gossip": "bad", "forge": 50, "time": float("nan")})
    assert 0.0 <= r["horizon"] <= 12.0
    assert r["wave"] == 981


def test_coherence_vitals():
    v = coherence_vitals()
    assert v["wave"] == 981
    assert v["name"] == "hush_horizon"
    assert v["layer"] == "organ"
    assert v["status"] == "active"
    assert "module_health" in v
