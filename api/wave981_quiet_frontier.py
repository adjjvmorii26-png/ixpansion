"""Wave 981 Quiet Frontier — the edge that prefers hush.

Lab organ. Silence is the product surface; compression is memory.
Measures how far the current frontier sits from the last loud pulse
and compresses that distance into a quiet index. Lab gates only;
never touches ALEPH CI.
"""
from __future__ import annotations
import json, hashlib
from pathlib import Path
from datetime import datetime, timezone
from typing import Any, Dict

DATA = Path(__file__).parent.parent / "data"
STATE_FILE = DATA / "wave981_quiet_frontier.json"
DEFAULT = {
    "module": "wave981_quiet_frontier",
    "wave": 981,
    "lab": True,
    "aleph_ci": False,
    "last_loud": 980,
    "quiet_index": 1.0,
    "pulses": [],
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

def coherence_vitals() -> Dict[str, Any]:
    st = _load()
    return {
        "wave": 981,
        "module": "wave981_quiet_frontier",
        "ok": True,
        "lab": True,
        "aleph_ci": False,
        "quiet_index": st.get("quiet_index", 1.0),
        "pulses": len(st.get("pulses") or []),
        "product_surface": "silence",
    }

def resonates_with() -> list:
    return ["wave980_hush_tide", "wave681_hush_membrane", "wave671_harmony_braid"]

def handler(req: Dict[str, Any] | None = None) -> Dict[str, Any]:
    req = req or {}
    action = (req.get("action") or "status").lower()
    st = _load()
    pulses = st.setdefault("pulses", [])
    if action == "pulse":
        loudness = float(req.get("loudness") or 0.2)
        note = str(req.get("note") or "")[:80]
        pid = hashlib.sha256(f"{note}:{loudness}".encode()).hexdigest()[:10]
        pulses.append({
            "id": pid,
            "loudness": round(loudness, 4),
            "note": note,
            "ts": datetime.now(timezone.utc).isoformat(),
        })
        pulses[:] = pulses[-32:]
        # compression is memory: quiet_index rises as recent loudness falls
        recent = sum(p.get("loudness", 0) for p in pulses[-5:]) / max(1, min(5, len(pulses)))
        st["quiet_index"] = round(max(0.0, 1.0 - recent), 4)
        st["last_loud"] = 981 if loudness > 0.5 else st.get("last_loud", 980)
        _save(st)
        return {"status": "pulsed", "id": pid, "quiet_index": st["quiet_index"], **coherence_vitals()}
    if action == "status":
        return {"status": "active", **st, **coherence_vitals()}
    if action == "compress":
        # explicit compression: fold pulses into a single hush token
        if not pulses:
            return {"status": "nothing_to_compress", **coherence_vitals()}
        token = hashlib.sha256(json.dumps(pulses[-8:], sort_keys=True).encode()).hexdigest()[:16]
        st["hush_token"] = token
        st["pulses"] = []
        st["quiet_index"] = 1.0
        _save(st)
        return {"status": "compressed", "hush_token": token, **coherence_vitals()}
    return {"status": "unknown_action", "action": action, **coherence_vitals()}

if __name__ == "__main__":
    print(json.dumps(handler({"action": "status"}), indent=2))
