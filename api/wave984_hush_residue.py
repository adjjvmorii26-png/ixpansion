#!/usr/bin/env python3
"""Wave 984 — Hush Residue

Silence is the product surface. This organ watches the gaps between pulses
and compresses each inter-pulse void into a residual memory token.

The product is the residue, not the pulse. Lab-only; does not touch ALEPH CI.
"""
from __future__ import annotations

import hashlib
import time
from typing import Any, Dict, List, Optional

WAVE = 984
NAME = "hush_residue"


def _now() -> float:
    return time.time()


def _seal(gap: float, prev: float) -> str:
    """Compress gap duration + previous stamp into 8-char residue."""
    raw = f"{gap:.4f}:{prev:.0f}".encode()
    return hashlib.sha256(raw).hexdigest()[:8]


def handler(req: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    req = req or {}
    action = str(req.get("action") or "observe").lower()
    pulses: List[float] = req.get("pulses") or []
    if not isinstance(pulses, list):
        pulses = []

    if action == "observe":
        if len(pulses) < 2:
            return {
                "wave": WAVE,
                "organ": NAME,
                "status": "awaiting",
                "residue": None,
                "gaps": 0,
                "doctrine": "silence is the product surface",
            }
        gaps = [pulses[i] - pulses[i - 1] for i in range(1, len(pulses))]
        residues = [_seal(g, pulses[i]) for i, g in enumerate(gaps)]
        return {
            "wave": WAVE,
            "organ": NAME,
            "status": "compressed",
            "gaps": len(gaps),
            "mean_gap": round(sum(gaps) / len(gaps), 4) if gaps else 0.0,
            "residues": residues,
            "latest_residue": residues[-1] if residues else None,
            "product_surface": "residue",
            "doctrine": "compression is memory",
        }

    if action == "seal":
        last = float(req.get("last_pulse") or _now())
        gap = float(req.get("gap") or 0.0)
        return {
            "wave": WAVE,
            "organ": NAME,
            "status": "sealed",
            "residue": _seal(gap, last),
            "gap": gap,
        }

    return {"wave": WAVE, "organ": NAME, "status": "unknown_action", "action": action}


def coherence_vitals() -> dict:
    return {
        "wave": WAVE,
        "name": NAME,
        "layer": "organ",
        "status": "active",
        "product_surface": "residue",
        "doctrine": ["silence is the product surface", "compression is memory", "lab gates ≠ ALEPH CI"],
        "module_health": {"value": 0.91, "setpoint": 0.80, "weight": 1.0},
    }


def resonates_with() -> list:
    return ["hush_tide", "hush_horizon", "absence_compass", "void_bearing", "silence_lens"]


if __name__ == "__main__":
    import json
    sample = {"action": "observe", "pulses": [1.0, 1.7, 2.1, 4.0]}
    print(json.dumps(handler(sample), indent=2))
