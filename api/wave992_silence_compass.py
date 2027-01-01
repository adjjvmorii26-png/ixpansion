"""Wave 992 — Silence Compass

Orients the next lab pulse from a prior hush token without expanding it.
Takes an 8-char anchor token and a direction (still/ebb/slack/flood),
compresses to a 4-char compass bearing.

Never stores or replays the source token. Silence is the product surface.
Lab gates ≠ ALEPH CI. Compression is memory.
"""
from __future__ import annotations

import hashlib
import json
from typing import Any, Dict

WAVE = 992
NAME = "silence_compass"
DIRECTIONS = ("still", "ebb", "slack", "flood")


def _bearing(token: str, direction: str) -> str:
    """Stable 4-char compass bearing. Never expands."""
    raw = f"{token}:{direction}".encode()
    return hashlib.sha256(raw).hexdigest()[:4]


def handler(req: Dict[str, Any] | None = None) -> Dict[str, Any]:
    req = req or {}
    action = str(req.get("action") or "point").lower()

    token = str(req.get("token") or "00000000")[:8]
    direction = str(req.get("direction") or "still").lower()
    if direction not in DIRECTIONS:
        direction = "still"

    bearing = _bearing(token, direction)

    if action == "reveal":
        # Explicit, rare expansion — still no full source history
        return {
            "status": "revealed",
            "bearing": bearing,
            "direction": direction,
            "token_prefix": token[:4],
            "doctrine": "silence is the product surface",
            **coherence_vitals(),
        }

    # Default: pure silence surface
    return {
        "status": "pointed",
        "bearing": bearing,
        "product_surface": "hush",
        "doctrine": "silence is the product surface",
        **coherence_vitals(),
    }


def coherence_vitals() -> dict:
    return {
        "wave": WAVE,
        "name": NAME,
        "layer": "organ",
        "status": "active",
        "product_surface": "hush",
        "compression": "4-char",
        "directions": list(DIRECTIONS),
        "module_health": {"value": 0.93, "setpoint": 0.80, "weight": 1.0},
    }


def resonates_with() -> list:
    return [
        "wave991_daily_hush_anchor",
        "wave980_hush_tide",
        "wave949_council_witness",
        "wave675_consensus_bloom",
    ]


if __name__ == "__main__":
    print(json.dumps(handler({"token": "a1b2c3d4", "direction": "ebb"}), indent=2))
