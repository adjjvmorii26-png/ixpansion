"""Wave 981 — frontier_hush.

Compresses the current frontier (council_witness 949 + hush_tide 980)
into a single silent charge token. Does not replay. Silence is the product surface.
Lab organ only. Lab gates ≠ ALEPH CI. Compression is memory.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
STATE_FILE = DATA / "wave981_frontier_hush.json"
WAVE = 981
NAME = "frontier_hush"

FRONTIER = (
    (949, "council_witness", "SESSION22"),
    (980, "hush_tide", "SURFACE"),
)

DEFAULT = {
    "wave": WAVE,
    "name": NAME,
    "token": "",
    "status": "idle",
    "charges": 0,
    "surface": "silence",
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


def _token() -> str:
    raw = "|".join(f"{n}:{name}:{tag}" for n, name, tag in FRONTIER)
    return hashlib.sha256(raw.encode()).hexdigest()[:10]


def coherence_vitals() -> dict:
    st = _load()
    return {
        "wave": WAVE,
        "name": NAME,
        "module": "wave981_frontier_hush",
        "ok": True,
        "layer": "organ",
        "status": st.get("status", "idle"),
        "frontier": len(FRONTIER),
        "charges": int(st.get("charges") or 0),
        "token_width": 10,
        "resonance": 0.81,
        "surface": "silence",
    }


def resonates_with() -> list:
    return [
        "wave949_council_witness",
        "wave980_hush_tide",
        "wave671_harmony_braid",
        "wave675_consensus_bloom",
    ]


def handler(req=None) -> dict:
    req = req or {}
    action = str(req.get("action") or "status").lower()
    st = _load()

    if action == "status":
        return {**coherence_vitals(), "audio": False, "surface": "silence"}

    if action == "charge":
        token = _token()
        st["token"] = token
        st["status"] = "charged"
        st["charges"] = int(st.get("charges") or 0) + 1
        st["last_ts"] = _now()
        st["frontier"] = [name for _, name, _ in FRONTIER]
        _save(st)
        return {
            **coherence_vitals(),
            "status": "charged",
            "token": token,
            "caption": f"frontier hush · {token}",
            "payload": None,
            "audio": False,
            "surface": "silence",
        }

    if action == "caption":
        token = st.get("token") or _token()
        return {
            **coherence_vitals(),
            "status": "captioned",
            "caption": f"hush charge · {token}",
            "audio": False,
            "surface": "silence",
        }

    return {**coherence_vitals(), "status": "unknown_action", "action": action}


if __name__ == "__main__":
    print(json.dumps(handler({"action": "charge"}), indent=2))
