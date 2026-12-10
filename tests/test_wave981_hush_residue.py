"""Wave 981 Hush Residue — lab frontier test."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "api"))

import wave981_hush_residue as w981

def test_981_compress_and_vitals():
    assert w981.coherence_vitals()["wave"] == 981
    assert w981.coherence_vitals()["persona"] == "HUSH"
    r = w981.handler({"action": "compress", "gossip": 0.6, "forge": 0.5, "time": 0.7})
    assert r["status"] == "compressed"
    assert "token" in r
    q = w981.handler({"action": "query", "id": r["token"]["id"][:6]})
    assert q["status"] == "queried"
    assert len(q.get("matches", [])) >= 1
