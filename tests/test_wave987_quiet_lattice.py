"""Wave 987 Quiet Lattice — silence compressed into lattice seals."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "api"))

import wave987_quiet_lattice as w987

def test_quiet_lattice_contract():
    assert w987.coherence_vitals()["wave"] == 987
    assert w987.coherence_vitals()["persona"] == "HUSH"
    assert "wave986_residue_lattice" in w987.resonates_with()

def test_quiet_and_compress():
    w987.handler({"action": "quiet", "duration": 2.5, "quality": 0.9})
    w987.handler({"action": "quiet", "duration": 1.8, "quality": 0.85})
    r = w987.handler({"action": "compress"})
    assert r["status"] == "compressed"
    assert "seal" in r
    assert r["compressed"] > 0
    v = w987.coherence_vitals()
    assert v["seals"] >= 1
    assert v["ok"] is True
