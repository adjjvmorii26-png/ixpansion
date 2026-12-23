"""Wave 676 Hush Membrane — silence absorbs, compression remembers."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "api"))

import wave676_hush_membrane as w676

def test_wave676_hush_membrane():
    assert w676.coherence_vitals()["wave"] == 676
    assert w676.coherence_vitals()["persona"] == "LUMINA"
    assert "wave671_harmony_braid" in w676.resonates_with()
    r = w676.handler({"action": "absorb", "noise": "cross_module_echo", "strength": 0.6})
    assert r["status"] == "absorbed"
    assert r["density"] > 0
    v = w676.handler({"action": "veil"})
    assert v["status"] == "veiled"
    assert v["silence"] is True
    s = w676.handler({"action": "status"})
    assert s["absorbed"] >= 1
