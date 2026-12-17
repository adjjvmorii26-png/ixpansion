"""Small contract test for wave986 residue_lattice. Lab gate only."""
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent / "api"))
import wave986_residue_lattice as w

def test_deposit_and_compress():
    # clean slate
    if w.STATE_FILE.exists():
        w.STATE_FILE.unlink()
    r1 = w.handler({"action": "deposit", "residue": "quiet interval from triad"})
    assert r1["status"] == "deposited"
    assert r1["wave"] == 986
    r2 = w.handler({"action": "compress"})
    assert r2["status"] == "compressed"
    assert "seal" in r2
    assert len(r2["seal"]) == 8
    vitals = w.coherence_vitals()
    assert vitals["ok"] is True
    assert vitals["module"] == "wave986_residue_lattice"

def test_resonates():
    links = w.resonates_with()
    assert "wave985_still_membrane" in links
    assert "wave671_harmony_braid" in links

if __name__ == "__main__":
    test_deposit_and_compress()
    test_resonates()
    print("wave986 tests ok")
