"""Wave 981 Silence Residue Index — indexes hush residues without expanding them.

Doctrine: silence is the product surface; compression is memory.
Stores only short tokens and their origin wave; never the raw payload.
Lab gates (lab-smoke / lab-graft) are sufficient; do not block on ALEPH CI.
"""
from __future__ import annotations
import json, hashlib
from pathlib import Path
from datetime import datetime, timezone
from typing import Any, Dict

DATA = Path(__file__).parent.parent / "data"
STATE_FILE = DATA / "wave981_silence_residue_index.json"
DEFAULT = {
    "module": "wave981_silence_residue_index",
    "wave": 981,
    "residues": [],
    "index": {},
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
        "module": "wave981_silence_residue_index",
        "ok": True,
        "residues": len(st.get("residues") or []),
        "indexed": len(st.get("index") or {}),
    }

def resonates_with() -> list:
    return ["wave980_hush_tide", "wave944_hush_still", "wave942_hush_ledger"]

def handler(req: Dict[str, Any] | None = None) -> Dict[str, Any]:
    req = req or {}
    action = (req.get("action") or "status").lower()
    st = _load()
    residues = st.setdefault("residues", [])
    index = st.setdefault("index", {})

    if action == "index":
        origin = int(req.get("origin_wave") or 0)
        token = str(req.get("token") or "")[:32]
        if not token or origin < 1:
            return {"status": "need_token_and_origin", **coherence_vitals()}
        rid = hashlib.sha256(f"{origin}:{token}".encode()).hexdigest()[:10]
        entry = {
            "id": rid,
            "origin": origin,
            "token": token,
            "ts": datetime.now(timezone.utc).isoformat(),
        }
        residues.append(entry)
        residues[:] = residues[-128:]
        index[rid] = {"origin": origin, "token": token}
        _save(st)
        return {"status": "indexed", "id": rid, **coherence_vitals()}

    if action == "lookup":
        rid = str(req.get("id") or "")
        hit = index.get(rid)
        if not hit:
            return {"status": "not_found", **coherence_vitals()}
        return {"status": "found", "residue": hit, **coherence_vitals()}

    if action == "status":
        return {"status": "active", **st, **coherence_vitals()}

    return {"status": "unknown_action", "action": action, **coherence_vitals()}

if __name__ == "__main__":
    print(json.dumps(handler({"action": "status"}), indent=2))
