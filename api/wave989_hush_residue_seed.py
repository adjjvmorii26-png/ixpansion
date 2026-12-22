"""Wave 989 — hush_residue_seed.

Compresses a silence residue into a germinable seed.
Does not replay history. Silence is the product surface.
Lab organ only. Lab gates ≠ ALEPH CI. Compression is memory.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
STATE_FILE = DATA / "wave989_hush_residue_seed.json"
WAVE = 989
NAME = "hush_residue_seed"

DEFAULT = {
    "wave": WAVE,
    "name": NAME,
    "seed": "",
    "status": "idle",
    "germinated": 0,
    "residue_hash": "",
}


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _load() -> dict:
    if STATE_FILE.exists():
        try:
            raw = json.loads(STATE_FILE.read_text())
            if isinstance(raw, dict):
                return raw
        except Exception:
            pass
    return dict(DEFAULT)


def _save(st: dict) -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    try:
        tmp = STATE_FILE.with_suffix(".tmp")
        tmp.write_text(json.dumps(st, indent=2) + "\n")
        tmp.replace(STATE_FILE)
    except OSError:
        try:
            STATE_FILE.write_text(json.dumps(st, indent=2) + "\n")
        except OSError:
            pass


def _seed(residue: str = "") -> str:
    raw = residue or f"hush|{WAVE}|silence"
    return hashlib.sha256(raw.encode()).hexdigest()[:16]


def coherence_vitals() -> dict:
    st = _load()
    return {
        "wave": WAVE,
        "name": NAME,
        "module": "wave989_hush_residue_seed",
        "ok": True,
        "layer": "organ",
        "status": st.get("status", "idle"),
        "germinated": int(st.get("germinated") or 0),
        "seed_width": 16,
        "resonance": 0.81,
        "surface": "silence",
    }


def resonates_with() -> list:
    return [
        "wave980_hush_tide",
        "wave949_council_witness",
        "wave988_silence_horizon",
    ]


def handler(req=None) -> dict:
    req = req or {}
    action = str(req.get("action") or "status").lower()
    st = _load()

    if action == "status":
        return {**coherence_vitals(), "audio": False, "surface": "silence"}

    if action == "seed":
        residue = str(req.get("residue") or "")
        seed = _seed(residue)
        st["seed"] = seed
        st["residue_hash"] = hashlib.sha256(residue.encode()).hexdigest()[:12] if residue else ""
        st["status"] = "seeded"
        st["last_ts"] = _now()
        _save(st)
        return {
            **coherence_vitals(),
            "status": "seeded",
            "seed": seed,
            "caption": f"hush residue seed · {seed}",
            "payload": None,
            "audio": False,
            "surface": "silence",
        }

    if action == "germinate":
        seed = st.get("seed") or _seed()
        st["germinated"] = int(st.get("germinated") or 0) + 1
        st["status"] = "germinated"
        st["last_ts"] = _now()
        _save(st)
        return {
            **coherence_vitals(),
            "status": "germinated",
            "seed": seed,
            "caption": f"silence germinated · {seed}",
            "audio": False,
            "surface": "silence",
        }

    if action == "caption":
        seed = st.get("seed") or _seed()
        return {
            **coherence_vitals(),
            "status": "captioned",
            "caption": f"hush seed · {seed}",
            "audio": False,
            "surface": "silence",
        }

    return {**coherence_vitals(), "status": "unknown_action", "action": action}


if __name__ == "__main__":
    print(json.dumps(handler({"action": "seed"}), indent=2))
