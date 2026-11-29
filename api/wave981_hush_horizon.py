#!/usr/bin/env python3
"""Wave 981 — Hush Horizon

Silence is the product surface. Given triad pressure from hush_tide,
this organ computes the horizon distance at which residual noise
falls below a threshold, then compresses the decay curve into an
8-char seal. The seal is the memory; the raw curve is not stored.

Pure, deterministic, no network. Lab organ only.
"""
from __future__ import annotations

import hashlib
from typing import Any, Dict, Mapping

WAVE = 981
NAME = "hush_horizon"
THRESHOLD = 0.18  # noise level considered silence


def _clamp(x: float, lo: float = 0.0, hi: float = 1.0) -> float:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return lo
    if v != v:  # NaN
        return lo
    return max(lo, min(hi, v))


def horizon_distance(gossip: float, forge: float, time: float, threshold: float = THRESHOLD) -> float:
    """Distance at which pressure decays below threshold. Higher pressure → shorter horizon."""
    g, f, t = _clamp(gossip), _clamp(forge), _clamp(time)
    pressure = (g + f + t) / 3.0
    # exponential decay model; k chosen so quiet pressure yields long horizon
    k = 1.6 + pressure * 2.4
    # distance = -ln(threshold / max(pressure, epsilon)) / k , clamped
    eps = 1e-4
    ratio = threshold / max(pressure, eps)
    if ratio >= 1.0:
        return 12.0  # already silent
    dist = - (1.0 / k) * (ratio.__log__() if hasattr(ratio, "__log__") else __import__("math").log(ratio))
    return round(max(0.0, min(12.0, dist)), 3)


def seal_decay(gossip: float, forge: float, time: float) -> str:
    """8-char compression of the decay parameters. Compression is memory."""
    payload = f"{gossip:.3f}:{forge:.3f}:{time:.3f}:{THRESHOLD:.2f}"
    return hashlib.sha256(payload.encode()).hexdigest()[:8]


def evaluate(metrics: Mapping[str, Any] | None = None) -> Dict[str, Any]:
    m = metrics or {}
    g = _clamp(m.get("gossip", m.get("Gossip", 0.4)))
    f = _clamp(m.get("forge", m.get("Forge", 0.4)))
    t = _clamp(m.get("time", m.get("Time", 0.4)))
    dist = horizon_distance(g, f, t)
    seal = seal_decay(g, f, t)
    surface = "hush" if dist >= 4.0 else "near"
    return {
        "wave": WAVE,
        "organ": NAME,
        "doctrine": "silence is the product surface; compression is memory",
        "triad": {"gossip": g, "forge": f, "time": t},
        "horizon": dist,
        "seal": seal,
        "threshold": THRESHOLD,
        "product_surface": surface,
        "recommend": "Hold the horizon — do not fill the silence." if surface == "hush" else "Horizon is near; prefer residue over new signal.",
    }


def handler(query: Dict[str, Any] | None = None) -> Dict[str, Any]:
    """Wave contract entry point."""
    return evaluate(query or {})


def coherence_vitals() -> dict:
    return {
        "wave": WAVE,
        "name": NAME,
        "layer": "organ",
        "status": "active",
        "threshold": THRESHOLD,
        "horizon_range": [0.0, 12.0],
        "product_surface": "hush",
        "module_health": {"value": 0.86, "setpoint": 0.80, "weight": 1.0},
    }


def resonates_with() -> list:
    return ["wave980_hush_tide", "wave950_hush_margin", "wave944_hush_still", "wave672_root_archive"]


if __name__ == "__main__":
    import json
    print(json.dumps(evaluate({"gossip": 0.3, "forge": 0.25, "time": 0.2}), indent=2))
