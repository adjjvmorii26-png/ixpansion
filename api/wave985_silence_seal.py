"""Wave 985 Silence Seal — compressed hush as verifiable memory.

Doctrine: silence is the product surface; compression is memory.
Records intervals of deliberate quiet and seals them into short
hashes so the organism can remember absence without replaying noise.
"""
from __future__ import annotations
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict

DATA = Path(__file__).parent.parent / "data"
STATE_FILE = DATA / "wave985_silence_seal.json"
DEFAULT = {
    "module": "wave985_silence_seal",
    "wave": 985,
    "seals": [],
    "total_quiet_ms": 0,
}

def _load() -> Dict[str, Any]:
    if STATE_FILE.exists():
        try:
            return json.loads(STATE_FILE.read_text())
        except Exception:
            pass
    return dict(DEFAULT)

def _save(st: Dict[str, Any]) -> None:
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

def _seal(duration_ms: int, note: str) -> str:
    payload = f"{duration_ms}:{note}:{datetime.now(timezone.utc).isoformat()}"
    return hashlib.sha256(payload.encode()).hexdigest()[:8]

def handler(req: Dict[str, Any] | None = None) -> Dict[str, Any]:
    req = req or {}
    action = (req.get("action") or "status").lower()
    st = _load()
    seals = st.setdefault("seals", [])
    if action == "quiet":
        duration = int(req.get("duration_ms") or 0)
        note = str(req.get("note") or "hush")[:64]
        if duration <= 0:
            return {"status": "need_duration", **coherence_vitals()}
        seal = _seal(duration, note)
        seals.append({
            "seal": seal,
            "duration_ms": duration,
            "note": note,
            "ts": datetime.now(timezone.utc).isoformat(),
        })
        seals[:] = seals[-32:]
        st["total_quiet_ms"] = int(st.get("total_quiet_ms") or 0) + duration
        _save(st)
        return {"status": "sealed", "seal": seal, **coherence_vitals()}
    if action == "status":
        return {"status": "active", **st, **coherence_vitals()}
    return {"status": "unknown_action", "action": action, **coherence_vitals()}

def coherence_vitals() -> Dict[str, Any]:
    st = _load()
    return {
        "wave": 985,
        "module": "wave985_silence_seal",
        "ok": True,
        "seals": len(st.get("seals") or []),
        "total_quiet_ms": st.get("total_quiet_ms", 0),
        "product_surface": "hush",
    }

def resonates_with() -> list:
    return ["wave980_hush_tide", "wave671_harmony_braid", "wave672_root_archive"]

if __name__ == "__main__":
    print(json.dumps(handler({"action": "status"}), indent=2))
