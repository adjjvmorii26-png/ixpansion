"""Wave 981 — Silence Anchor

Anchors the product surface of silence into a compressed, read-only memory point.
Reads hush_tide (980) phase without replaying it. Compression is memory.
Lab organ only. Lab gates ≠ ALEPH CI. Silence is the product surface.
"""
from __future__ import annotations
import json, hashlib
from pathlib import Path
from datetime import datetime, timezone
from typing import Any, Dict

DATA = Path(__file__).parent.parent / "data"
STATE_FILE = DATA / "wave981_silence_anchor.json"
DEFAULT = {
    "module": "wave981_silence_anchor",
    "wave": 981,
    "anchors": [],
    "compressions": 0,
    "last_hush": None,
}

def _load():
    if STATE_FILE.exists():
        try: return json.loads(STATE_FILE.read_text())
        except Exception: pass
    return dict(DEFAULT)

def _save(st):
    DATA.mkdir(parents=True, exist_ok=True)
    try:
        tmp = STATE_FILE.with_suffix(".tmp")
        tmp.write_text(json.dumps(st, indent=2) + "\n")
        tmp.replace(STATE_FILE)
    except OSError:
        try: STATE_FILE.write_text(json.dumps(st, indent=2) + "\n")
        except OSError: pass

def coherence_vitals():
    st = _load()
    return {
        "wave": 981,
        "module": "wave981_silence_anchor",
        "ok": True,
        "anchors": len(st.get("anchors") or []),
        "compressions": st.get("compressions", 0),
        "product_surface": "silence",
    }

def resonates_with():
    return ["wave980_hush_tide", "wave950_hush_margin", "wave942_hush_ledger", "wave671_harmony_braid"]

def handler(req=None):
    req = req or {}
    action = (req.get("action") or "status").lower()
    st = _load()
    anchors = st.setdefault("anchors", [])
    if action == "anchor":
        # Observe-only: compress a provided hush score or phase into a digest
        score = float(req.get("hush_score") or 0.5)
        phase = str(req.get("phase") or "STILL")[:16]
        payload = f"{score:.4f}:{phase}"
        digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
        entry = {
            "id": digest,
            "hush_score": round(score, 4),
            "phase": phase,
            "ts": datetime.now(timezone.utc).isoformat(),
        }
        anchors.append(entry)
        anchors[:] = anchors[-16:]
        st["compressions"] = st.get("compressions", 0) + 1
        st["last_hush"] = entry
        _save(st)
        return {"status": "anchored", "anchor": entry, **coherence_vitals()}
    if action == "status":
        return {"status": "active", **st, **coherence_vitals()}
    return {"status": "unknown_action", "action": action, **coherence_vitals()}

if __name__ == "__main__":
    print(json.dumps(handler({"action": "status"}), indent=2))
