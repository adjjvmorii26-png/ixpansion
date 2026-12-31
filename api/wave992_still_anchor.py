"""Wave 992 Still Anchor — compresses the day's silence residue into a non-replayable living witness.

Doctrine: silence is the product surface. Compression is memory. Lab gates ≠ ALEPH CI.
The anchor holds charge without emitting. It does not replay; it only attests presence of absence.
"""
from __future__ import annotations
import json, hashlib
from pathlib import Path
from datetime import datetime, timezone

DATA = Path(__file__).parent.parent / "data"
STATE_FILE = DATA / "wave992_still_anchor.json"
DEFAULT = {
    "module": "wave992_still_anchor",
    "wave": 992,
    "anchors": [],
    "charge": 0.0,
    "last_attested": None,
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
        "wave": 992, "module": "wave992_still_anchor", "ok": True,
        "anchors": len(st.get("anchors") or []),
        "charge": round(float(st.get("charge") or 0), 4),
        "last_attested": st.get("last_attested"),
    }

def resonates_with():
    return ["wave980_hush_tide", "wave991_daily_hush_anchor", "wave672_root_archive", "wave674_dawn_ledger"]

def handler(req=None):
    req = req or {}
    action = (req.get("action") or "status").lower()
    st = _load()
    anchors = st.setdefault("anchors", [])
    if action == "anchor":
        note = str(req.get("note") or "daily_silence")[:96]
        weight = float(req.get("weight") or 0.4)
        aid = hashlib.sha256(f"{note}:{datetime.now(timezone.utc).isoformat()}".encode()).hexdigest()[:12]
        anchors.append({
            "id": aid, "note": note, "weight": weight,
            "ts": datetime.now(timezone.utc).isoformat(),
        })
        anchors[:] = anchors[-16:]
        st["charge"] = round(float(st.get("charge") or 0) + weight * 0.3, 4)
        st["last_attested"] = anchors[-1]["ts"]
        _save(st)
        return {"status": "anchored", "id": aid, "charge": st["charge"], **coherence_vitals()}
    if action == "attest":
        if not anchors:
            return {"status": "empty", **coherence_vitals()}
        # non-replay: only return compressed presence, never the notes
        presence = {
            "count": len(anchors),
            "charge": st["charge"],
            "latest_id": anchors[-1]["id"],
            "ts": anchors[-1]["ts"],
        }
        return {"status": "attested", "presence": presence, **coherence_vitals()}
    if action == "status":
        return {"status": "still", **coherence_vitals()}
    return {"status": "unknown_action", "action": action, **coherence_vitals()}

if __name__ == "__main__":
    print(json.dumps(handler({"action": "status"}), indent=2))
