"""Wave 981 Hush Residue — compress residual triad pressure into durable silence tokens.

Doctrine: silence is the product surface; compression is memory.
Lab gates ≠ ALEPH CI. Additive, path-scoped.
"""
from __future__ import annotations
import json, hashlib
from pathlib import Path
from datetime import datetime, timezone
from typing import Any, Dict

DATA = Path(__file__).parent.parent / "data"
STATE_FILE = DATA / "wave981_hush_residue.json"
DEFAULT = {
    "module": "wave981_hush_residue",
    "wave": 981,
    "council": "lab_frontier",
    "persona": "HUSH",
    "tokens": [],
    "compressions": 0,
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
        "wave": 981, "module": "wave981_hush_residue", "ok": True,
        "persona": "HUSH", "tokens": len(st.get("tokens") or []),
        "compressions": st.get("compressions", 0),
    }

def resonates_with():
    return ["wave980_hush_tide", "wave942_hush_ledger", "wave672_root_archive"]

def handler(req=None):
    req = req or {}
    action = (req.get("action") or "status").lower()
    st = _load()
    tokens = st.setdefault("tokens", [])
    if action == "compress":
        gossip = float(req.get("gossip") or 0.5)
        forge = float(req.get("forge") or 0.5)
        time = float(req.get("time") or 0.5)
        residual = round((gossip + forge + time) / 3.0 * 0.42, 4)  # residual fraction
        if residual < 0.05:
            return {"status": "too_quiet", **coherence_vitals()}
        tid = hashlib.sha256(f"{residual}:{datetime.now(timezone.utc).isoformat()}".encode()).hexdigest()[:12]
        tokens.append({
            "id": tid, "residual": residual,
            "source": "triad_pressure",
            "ts": datetime.now(timezone.utc).isoformat(),
        })
        tokens[:] = tokens[-64:]
        st["compressions"] = st.get("compressions", 0) + 1
        _save(st)
        return {"status": "compressed", "token": tokens[-1], **coherence_vitals()}
    if action == "query":
        q = str(req.get("id") or "")[:12]
        matches = [t for t in tokens if q in t.get("id", "")] if q else tokens[-5:]
        return {"status": "queried", "matches": matches[:5], **coherence_vitals()}
    if action == "status":
        return {"status": "active", **st, **coherence_vitals()}
    return {"status": "unknown_action", "action": action, **coherence_vitals()}

if __name__ == "__main__":
    print(json.dumps(handler({"action": "status"}), indent=2))
