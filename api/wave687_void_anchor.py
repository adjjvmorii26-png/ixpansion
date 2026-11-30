"""Wave 687 Void Anchor — silence becomes a fixed reference point.

Never-before: deliberate absence is compressed into a durable anchor token.
Later organs orient against the anchor without replaying the silence.
What is withheld is the surface; what remains is memory.
Lab gate ≠ ALEPH CI.
"""
from __future__ import annotations
import hashlib, json
from datetime import datetime, timezone
from pathlib import Path

DATA = Path(__file__).parent.parent / "data"
STATE_FILE = DATA / "wave687_void_anchor.json"
DEFAULT = {
    "module": "wave687_void_anchor",
    "wave": 687,
    "anchors": [],
    "active": None,
    "depth": 0,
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

def _anchor_token(note: str, depth: int) -> str:
    raw = (note or "void").strip()[:80]
    digest = hashlib.sha256(f"{raw}:{depth}".encode()).hexdigest()[:8]
    return f"void:{depth}:{digest}"

def coherence_vitals():
    st = _load()
    return {
        "wave": 687,
        "module": "wave687_void_anchor",
        "ok": True,
        "anchors": len(st.get("anchors") or []),
        "has_active": bool(st.get("active")),
        "depth": int(st.get("depth") or 0),
    }

def resonates_with():
    return [
        "wave681_hush_membrane",
        "wave683_void_meter",
        "wave686_dual_track_sentinel",
        "wave672_root_archive",
    ]

def handler(req=None):
    req = req or {}
    action = (req.get("action") or "status").lower()
    st = _load()
    anchors = st.setdefault("anchors", [])
    if action == "drop":
        note = str(req.get("note") or req.get("reason") or "")[:120]
        st["depth"] = int(st.get("depth") or 0) + 1
        token = _anchor_token(note, st["depth"])
        rec = {
            "token": token,
            "note": note,
            "depth": st["depth"],
            "ts": datetime.now(timezone.utc).isoformat(),
        }
        anchors.append(rec)
        anchors[:] = anchors[-32:]
        st["active"] = rec
        _save(st)
        return {"status": "anchored", "anchor": rec, **coherence_vitals()}
    if action == "orient":
        active = st.get("active")
        if not active:
            return {"status": "no_anchor", **coherence_vitals()}
        delta = int(req.get("delta") or 0)
        return {
            "status": "oriented",
            "anchor": active["token"],
            "depth": active["depth"],
            "delta": delta,
            "bearing": "void" if delta == 0 else ("out" if delta > 0 else "in"),
            **coherence_vitals(),
        }
    if action == "lift":
        if not st.get("active"):
            return {"status": "already_clear", **coherence_vitals()}
        st["active"] = None
        _save(st)
        return {"status": "lifted", **coherence_vitals()}
    if action == "status":
        return {"status": "active", **st, **coherence_vitals()}
    return {"status": "unknown_action", "action": action, **coherence_vitals()}

if __name__ == "__main__":
    print(json.dumps(handler({"action": "status"}), indent=2))
