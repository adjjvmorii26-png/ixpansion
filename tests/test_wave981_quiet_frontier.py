"""Small test for wave981 quiet_frontier. Lab only."""
import pytest
from api.wave981_quiet_frontier import handler, coherence_vitals, resonates_with

def test_status_and_vitals():
    r = handler({"action": "status"})
    assert r["status"] == "active"
    assert r["wave"] == 981
    assert r["lab"] is True
    assert r["aleph_ci"] is False
    v = coherence_vitals()
    assert v["ok"] is True
    assert v["product_surface"] == "silence"
    assert "wave980_hush_tide" in resonates_with()

def test_pulse_and_compress():
    r = handler({"action": "pulse", "loudness": 0.1, "note": "lab hush"})
    assert r["status"] == "pulsed"
    assert r["quiet_index"] > 0.8
    c = handler({"action": "compress"})
    assert c["status"] == "compressed"
    assert "hush_token" in c
    assert c["quiet_index"] == 1.0
