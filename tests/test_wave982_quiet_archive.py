"""Wave 982 Quiet Archive — lab organ test."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "api"))

import wave982_quiet_archive as w

def test_compress_and_vitals():
    assert w.coherence_vitals()["wave"] == 982
    r = w.handler({"action": "compress", "text": "silence is the product surface and compression is memory"})
    assert r["status"] == "compressed"
    assert len(r.get("kept", "")) <= 32
    assert w.coherence_vitals()["entries"] >= 1

def test_empty_is_absence():
    r = w.handler({"action": "compress", "text": ""})
    assert r["status"] == "absent"
    assert "wave980_hush_tide" in w.resonates_with()
