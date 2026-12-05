"""Tests for wave984 hush_compressor — pure, no network."""
from __future__ import annotations

from api.wave984_hush_compressor import evaluate, compress_ratio, seal, coherence_vitals, handler


def test_high_compression_when_quiet():
    r = evaluate({"gossip": 0.05, "forge": 0.02, "time": 0.03})
    assert r["compress_ratio"] >= 0.7
    assert r["product_surface"] == "hush"
    assert r["memory_density"] == "high"
    assert len(r["seal"]) == 8


def test_low_compression_when_loud():
    r = evaluate({"gossip": 0.9, "forge": 0.85, "time": 0.92})
    assert r["compress_ratio"] < 0.4
    assert r["product_surface"] == "noise"


def test_clamps_and_stable_seal():
    a = seal({"gossip": "bad", "forge": 5, "time": float("nan")})
    b = seal({"gossip": 0, "forge": 1.0, "time": 0})
    assert isinstance(a, str) and len(a) == 8
    assert a != b  # different inputs → different seals


def test_ratio_inverse_of_pressure():
    quiet = compress_ratio(0.1, 0.1, 0.1)
    loud = compress_ratio(0.8, 0.8, 0.8)
    assert quiet > loud


def test_handler_and_vitals():
    v = coherence_vitals()
    assert v["wave"] == 984
    assert v["name"] == "hush_compressor"
    assert v["status"] == "active"
    assert "doctrine" in v
    h = handler({"gossip": 0.2, "forge": 0.2, "time": 0.2})
    assert h["wave"] == 984
    assert "seal" in h
