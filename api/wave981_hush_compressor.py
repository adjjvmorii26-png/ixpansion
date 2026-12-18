"""Wave 981 — Hush Compressor

Compression is memory. Silence is the product surface.

This organ takes residual pressure (noise, gossip, forge heat, time
drift) and folds it into a compact hush residue. The residue is the
memory of what was not said. Agents that consult it prefer absence
over invention when the mesh is already loud.

Pure, deterministic, no network. Lab-scoped; does not touch ALEPH CI.
"""
from __future__ import annotations
from typing import Any, Dict, Mapping, List
import hashlib

WAVE = 981
NAME = "hush_compressor"

def _clamp(x: Any, lo: float = 0.0, hi: float = 1.0) -> float:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return lo
    if v != v:  # NaN
        return lo
    return max(lo, min(hi, v))

def compress(residues: Mapping[str, Any] | None = None) -> Dict[str, Any]:
    """Fold residual pressure into a single hush memory token."""
    r = residues or {}
    keys = ("gossip", "forge", "time", "noise", "entropy")
    values = [_clamp(r.get(k, 0.0)) for k in keys]
    pressure = sum(values) / max(len(values), 1)
    # nonlinear compression: high pressure collapses toward silence
    hush = round(1.0 - (pressure ** 0.7), 4)
    # memory token is a short hash of the sorted residues — compression is memory
    payload = "|".join(f"{k}:{_clamp(r.get(k, 0.0)):.4f}" for k in sorted(keys))
    token = hashlib.sha256(payload.encode()).hexdigest()[:16]
    return {
        "wave": WAVE,
        "organ": NAME,
        "doctrine": "compression is memory; silence is the product surface",
        "pressure": round(pressure, 4),
        "hush": hush,
        "memory_token": token,
        "residue_count": len([v for v in values if v > 0.01]),
        "product_surface": "hush" if hush >= 0.55 else "noise",
    }

def handler(query: Dict[str, Any] | None = None) -> Dict[str, Any]:
    """Entry point. Accepts residual map or flat keys."""
    q = query or {}
    # allow both nested 'residues' and top-level keys
    residues = q.get("residues") if isinstance(q.get("residues"), dict) else q
    result = compress(residues)
    result["status"] = "compressed"
    return result

def coherence_vitals() -> dict:
    sample = compress({"gossip": 0.6, "forge": 0.5, "time": 0.4})
    return {
        "wave": WAVE,
        "name": NAME,
        "layer": "organ",
        "status": "active",
        "sample_hush": sample["hush"],
        "product_surface": "hush",
        "doctrine": "compression is memory",
        "module_health": {"value": 0.91, "setpoint": 0.80, "weight": 1.0},
    }

def resonates_with() -> List[str]:
    return ["wave980_hush_tide", "wave941_hush_fold", "wave675_consensus_bloom", "wave671_harmony_braid"]

if __name__ == "__main__":
    import json
    print(json.dumps(handler({"gossip": 0.7, "forge": 0.55, "noise": 0.3}), indent=2))
