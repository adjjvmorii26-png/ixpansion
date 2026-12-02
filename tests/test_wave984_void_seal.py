"""Small regression for wave984 void_seal organ."""
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from api.wave984_void_seal import handler, coherence_vitals

def test_status_and_void():
    v = coherence_vitals()
    assert v["wave"] == 984
    assert v["ok"] is True
    r = handler({"action": "status"})
    assert r["status"] == "active"
    s = handler({"action": "void", "note": "no merge today", "duration": 2.5})
    assert s["status"] == "sealed"
    assert "seal" in s
    assert s["seal"]["duration"] == 2.5
    q = handler({"action": "query", "id": s["seal"]["id"][:4]})
    assert q["status"] == "queried"
    assert len(q["matches"]) >= 1

if __name__ == "__main__":
    test_status_and_void()
    print("ok")
