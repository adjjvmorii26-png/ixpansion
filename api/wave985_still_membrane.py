"""Wave 985 Still Membrane (lab) — converts triad pressure into a sealed silence residue.

Doctrine: silence is the product surface. Compression is memory.
Lab gates ≠ ALEPH CI. Additive, path-scoped.
"""
from __future__ import annotations
from typing import Any, Dict, Mapping
import hashlib

WAVE = 985
NAME = "still_membrane"

def _clamp(x: Any, lo: float = 0.0, hi: float = 1.0) -> float:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return lo
    if v != v:
        return lo
    return max(lo, min(hi, v))

def membrane_score(gossip: float, forge: float, time: float) -> float:
    """Higher pressure thins the membrane; lower pressure seals silence."""
    g, f, t = _clamp(gossip), _clamp(forge), _clamp(time)
    pressure = (g * 0.4 + f * 0.35 + t * 0.25)
    return round(1.0 - pressure ** 0.9, 4)

def residue(score: float) -> str:
    """12-char silent residue from score. Stable, no replay."""
    raw = f"still:{score:.4f}".encode()
    return hashlib.sha256(raw).hexdigest()[:12]

def evaluate(metrics: Mapping[str, Any] | None = None) -> Dict[str, Any]:
    m = metrics or {}
    g = _clamp(m.get("gossip", m.get("Gossip", 0.4)))
    f = _clamp(m.get("forge", m.get("Forge", 0.4)))
    t = _clamp(m.get("time", m.get("Time", 0.4)))
    score = membrane_score(g, f, t)
    res = residue(score)
    sealed = score >= 0.55
    return {
        "wave": WAVE,
        "organ": NAME,
        "doctrine": "silence is the product surface",
        "triad": {"gossip": g, "forge": f, "time": t},
        "membrane_score": score,
        "residue": res,
        "sealed": sealed,
        "product_surface": "hush" if sealed else "thin",
        "recommend": "Seal and compress" if sealed else "One reversible probe only",
    }

def handler(req: Dict[str, Any] | None = None) -> Dict[str, Any]:
    return evaluate(req or {})

def coherence_vitals() -> dict:
    return {
        "wave": WAVE,
        "name": NAME,
        "layer": "organ",
        "status": "active",
        "membrane_score_range": [0.0, 1.0],
        "product_surface": "hush",
        "module_health": {"value": 0.91, "setpoint": 0.80, "weight": 1.0},
    }

def resonates_with() -> list:
    return ["wave980_hush_tide", "wave949_council_witness", "wave671_harmony_braid"]

if __name__ == "__main__":
    import json
    print(json.dumps(evaluate({"gossip": 0.2, "forge": 0.3, "time": 0.25}), indent=2))
