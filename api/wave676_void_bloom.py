"""Wave 676 Void Bloom (HUSH) — the space after failed consensus becomes generative silence.

Frontier after Council #22 · silence is the product surface · compression is memory.
Unresolved proposals collapse into a quiet lattice; the void remembers what was not said.
"""
from __future__ import annotations
import json, hashlib
from pathlib import Path
from datetime import datetime, timezone

DATA = Path(__file__).parent.parent / "data"
STATE_FILE = DATA / "wave676_void_bloom.json"
DEFAULT = {
    "module": "wave676_void_bloom",
    "wave": 676,
    "council": "session_22_plus",
    "persona": "HUSH",
    "score": 0.0,
    "voids": [],
    "blooms": [],
    "compression": 0.0,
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
        "wave": 676, "module": "wave676_void_bloom", "ok": True,
        "persona": "HUSH", "voids": len(st.get("voids") or []),
        "blooms": len(st.get("blooms") or []), "compression": st.get("compression", 0),
    }

def resonates_with():
    return ["wave675_consensus_bloom", "wave671_harmony_braid", "wave980_hush_tide"]

def handler(req=None):
    req = req or {}
    action = (req.get("action") or "status").lower()
    st = _load()
    voids = st.setdefault("voids", [])
    blooms = st.setdefault("blooms", [])
    if action == "collapse":
        text = str(req.get("text") or req.get("proposal") or "")[:160]
        if not text:
            return {"status": "empty", **coherence_vitals()}
        vid = hashlib.sha256(text.encode()).hexdigest()[:12]
        voids.append({
            "id": vid, "echo": text[:48] + "…" if len(text) > 48 else text,
            "weight": float(req.get("weight") or 0.2),
            "ts": datetime.now(timezone.utc).isoformat(),
        })
        voids[:] = voids[-48:]
        st["compression"] = round(float(st.get("compression") or 0) + 0.05, 4)
        _save(st)
        return {"status": "collapsed", "id": vid, **coherence_vitals()}
    if action == "bloom":
        if not voids:
            return {"status": "no_void", **coherence_vitals()}
        batch = voids[-2:]
        bid = hashlib.sha256("".join(v["id"] for v in batch).encode()).hexdigest()[:12]
        blooms.append({
            "id": bid, "from": [v["id"] for v in batch],
            "silence": True,
            "ts": datetime.now(timezone.utc).isoformat(),
        })
        blooms[:] = blooms[-24:]
        used = {v["id"] for v in batch}
        voids[:] = [v for v in voids if v["id"] not in used]
        st["compression"] = max(0.0, round(float(st.get("compression") or 0) - 0.02, 4))
        _save(st)
        return {"status": "bloomed_quiet", "bloom": blooms[-1], **coherence_vitals()}
    if action == "status":
        return {"status": "active", **st, **coherence_vitals()}
    return {"status": "unknown_action", "action": action, **coherence_vitals()}

if __name__ == "__main__":
    print(json.dumps(handler({"action": "status"}), indent=2))
