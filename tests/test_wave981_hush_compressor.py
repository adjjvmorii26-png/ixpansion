"""Wave 981 Hush Compressor — lab organ test.

Compression is memory. Silence is the product surface.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "api"))

import wave981_hush_compressor as w981


def test_coherence_vitals():
    v = w981.coherence_vitals()
    assert v["wave"] == 981
    assert v["name"] == "hush_compressor"
    assert v["status"] == "active"
    assert "sample_hush" in v


def test_handler_compresses_to_hush():
    r = w981.handler({"gossip": 0.8, "forge": 0.7, "time": 0.6})
    assert r["status"] == "compressed"
    assert r["wave"] == 981
    assert 0.0 <= r["hush"] <= 1.0
    assert len(r["memory_token"]) == 16
    # high pressure should still produce a hush surface or noise surface
    assert r["product_surface"] in ("hush", "noise")


def test_resonates_with_prior():
    links = w981.resonates_with()
    assert "wave980_hush_tide" in links
    assert "wave671_harmony_braid" in links


def test_empty_is_pure_hush():
    r = w981.handler({})
    assert r["hush"] == 1.0
    assert r["product_surface"] == "hush"
    assert r["residue_count"] == 0
