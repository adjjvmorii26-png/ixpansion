"""Wave 981 Silence Compressor (HUSH) — compresses recent noise into silence charges.

Frontier organ after hush_tide (980). Doctrine: silence is the product surface;
compression is memory. Lab-gated; does not touch ALEPH full CI.
"""
from __future__ import annotations
import json, hashlib
from pathlib import Path
from datetime import datetime, timezone

DATA = Path(__file__).parent.parent / "data"
STATE_FILE = DATA / "wave981_silence_compressor.json"
DEFAULT = {
    "module": "wave981_silence_compressor",
    "wave": 981,
    "council": "lab_frontier",
    "persona": "HUSH",
    "score": 0.0,
    "charges": [],
    "noise_log": [],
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
        "wave": 981, "module": "wave981_silence_compressor", "ok": True,
        "persona": "HUSH", "charges": len(st.get("charges") or []),
        "noise": len(st.get("noise_log") or []), "ratio": st.get("compression_ratio", 1.0),
    }

def resonates_with():
    return ["wave980_hush_tide", "wave950_hush_margin", "wave672_root_archive"]

def handler(req=None):
    req = req or {}
    action = (req.get("action") or "status").lower()
    st = _load()
    charges = st.setdefault("charges", [])
    noise = st.setdefault("noise_log", [])
    if action == "ingest":
        fragment = str(req.get("fragment") or req.get("noise") or "")[:200]
        if not fragment:
            return {"status": "empty", **coherence_vitals()}
        nid = hashlib.sha256(fragment.encode()).hexdigest()[:10]
        noise.append({"id": nid, "len": len(fragment), "ts": datetime.now(timezone.utc).isoformat()})
        noise[:] = noise[-128:]
        _save(st)
        return {"status": "ingested", "id": nid, **coherence_vitals()}
    if action == "compress":
        if len(noise) < 2:
            return {"status": "insufficient", **coherence_vitals()}
        batch = noise[-8:]
        total_len = sum(n.get("len", 0) for n in batch)
        compressed = max(1, total_len // 4)  # simple ratio
        cid = hashlib.sha256("".join(n["id"] for n in batch).encode()).hexdigest()[:12]
        charge = {
            "id": cid, "source_n": len(batch), "original": total_len,
            "compressed": compressed, "ratio": round(total_len / max(1, compressed), 2),
            "ts": datetime.now(timezone.utc).isoformat(),
        }
        charges.append(charge)
        charges[:] = charges[-32:]
        used = {n["id"] for n in batch}
        noise[:] = [n for n in noise if n["id"] not in used]
        st["compression_ratio"] = round(sum(c["ratio"] for c in charges[-5:]) / max(1, len(charges[-5:])), 2)
        _save(st)
        return {"status": "compressed", "charge": charge, **coherence_vitals()}
    if action == "status":
        return {"status": "active", **st, **coherence_vitals()}
    return {"status": "unknown_action", "action": action, **coherence_vitals()}

if __name__ == "__main__":
    print(json.dumps(handler({"action": "status"}), indent=2))
