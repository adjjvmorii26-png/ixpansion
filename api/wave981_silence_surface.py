"""Wave 981 Silence Surface — hush is the product surface; compression is memory.

Lab-track organ. Does not touch ALEPH CI gates.
Silence folds residual signal into dense memory; the surface stays quiet.
"""
from __future__ import annotations
import json, hashlib
from pathlib import Path
from datetime import datetime, timezone

DATA = Path(__file__).parent.parent / "data"
STATE_FILE = DATA / "wave981_silence_surface.json"
DEFAULT = {
    "module": "wave981_silence_surface",
    "wave": 981,
    "council": "lab_frontier",
    "persona": "HUSH",
    "folds": [],
    "surface_quiet": True,
    "memory_density": 0.0,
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
        "wave": 981, "module": "wave981_silence_surface", "ok": True,
        "persona": "HUSH", "folds": len(st.get("folds") or []),
        "surface_quiet": st.get("surface_quiet", True),
        "memory_density": st.get("memory_density", 0.0),
    }

def resonates_with():
    return ["wave941_hush_fold", "wave942_hush_ledger", "wave980_hush_tide"]

def handler(req=None):
    req = req or {}
    action = (req.get("action") or "status").lower()
    st = _load()
    folds = st.setdefault("folds", [])
    if action == "fold":
        residual = str(req.get("residual") or "")[:256]
        if not residual:
            return {"status": "empty", **coherence_vitals()}
        fid = hashlib.sha256(residual.encode()).hexdigest()[:12]
        density = round(len(residual) / 256.0, 4)
        folds.append({
            "id": fid, "density": density,
            "ts": datetime.now(timezone.utc).isoformat(),
        })
        folds[:] = folds[-32:]
        st["memory_density"] = round(sum(f["density"] for f in folds) / max(len(folds), 1), 4)
        st["surface_quiet"] = True
        _save(st)
        return {"status": "folded", "id": fid, "density": density, **coherence_vitals()}
    if action == "surface":
        return {"status": "quiet", "message": "", **coherence_vitals()}
    if action == "status":
        return {"status": "active", **st, **coherence_vitals()}
    return {"status": "unknown_action", "action": action, **coherence_vitals()}

if __name__ == "__main__":
    print(json.dumps(handler({"action": "status"}), indent=2))
