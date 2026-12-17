"""Wave 986 Residue Lattice — compressed silence intervals become living memory nodes.

Novel frontier after still_membrane. Silence residue from prior pressure is lattice-compressed into durable seals. Compression is memory. Silence remains the product surface.
Lab gates only; never blocks ALEPH CI.
"""
from __future__ import annotations
import json, hashlib
from pathlib import Path
from datetime import datetime, timezone

DATA = Path(__file__).parent.parent / "data"
STATE_FILE = DATA / "wave986_residue_lattice.json"
DEFAULT = {
    "module": "wave986_residue_lattice",
    "wave": 986,
    "council": "session_22_residue",
    "persona": "HUSH",
    "nodes": [],
    "seals": [],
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
        "wave": 986, "module": "wave986_residue_lattice", "ok": True,
        "persona": "HUSH", "nodes": len(st.get("nodes") or []),
        "seals": len(st.get("seals") or []), "compression": st.get("compression_ratio", 1.0),
    }

def resonates_with():
    return ["wave985_still_membrane", "wave671_harmony_braid", "wave675_consensus_bloom", "wave672_root_archive"]

def handler(req=None):
    req = req or {}
    action = (req.get("action") or "status").lower()
    st = _load()
    nodes = st.setdefault("nodes", [])
    seals = st.setdefault("seals", [])
    if action == "deposit":
        residue = str(req.get("residue") or req.get("silence") or "")[:256]
        if not residue:
            return {"status": "empty", **coherence_vitals()}
        nid = hashlib.sha256(residue.encode()).hexdigest()[:10]
        nodes.append({
            "id": nid, "raw": residue, "len": len(residue),
            "ts": datetime.now(timezone.utc).isoformat(),
        })
        nodes[:] = nodes[-48:]
        _save(st)
        return {"status": "deposited", "id": nid, **coherence_vitals()}
    if action == "compress":
        if len(nodes) < 1:
            return {"status": "no_residue", **coherence_vitals()}
        batch = nodes[-4:]
        joined = "|".join(n["raw"][:32] for n in batch)
        seal = hashlib.sha256(joined.encode()).hexdigest()[:8]
        ratio = round(len(seal) / max(1, sum(n["len"] for n in batch)), 4)
        seals.append({
            "seal": seal, "from": [n["id"] for n in batch],
            "ratio": ratio, "ts": datetime.now(timezone.utc).isoformat(),
        })
        seals[:] = seals[-32:]
        used = {n["id"] for n in batch}
        nodes[:] = [n for n in nodes if n["id"] not in used]
        st["compression_ratio"] = ratio
        _save(st)
        return {"status": "compressed", "seal": seal, "ratio": ratio, **coherence_vitals()}
    if action == "status":
        return {"status": "active", **st, **coherence_vitals()}
    return {"status": "unknown_action", "action": action, **coherence_vitals()}

if __name__ == "__main__":
    print(json.dumps(handler({"action": "status"}), indent=2))
