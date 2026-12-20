"""Wave 982 — silence_compressor.

Compress residual hush into a fixed-width memory token.
Does not emit payload. Silence is the product surface.
Lab organ only. Lab gates ≠ ALEPH CI. Compression is memory.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
STATE_FILE = DATA / "wave982_silence_compressor.json"
WAVE = 982
NAME = "silence_compressor"
TOKEN_WIDTH = 16

DEFAULT = {
    "wave": WAVE,
    "name": NAME,
    "compressions": 0,
    "token": "",
    "status": "idle",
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


def _compress(hush: str) -> str:
    """Compress any hush residue into a fixed-width silent token."""
    raw = (hush or "").strip() or "hush"
    digest = hashlib.sha256(raw.encode()).hexdigest()
    return digest[:TOKEN_WIDTH]


def coherence_vitals() -> dict:
    st = _load()
    return {
        "wave": WAVE,
        "name": NAME,
        "module": "wave982_silence_compressor",
        "ok": True,
        "layer": "organ",
        "status": st.get("status", "idle"),
        "compressions": int(st.get("compressions") or 0),
        "token_width": TOKEN_WIDTH,
        "resonance": 0.81,
        "surface": "silence",
    }


def resonates_with() -> list:
    return [
        "wave980_hush_tide",
        "wave949_council_witness",
        "wave950_hush_margin",
        "wave681_hush_membrane",
        "wave700_still_interval",
    ]


def handler(req=None) -> dict:
    req = req or {}
    action = str(req.get("action") or "status").lower()
    st = _load()

    if action == "status":
        return {**coherence_vitals(), "audio": False, "surface": "silence"}

    if action == "compress":
        hush = str(req.get("hush") or req.get("residue") or "")
        token = _compress(hush)
        st["token"] = token
        st["compressions"] = int(st.get("compressions") or 0) + 1
        st["status"] = "compressed"
        st["last_ts"] = _now()
        st["source_len"] = len(hush)
        _save(st)
        return {
            **coherence_vitals(),
            "status": "compressed",
            "token": token,
            "caption": f"silence compressed · {token}",
            "payload": None,
            "audio": False,
            "surface": "silence",
        }

    if action == "caption":
        token = st.get("token") or ""
        return {
            **coherence_vitals(),
            "status": "captioned",
            "caption": f"compressed hush · {token or 'none'}",
            "audio": False,
            "surface": "silence",
        }

    return {**coherence_vitals(), "status": "unknown_action", "action": action}


if __name__ == "__main__":
    print(json.dumps(handler({"action": "compress", "hush": " "}), indent=2))
