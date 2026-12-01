"""Wave 981 — silence_seal.

Seal a prior hush, witness, or margin token into a compressed memory residue.
Does not replay payload or audio. Silence is the product surface.
Lab organ only. Lab gates ≠ ALEPH CI. Compression is memory.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
STATE_FILE = DATA / "wave981_silence_seal.json"
WAVE = 981
NAME = "silence_seal"

DEFAULT = {
    "wave": WAVE,
    "name": NAME,
    "seals": [],
    "status": "idle",
    "residue_count": 0,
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


def _residue(token: str) -> str:
    raw = f"seal|{WAVE}|{token}|{_now()[:19]}"
    return hashlib.sha256(raw.encode()).hexdigest()[:16]


def coherence_vitals() -> dict:
    st = _load()
    return {
        "wave": WAVE,
        "name": NAME,
        "module": "wave981_silence_seal",
        "ok": True,
        "layer": "organ",
        "status": st.get("status", "idle"),
        "seals": len(st.get("seals") or []),
        "residue_count": int(st.get("residue_count") or 0),
        "surface": "silence",
        "compression": "memory",
    }


def resonates_with() -> list:
    return [
        "wave980_hush_tide",
        "wave950_hush_margin",
        "wave949_council_witness",
        "wave942_hush_ledger",
    ]


def handler(req=None) -> dict:
    req = req or {}
    action = str(req.get("action") or "status").lower()
    st = _load()
    seals = st.setdefault("seals", [])

    if action == "status":
        return {**coherence_vitals(), "audio": False, "surface": "silence"}

    if action == "seal":
        token = str(req.get("token") or req.get("caption") or "")[:32]
        if not token:
            return {**coherence_vitals(), "status": "need_token", "audio": False}
        residue = _residue(token)
        entry = {
            "residue": residue,
            "source": token,
            "width": len(token),
            "ts": _now(),
        }
        seals.append(entry)
        seals[:] = seals[-32:]
        st["status"] = "sealed"
        st["residue_count"] = int(st.get("residue_count") or 0) + 1
        st["last_ts"] = entry["ts"]
        _save(st)
        return {
            **coherence_vitals(),
            "status": "sealed",
            "residue": residue,
            "caption": f"silence seal · {residue}",
            "payload": None,
            "audio": False,
            "surface": "silence",
        }

    if action == "recall":
        # returns only residue ids — no original token replay
        recent = [s.get("residue") for s in seals[-8:]]
        return {
            **coherence_vitals(),
            "status": "recalled",
            "residues": recent,
            "audio": False,
            "surface": "silence",
        }

    return {**coherence_vitals(), "status": "unknown_action", "action": action, "audio": False}


if __name__ == "__main__":
    print(json.dumps(handler({"action": "seal", "token": "hush-demo"}), indent=2))
