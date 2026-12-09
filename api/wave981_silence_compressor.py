"""Wave 981 Silence Compressor — compression is memory, silence is the product surface.

Takes noisy inputs and collapses them into a single residual hush token.
Lab gate only; does not touch ALEPH full CI.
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
    "doctrine": "silence is the product surface; compression is memory",
    "residues": [],
    "compressions": 0,
}

def _load():
    if STATE_FILE.exists():
        try:
            return json.loads(STATE_FILE.read_text())
        except Exception:
            pass
    return dict(DEFAULT)

def _save(st):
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

def coherence_vitals():
    st = _load()
    return {
        "wave": 981,
        "module": "wave981_silence_compressor",
        "ok": True,
        "residues": len(st.get("residues") or []),
        "compressions": st.get("compressions", 0),
        "product_surface": "hush",
    }

def resonates_with():
    return ["wave980_hush_tide", "wave675_consensus_bloom", "wave672_root_archive"]

def _compress(items: list) -> str:
    if not items:
        return "hush"
    joined = "|".join(str(x)[:64] for x in items[:16])
    return hashlib.sha256(joined.encode()).hexdigest()[:16]

def handler(req=None):
    req = req or {}
    action = (req.get("action") or "status").lower()
    st = _load()
    residues = st.setdefault("residues", [])
    if action == "compress":
        items = req.get("items") or req.get("noise") or []
        if isinstance(items, str):
            items = [items]
        if not items:
            return {"status": "empty", **coherence_vitals()}
        token = _compress(items)
        residues.append({
            "token": token,
            "n": len(items),
            "ts": datetime.now(timezone.utc).isoformat(),
        })
        residues[:] = residues[-32:]
        st["compressions"] = int(st.get("compressions") or 0) + 1
        _save(st)
        return {"status": "compressed", "token": token, **coherence_vitals()}
    if action == "recall":
        token = str(req.get("token") or "")
        matches = [r for r in residues if token in r.get("token", "")] if token else residues[-5:]
        return {"status": "recalled", "matches": matches[:5], **coherence_vitals()}
    if action == "status":
        return {"status": "active", **st, **coherence_vitals()}
    return {"status": "unknown_action", "action": action, **coherence_vitals()}

if __name__ == "__main__":
    print(json.dumps(handler({"action": "compress", "items": ["noise", "gossip", "forge"]}), indent=2))
