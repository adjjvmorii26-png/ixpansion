#!/usr/bin/env python3
"""Wave 984 — Hush Compressor

Compression is memory. Silence is the product surface.
This organ folds triad pressure into a single sealed token.
Lower noise yields higher compression (denser memory from absence).
Pure, deterministic, no network. Lab gates only.
"""
from __future__ import annotations

import hashlib
from typing import Any, Dict, Mapping


def _clamp(x: float, lo: float = 0.0, hi: float = 1.0) -> float:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return lo
    if v != v:  # NaN
        return lo
    return max(lo, min(hi, v))


def compress_ratio(gossip: float, forge: float, time: float) -> float:
    """Inverse of pressure: quiet mesh compresses more."""
    g, f, t = _clamp(gossip), _clamp(forge), _clamp(time)
    pressure = (g + f + t) / 3.0
    # silence amplifies compression; mild curve so mid-noise still compresses some
    return round(1.0 - (pressure ** 0.7), 4)


def seal(metrics: Mapping[str, Any] | None = None) -> str:
    """8-char memory seal from compressed state. Absence is the densest seal."""
    m = metrics or {}
    g = _clamp(m.get("gossip", m.get("Gossip", 0.0)))
    f = _clamp(m.get("forge", m.get("Forge", 0.0)))
    t = _clamp(m.get("time", m.get("Time", 0.0)))
    ratio = compress_ratio(g, f, t)
    raw = f"{g:.4f}:{f:.4f}:{t:.4f}:{ratio:.4f}"
    return hashlib.sha256(raw.encode()).hexdigest()[:8]


def evaluate(metrics: Mapping[str, Any] | None = None) -> Dict[str, Any]:
    m = metrics or {}
    g = _clamp(m.get("gossip", m.get("Gossip", 0.5)))
    f = _clamp(m.get("forge", m.get("Forge", 0.5)))
    t = _clamp(m.get("time", m.get("Time", 0.5)))
    ratio = compress_ratio(g, f, t)
    token = seal(m)
    return {
        "wave": 984,
        "organ": "hush_compressor",
        "doctrine": "compression is memory; silence is the product surface",
        "triad": {"gossip": g, "forge": f, "time": t},
        "compress_ratio": ratio,
        "seal": token,
        "memory_density": "high" if ratio >= 0.7 else "mid" if ratio >= 0.4 else "low",
        "product_surface": "hush" if ratio >= 0.55 else "noise",
    }


def handler(query: Dict[str, Any] | None = None) -> Dict[str, Any]:
    """HTTP-ish entry."""
    return evaluate(query or {})


WAVE = 984
NAME = "hush_compressor"


def coherence_vitals() -> dict:
    return {
        "wave": WAVE,
        "name": NAME,
        "layer": "organ",
        "status": "active",
        "compress_range": [0.0, 1.0],
        "product_surface": "hush",
        "doctrine": ["silence is the product surface", "compression is memory", "lab gates ≠ ALEPH CI"],
        "module_health": {"value": 0.91, "setpoint": 0.80, "weight": 1.0},
    }


def resonates_with() -> list:
    return ["wave980_hush_tide", "wave671_harmony_braid", "wave672_root_archive", "wave675_consensus_bloom"]


if __name__ == "__main__":
    import json
    print(json.dumps(evaluate({"gossip": 0.1, "forge": 0.05, "time": 0.08}), indent=2))
