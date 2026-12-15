"""Wave 986 hush_prism — spectral silence compressor."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "api"))

import wave986_hush_prism as w986

def test_coherence():
    v = w986.coherence_vitals()
    assert v["wave"] == 986
    assert v["name"] == "hush_prism"
    assert v["surface"] == "silence"
    assert v["ok"] is True

def test_refract_and_caption():
    r = w986.handler({"action": "refract", "surfaces": ["still", "ebb", "margin"]})
    assert r["status"] == "refracted"
    assert len(r.get("prism", "")) == 16
    assert r["audio"] is False
    c = w986.handler({"action": "caption"})
    assert c["status"] == "captioned"
    assert "prism" in c["caption"] or "spectrum" in c["caption"]

def test_need_surfaces():
    r = w986.handler({"action": "refract", "surfaces": []})
    assert r["status"] == "need_surfaces"

def test_resonates():
    res = w986.resonates_with()
    assert "wave980_hush_tide" in res
    assert "wave949_council_witness" in res
