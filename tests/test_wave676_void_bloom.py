"""Wave 676 Void Bloom — silence as generative surface."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "api"))

import wave676_void_bloom as w676

def test_676_void_bloom():
    assert w676.coherence_vitals()["wave"] == 676
    assert w676.coherence_vitals()["persona"] == "HUSH"
    c = w676.handler({"action": "collapse", "text": "unresolved_horizon", "weight": 0.3})
    assert c["status"] == "collapsed"
    r = w676.handler({"action": "bloom"})
    assert r["status"] == "bloomed_quiet"
    assert "silence" in r.get("bloom", {})
