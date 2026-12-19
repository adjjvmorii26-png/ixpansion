"""Wave 987 Quiet Lattice (HUSH) — silence events compress into a living lattice.

Frontier organ. Silence is the product surface.
Sequences of quiet intervals are compressed into short lattice seals that become durable memory.
"""
from __future__ import annotations
import json, hashlib
from pathlib import Path
from datetime import datetime, timezone

DATA = Path(__file__).parent.parent / "data"
STATE_FILE = DATA / "wave987_quiet_lattice.json"
DEFAULT = {
    "module": "wave987_quiet_lattice",
    "wave": 987,
    "council": "lab_frontier",
    "persona": "HUSH",
    "score": 0.0,
    "intervals": [],
    "seals": [],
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
        "wave": 987, "module": "wave987_quiet_lattice", "ok": True,
        "persona": "HUSH", "intervals": len(st.get("intervals") or []),
        "seals": len(st.get("seals") or []), "compression": st.get("compression", 0.0),
    }

def resonates_with():
    return ["wave986_residue_lattice", "wave980_hush_tide", "wave675_consensus_bloom", "wave672_root_archive"]

def handler(req=None):
    req = req or {}
    action = (req.get("action") or "status").lower()
    st = _load()
    intervals = st.setdefault("intervals", [])
    seals = st.setdefault("seals", [])
    if action == "quiet":
        duration = float(req.get("duration") or 1.0)
        quality = float(req.get("quality") or 0.8)
        if duration <= 0:
            return {"status": "invalid_duration", **coherence_vitals()}
        iid = hashlib.sha256(f"{duration}:{quality}:{len(intervals)}".encode()).hexdigest()[:10]
        intervals.append({
            "id": iid, "duration": round(duration, 3), "quality": round(quality, 3),
            "ts": datetime.now(timezone.utc).isoformat(),
        })
        intervals[:] = intervals[-96:]
        _save(st)
        return {"status": "quieted", "id": iid, **coherence_vitals()}
    if action == "compress":
        if len(intervals) < 2:
            return {"status": "need_more_quiet", **coherence_vitals()}
        batch = intervals[-4:]
        raw = ":".join(f"{i['duration']:.2f}x{i['quality']:.2f}" for i in batch)
        seal = hashlib.sha256(raw.encode()).hexdigest()[:8]
        compressed = round(sum(i["duration"] * i["quality"] for i in batch) / max(len(batch), 1), 4)
        seals.append({
            "seal": seal, "n": len(batch), "compressed": compressed,
            "ts": datetime.now(timezone.utc).isoformat(),
        })
        seals[:] = seals[-32:]
        st["compression"] = round(0.7 * float(st.get("compression") or 0) + 0.3 * compressed, 4)
        used = {i["id"] for i in batch}
        intervals[:] = [i for i in intervals if i["id"] not in used]
        _save(st)
        return {"status": "compressed", "seal": seal, "compressed": compressed, **coherence_vitals()}
    if action == "status":
        return {"status": "active", **st, **coherence_vitals()}
    return {"status": "unknown_action", "action": action, **coherence_vitals()}

if __name__ == "__main__":
    print(json.dumps(handler({"action": "status"}), indent=2))
