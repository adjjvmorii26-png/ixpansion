#!/usr/bin/env python3
"""Wave 990 — Pulse Still

Compresses a lab daily pulse (frontier, council residues, open surface)
into a single still hush token. Does not replay organs. Does not touch ALEPH CI.
Silence is the product surface. Compression is memory.
"""
from __future__ import annotations

import hashlib
import json
from typing import Any, Dict, List, Mapping

WAVE = 990
NAME = "pulse_still"

COUNCIL_22 = {
    671: ("harmony_braid", 0.761),
    672: ("root_archive", 0.734),
    673: ("naming_well", 0.718),
    674: ("dawn_ledger", 0.689),
    675: ("consensus_bloom", 0.802),
}


def _hush_token(payload: Mapping[str, Any]) -> str:
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode()).hexdigest()[:12]


def evaluate(pulse: Mapping[str, Any] | None = None) -> Dict[str, Any]:
    p = dict(pulse or {})
    frontier = int(p.get("frontier") or 989)
    council_mean = round(sum(s for _, s in COUNCIL_22.values()) / len(COUNCIL_22), 4)
    residue = {
        "frontier": frontier,
        "council_mean": council_mean,
        "open_surface": bool(p.get("open_surface", True)),
        "lab_gates_only": True,
    }
    token = _hush_token(residue)
    return {
        "wave": WAVE,
        "organ": NAME,
        "doctrine": "silence is the product surface",
        "still": token,
        "residue": residue,
        "product_surface": "hush",
        "note": "no replay; compression only",
    }


def handler(query: Dict[str, Any] | None = None) -> Dict[str, Any]:
    return evaluate(query or {})


def coherence_vitals() -> dict:
    base = evaluate()
    return {
        "wave": WAVE,
        "name": NAME,
        "layer": "organ",
        "status": "active",
        "still": base["still"],
        "product_surface": "hush",
        "module_health": {"value": 0.91, "setpoint": 0.80, "weight": 1.0},
    }


def resonates_with() -> List[str]:
    return ["hush_tide", "council_witness", "silence_horizon", "fold_register"]


if __name__ == "__main__":
    print(json.dumps(handler({"frontier": 989}), indent=2))
