"""Lab test for Wave 981 Silence Surface."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "api"))

import wave981_silence_surface as w981

def test_silence_surface_contract():
    vitals = w981.coherence_vitals()
    assert vitals["wave"] == 981
    assert vitals["persona"] == "HUSH"
    assert vitals["ok"] is True
    assert "wave941_hush_fold" in w981.resonates_with()

def test_fold_and_surface():
    r = w981.handler({"action": "fold", "residual": "lab residual signal for compression"})
    assert r["status"] == "folded"
    assert r["surface_quiet"] is True
    s = w981.handler({"action": "surface"})
    assert s["status"] == "quiet"
    assert s["message"] == ""
