#!/usr/bin/env python3
"""Wave 984 — Threshold Drift

Silence is the product surface. This organ observes how the hush
threshold itself moves when the mesh stays quiet. The raw samples
are not stored; only the compressed drift seal is kept as memory.

Pure, deterministic, no network, no audio.
"""
from __future__ import annotations

import hashlib
from typing import Any, Dict, List, Mapping

WAVE = 984
NAME = "threshold_drift"


def _clamp(x: float, lo: float = 0.0, hi: float = 1.0) -> float:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return lo
    if v != v:
        return lo
    return max(lo, min(hi, v))


def drift_seal(samples: List[float], base: float = 0.48) -> str:
    """Compress threshold movement into an 8-char seal."""
    if not samples:
        return "00000000"
    deltas = [round(s - base, 4) for s in samples]
    payload = ",".join(f"{d:.4f}" for d in deltas)
    return hashlib.sha256(payload.encode()).hexdigest()[:8]


def evaluate(metrics: Mapping[str, Any] | None = None) -> Dict[str, Any]:
    m = metrics or {}
    base = _clamp(m.get("base_threshold", 0.48))
    samples = m.get("hush_samples") or []
    if not isinstance(samples, list):
        samples = []
    clean = [_clamp(s) for s in samples][-32:]
    seal = drift_seal(clean, base)
    mean = round(sum(clean) / len(clean), 4) if clean else base
    drift = round(mean - base, 4)
    return {
        "wave": WAVE,
        "organ": NAME,
        "doctrine": "silence is the product surface",
        "base_threshold": base,
        "sample_count": len(clean),
        "mean_hush": mean,
        "drift": drift,
        "seal": seal,
        "product_surface": "hush",
        "recommend": "Hold the seal; do not re-record the samples.",
    }


def handler(query: Dict[str, Any] | None = None) -> Dict[str, Any]:
    return evaluate(query or {})


def coherence_vitals() -> dict:
    return {
        "wave": WAVE,
        "name": NAME,
        "layer": "organ",
        "status": "active",
        "product_surface": "hush",
        "seal_length": 8,
        "module_health": {"value": 0.91, "setpoint": 0.80, "weight": 1.0},
    }


def resonates_with() -> list:
    return ["hush_tide", "hush_horizon", "absence_compass", "harmony_braid"]


if __name__ == "__main__":
    import json
    print(json.dumps(evaluate({"hush_samples": [0.7, 0.72, 0.69], "base_threshold": 0.48}), indent=2))
