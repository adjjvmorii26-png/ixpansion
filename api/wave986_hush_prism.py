"""Wave 986 — hush_prism.

Refracts multiple silence surfaces into one spectral token.
Does not amplify; compresses absence into a prism hash.
Silence is the product surface. Lab organ only.
Lab gates ≠ ALEPH CI. Compression is memory.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
STATE_FILE = DATA / "wave986_hush_prism.json"
WAVE = 986
NAME = "hush_prism"

DEFAULT = {
    "wave": WAVE,
    "name": NAME,
    "prism": "",
    "status": "idle",
    "facets": 0,
    "spectrum": [],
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


def _prism(surfaces: list[str]) -> str:
    raw = "|".join(sorted(s.strip().lower() for s in surfaces if s.strip()))
    return hashlib.sha256(raw.encode()).hexdigest()[:16]


def coherence_vitals() -> dict:
    st = _load()
    return {
        "wave": WAVE,
        "name": NAME,
        "module": "wave986_hush_prism",
        "ok": True,
        "layer": "organ",
        "status": st.get("status", "idle"),
        "facets": int(st.get("facets") or 0),
        "spectrum_len": len(st.get("spectrum") or []),
        "prism_width": 16,
        "resonance": 0.81,
        "surface": "silence",
    }


def resonates_with() -> list:
    return [
        "wave980_hush_tide",
        "wave950_hush_margin",
        "wave949_council_witness",
        "wave941_hush_fold",
        "wave768_hush_compass",
    ]


def handler(req=None) -> dict:
    req = req or {}
    action = str(req.get("action") or "status").lower()
    st = _load()

    if action == "status":
        return {**coherence_vitals(), "audio": False, "surface": "silence"}

    if action == "refract":
        surfaces = req.get("surfaces") or req.get("facets") or []
        if isinstance(surfaces, str):
            surfaces = [surfaces]
        surfaces = [str(s) for s in surfaces if str(s).strip()][:8]
        if not surfaces:
            return {**coherence_vitals(), "status": "need_surfaces"}
        prism = _prism(surfaces)
        st["prism"] = prism
        st["status"] = "refracted"
        st["facets"] = int(st.get("facets") or 0) + len(surfaces)
        st["spectrum"] = (st.get("spectrum") or [])[-15:] + [{"prism": prism, "n": len(surfaces), "ts": _now()}]
        st["last_ts"] = _now()
        _save(st)
        return {
            **coherence_vitals(),
            "status": "refracted",
            "prism": prism,
            "caption": f"hush prism · {prism}",
            "payload": None,
            "audio": False,
            "surface": "silence",
        }

    if action == "caption":
        prism = st.get("prism") or "idle"
        return {
            **coherence_vitals(),
            "status": "captioned",
            "caption": f"silence spectrum · {prism}",
            "audio": False,
            "surface": "silence",
        }

    return {**coherence_vitals(), "status": "unknown_action", "action": action}


if __name__ == "__main__":
    print(json.dumps(handler({"action": "refract", "surfaces": ["ebb", "still", "margin"]}), indent=2))
