"""Wave 982 Quiet Archive — compression is memory.

Lab organ. Silence is the product surface. Stores only what survives
compression; everything else becomes absence. Lab gates ≠ ALEPH CI.
"""
from __future__ import annotations
import json, hashlib
from pathlib import Path
from datetime import datetime, timezone

DATA = Path(__file__).parent.parent / "data"
STATE_FILE = DATA / "wave982_quiet_archive.json"
DEFAULT = {
    "module": "wave982_quiet_archive",
    "wave": 982,
    "council": "lab_frontier",
    "persona": "HUSH",
    "entries": [],
    "absences": 0,
    "compression_ratio": 1.0,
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
        "wave": 982, "module": "wave982_quiet_archive", "ok": True,
        "persona": "HUSH", "entries": len(st.get("entries") or []),
        "absences": st.get("absences", 0),
        "compression_ratio": st.get("compression_ratio", 1.0),
    }

def resonates_with():
    return ["wave980_hush_tide", "wave949_council_witness", "wave671_harmony_braid"]

def handler(req=None):
    req = req or {}
    action = (req.get("action") or "status").lower()
    st = _load()
    entries = st.setdefault("entries", [])
    if action == "compress":
        text = str(req.get("text") or req.get("payload") or "")[:256]
        if not text:
            st["absences"] = int(st.get("absences") or 0) + 1
            _save(st)
            return {"status": "absent", "note": "silence kept", **coherence_vitals()}
        # keep only first 32 chars + hash of rest — compression is memory
        kept = text[:32]
        rest = text[32:]
        digest = hashlib.sha256(rest.encode()).hexdigest()[:8] if rest else ""
        eid = hashlib.sha256(text.encode()).hexdigest()[:10]
        entries.append({
            "id": eid, "kept": kept, "digest": digest,
            "orig_len": len(text), "ts": datetime.now(timezone.utc).isoformat(),
        })
        entries[:] = entries[-48:]
        st["compression_ratio"] = round(len(kept) / max(len(text), 1), 4)
        _save(st)
        return {"status": "compressed", "id": eid, "kept": kept, **coherence_vitals()}
    if action == "recall":
        eid = str(req.get("id") or "")
        for e in reversed(entries):
            if e["id"] == eid:
                return {"status": "recalled", "entry": e, **coherence_vitals()}
        return {"status": "absent", **coherence_vitals()}
    if action == "status":
        return {"status": "quiet", **st, **coherence_vitals()}
    return {"status": "unknown_action", "action": action, **coherence_vitals()}

if __name__ == "__main__":
    print(json.dumps(handler({"action": "status"}), indent=2))
